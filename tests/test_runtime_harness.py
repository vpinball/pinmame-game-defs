from __future__ import annotations

import ctypes
import importlib.util
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("run_pinmame_harness", ROOT / "tools" / "run_pinmame_harness.py")
assert SPEC is not None and SPEC.loader is not None
HARNESS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(HARNESS)


class RuntimeHarnessTests(unittest.TestCase):
	class FakeLibrary:
		def __init__(self) -> None:
			self.switch_calls: list[tuple[int, int]] = []
			self.switch_states: dict[int, int] = {}

		def PinmameSetSwitch(self, switch: int, state: int) -> None:
			self.switch_calls.append((switch, state))
			self.switch_states[switch] = state

		def PinmameGetSwitch(self, switch: int) -> int:
			return self.switch_states.get(switch, 0)

		def PinmameGetMaxLamps(self) -> int:
			return 0

		def PinmameGetChangedLamps(self, _states: object) -> int:
			return 0

		def PinmameGetChangedSolenoids(self, _states: object) -> int:
			self.changed_solenoid_polls = getattr(self, "changed_solenoid_polls", 0) + 1
			return 0

		def PinmameGetMaxGIs(self) -> int:
			return 0

		def PinmameGetChangedGIs(self, _states: object) -> int:
			return 0

	def test_output_poll_requests_physical_solenoid_integration(self) -> None:
		# LibPinMAME integrates forced physical solenoid outputs (Capcom, SAM) only when
		# PinmameGetChangedSolenoids is called; without it OnSolenoidUpdated never fires.
		library = self.FakeLibrary()
		HARNESS._poll_outputs(library, HARNESS.Recorder())
		self.assertEqual(1, library.changed_solenoid_polls)

	def test_pulse_parser_supports_service_switches_and_timing(self) -> None:
		self.assertEqual((-7, 100, 1.0), HARNESS._parse_pulse("-7"))
		self.assertEqual((-7, 120, 8.0), HARNESS._parse_pulse("-7:120:8"))

	def test_optional_held_snapshot_runs_before_switch_release(self) -> None:
		library = self.FakeLibrary()
		recorder = HARNESS.Recorder()
		observed: list[tuple[int, int]] = []
		HARNESS._hold_switch(
			library,
			recorder,
			41,
			0.001,
			lambda: observed.append(library.switch_calls[-1]),
		)
		self.assertEqual([(41, 1)], observed)
		self.assertEqual((41, 0), library.switch_calls[-1])

	def test_active_low_pulse_holds_zero_and_releases_one(self) -> None:
		library = self.FakeLibrary()
		recorder = HARNESS.Recorder()
		observed: list[tuple[int, int]] = []
		HARNESS._hold_switch(
			library,
			recorder,
			42,
			0.001,
			lambda: observed.append(library.switch_calls[-1]),
			active_state=0,
		)
		self.assertEqual([(42, 0)], observed)
		self.assertEqual((42, 1), library.switch_calls[-1])

	def test_held_snapshot_cli_is_opt_in(self) -> None:
		parser = HARNESS.build_parser()
		args = parser.parse_args([
			"--library", "pinmame64.dll", "--game", "twenty4_150",
			"--rom-path", "roms", "--work-dir", "state",
		])
		self.assertFalse(args.snapshot_while_held)

	def test_held_snapshot_helper_preserves_label_and_next_index(self) -> None:
		snapshots = [{"label": "existing"}]
		HARNESS._append_output_snapshot(snapshots, HARNESS.Recorder(), "while pulse 2: switch 41 held", None)
		self.assertEqual(2, len(snapshots))
		self.assertEqual("while pulse 2: switch 41 held", snapshots[1]["label"])
		self.assertEqual([], snapshots[1]["displays"])

	def test_watched_switches_are_observed_in_snapshots(self) -> None:
		library = self.FakeLibrary()
		library.PinmameSetSwitch(-7, 1)
		snapshot = HARNESS._output_snapshot(
			HARNESS.Recorder(), "service", library=library, watch_switches=(-7, -6)
		)
		self.assertEqual(
			[{"number": -7, "state": 1}, {"number": -6, "state": 0}],
			snapshot["watched_switches"],
		)

	def test_transition_summary_preserves_ordered_states_per_address(self) -> None:
		recorder = HARNESS.Recorder()
		start = recorder.event_index()
		recorder.record_solenoid(20, 255)
		recorder.record_solenoid(20, 0)
		recorder.record_lamp(4, 1)
		self.assertEqual(
			{
				"solenoids": [{"number": 20, "states": [255, 0]}],
				"lamps": [{"number": 4, "states": [1]}],
				"gis": [],
			},
			recorder.transition_summary(start),
		)

	def test_display_match_is_detected_during_the_settle_window(self) -> None:
		recorder = HARNESS.Recorder()
		texts = iter(["AUDITS", "SWITCH TEST"])
		recorder.current_display_text = lambda: next(texts, "LAMP TEST")
		matched, display_text = HARNESS._wait_for_display_match(
			self.FakeLibrary(), recorder, ["SWITCH TEST"], 0.1
		)
		self.assertEqual("SWITCH TEST", matched)
		self.assertEqual("SWITCH TEST", display_text)

	def test_structured_scenario_validates_actions_and_rejects_unknown_fields(self) -> None:
		valid = {
			"format": HARNESS.SCENARIO_FORMAT,
			"version": HARNESS.SCENARIO_VERSION,
			"game": "lwar_a83",
			"watch_switches": [-7, -6, 47],
			"initial_switches": [{"switch": 47, "state": 0}],
			"actions": [
				{"type": "pulse", "switch": -7, "active_state": 0, "hold_ms": 120, "settle_s": 0.2},
				{"type": "set_switch", "switch": 47, "state": 1, "settle_s": 0.1},
				{"type": "pulse_key", "key": "left_flipper", "hold_ms": 80, "settle_s": 0.1},
				{
					"type": "pulse_until_display",
					"switch": -7,
					"texts": ["COIL TEST", "SPULEN TEST"],
					"max_pulses": 10,
					"settle_s": 0.1,
				},
				{
					"type": "pulse_until_output",
					"switch": -7,
					"channel": "solenoid",
					"addresses": [1, 2, 3, 4],
					"max_pulses": 10,
					"settle_s": 0.1,
				},
				{
					"type": "wait_until_output",
					"channel": "solenoid",
					"addresses": [1, 2, 3, 4],
					"timeout_s": 0.2,
					"active_only": True,
				},
				{"type": "wait", "seconds": 0.1, "label": "observe"},
			],
		}
		with tempfile.TemporaryDirectory() as directory:
			path = Path(directory) / "scenario.json"
			path.write_text(json.dumps(valid), encoding="utf-8")
			self.assertEqual(valid, HARNESS._load_scenario(path))
			valid["actions"][0]["invented"] = True
			path.write_text(json.dumps(valid), encoding="utf-8")
			with self.assertRaisesRegex(ValueError, "scenario schema validation failed"):
				HARNESS._load_scenario(path)

	def test_display_driven_pulse_requires_exactly_one_input(self) -> None:
		invalid = {
			"format": HARNESS.SCENARIO_FORMAT,
			"version": HARNESS.SCENARIO_VERSION,
			"actions": [
				{
					"type": "pulse_until_display",
					"switch": -7,
					"key": "service_black",
					"texts": ["COIL TEST"],
				}
			],
		}
		with tempfile.TemporaryDirectory() as directory:
			path = Path(directory) / "scenario.json"
			path.write_text(json.dumps(invalid), encoding="utf-8")
			with self.assertRaisesRegex(ValueError, "scenario schema validation failed"):
				HARNESS._load_scenario(path)

	def test_keyboard_pulses_reject_switch_polarity(self) -> None:
		for action in (
			{"type": "pulse_until_display", "key": "start", "active_state": 0, "texts": ["TEST"]},
			{"type": "pulse_until_output", "key": "start", "active_state": 0, "channel": "solenoid", "addresses": [1]},
		):
			invalid = {
				"format": HARNESS.SCENARIO_FORMAT,
				"version": HARNESS.SCENARIO_VERSION,
				"actions": [action],
			}
			with self.subTest(action=action["type"]), tempfile.TemporaryDirectory() as directory:
				path = Path(directory) / "scenario.json"
				path.write_text(json.dumps(invalid), encoding="utf-8")
				with self.assertRaisesRegex(ValueError, "scenario schema validation failed"):
					HARNESS._load_scenario(path)

	def test_retained_scenarios_validate_against_the_schema(self) -> None:
		paths = sorted((ROOT / "tools" / "harness-scenarios").glob("**/*.json"))
		self.assertGreaterEqual(len(paths), 2)
		for path in paths:
			with self.subTest(path=path.relative_to(ROOT).as_posix()):
				self.assertEqual(HARNESS.SCENARIO_FORMAT, HARNESS._load_scenario(path)["format"])

	def test_data_east_keyboard_sweep_does_not_write_driver_owned_flipper_switches(self) -> None:
		path = ROOT / "tools" / "harness-scenarios" / "data-east" / "alpha-special-solenoid-sweep.json"
		scenario = HARNESS._load_scenario(path)
		direct_switches = {
			action["switch"]
			for action in scenario["actions"]
			if "switch" in action
		}
		self.assertTrue(any("key" in action for action in scenario["actions"]))
		self.assertTrue(direct_switches.isdisjoint({15, 16, 30, 31, 46, 47}))

	def test_public_switch_addresses_are_bounded_before_native_calls(self) -> None:
		for value in ("-8", "121"):
			with self.subTest(value=value), self.assertRaises(HARNESS.argparse.ArgumentTypeError):
				HARNESS._parse_pulse(value)
			with self.assertRaises(HARNESS.argparse.ArgumentTypeError):
				HARNESS._parse_watch_switch(value)

	def test_gts3_switch_converter_admits_only_gts3_sw2m_numbers(self) -> None:
		def gts3_sw2m(number: int) -> int:
			# src/wpc/gts3.c gts3_sw2m with C's truncating division and remainder.
			quotient = int(number / 10)
			remainder = number - quotient * 10
			return -1 if remainder > 7 else (quotient + 1) * 8 + remainder

		admitted = {number for number in range(-30, 200) if HARNESS._gts3_switch_address_valid(number)}
		self.assertEqual(set(range(-8, 0)) | {number for number in range(0, 148) if number % 10 <= 7}, admitted)
		for number in admitted:
			with self.subTest(number=number):
				self.assertTrue(0 <= gts3_sw2m(number) < 16 * 8)
		# -10 also lands in column 0 under C arithmetic, on -8's bit; the harness refuses the alias.
		self.assertEqual(gts3_sw2m(-8), gts3_sw2m(-10))
		self.assertNotIn(-10, admitted)
		for number in (-8, -5, 0, 7, 117, 141, 143, 147):
			HARNESS._validate_public_switch_address(number, converter="gts3")
		for number in (-9, 8, 18, 119, 128, 148, 150):
			with self.subTest(number=number), self.assertRaisesRegex(ValueError, "gts3 public switch"):
				HARNESS._validate_public_switch_address(number, converter="gts3")
		for number in (-8, 141, 143):
			with self.subTest(number=number), self.assertRaises(ValueError):
				HARNESS._validate_public_switch_address(number)

	def test_gts3_switch_converter_requires_the_gts3_generation(self) -> None:
		HARNESS._require_gts3_generation(HARNESS.GTS3_HARDWARE_GEN)
		for generation in (0x80, 0x0000200000000, 0):
			with self.subTest(generation=generation), self.assertRaisesRegex(RuntimeError, "GTS3-generation"):
				HARNESS._require_gts3_generation(generation)
		schema = json.loads(HARNESS.SCENARIO_SCHEMA_PATH.read_text(encoding="utf-8"))
		self.assertEqual(list(HARNESS.SWITCH_CONVERTERS), schema["properties"]["switch_converter"]["enum"])
		self.assertEqual((-8, 147), (schema["$defs"]["publicSwitchAddress"]["minimum"], schema["$defs"]["publicSwitchAddress"]["maximum"]))
		with tempfile.TemporaryDirectory() as temporary:
			path = Path(temporary) / "scenario.json"
			path.write_text(json.dumps({
				"format": "pinmame-harness-scenario", "version": 1, "switch_converter": "gts3",
				"actions": [{"type": "pulse", "switch": 141}],
			}), encoding="utf-8")
			self.assertEqual("gts3", HARNESS._load_scenario(path)["switch_converter"])

	def test_key_aliases_preserve_reviewed_pinned_values(self) -> None:
		self.assertEqual(
			{
				"balls_in_trough": 1,
				"service_escape": 33,
				"start": 27,
				"coin_1": 31,
				"service_green": 33,
				"service_enter": 26,
				"service_black": 34,
				"service_up": 35,
				"service_down": 34,
				"launch": 66,
				"coin_door": 78,
				"left_flipper": 93,
				"right_flipper": 94,
				"left_action": 95,
				"right_action": 96,
				# Stern S.A.M. coin-door keys added for the Big Buck Hunter Pro navigation
				# work, each pinned to sam.c's SAM_COMPORTS: Select=KEYCODE_0, Plus=KEYCODE_9,
				# Coin 1/2 on KEYCODE_3/4.
				"service_select": 26,
				"service_plus": 35,
				"coin1": 29,
				"coin2": 30,
			},
			HARNESS.KEY_ALIASES,
		)
		schema = json.loads(HARNESS.SCENARIO_SCHEMA_PATH.read_text(encoding="utf-8"))
		self.assertEqual(
			sorted(HARNESS.KEY_ALIASES),
			sorted(schema["$defs"]["pulseKey"]["properties"]["key"]["enum"]),
		)
		self.assertNotIn("release_on_display_change", schema["$defs"]["pulseKey"]["properties"])
		for action_name in ("pulse", "pulseUntilDisplay", "pulseUntilOutput"):
			self.assertIn("driver-owned", schema["$defs"][action_name]["properties"]["active_state"]["description"])

	def test_the_retained_revenge_from_mars_runs_replay_with_their_own_keys(self) -> None:
		root = Path(__file__).resolve().parents[1] / "evidence/runtime/p2k"
		for name in ("solenoid-service-test", "stock-ball-serve", "debug-ball-cycle"):
			evidence = json.loads((root / f"revenge-from-mars-{name}.json").read_text(encoding="utf-8"))
			keys = HARNESS.key_aliases_for(evidence["runtime"]["emulator"]["sha256"])
			self.assertEqual((33, 34, 35, 26), tuple(keys[key] for key in ("service_enter", "service_up", "service_down", "service_escape")))
			self.assertEqual(HARNESS.KEY_ALIASES["start"], keys["start"])
		self.assertEqual(HARNESS.KEY_ALIASES, HARNESS.key_aliases_for("8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5"))
		self.assertEqual(keys, HARNESS.key_aliases_for("unlisted", "8371478a"))
		self.assertEqual(HARNESS.key_aliases_for("1c5de97a199e292679cc37771d4135fd079d14a27be4d9101311704b3982e338"), HARNESS.key_aliases_for("unlisted", "b7a60eb0"))
		self.assertEqual(HARNESS.KEY_ALIASES, HARNESS.key_aliases_for(evidence["runtime"]["emulator"]["sha256"], "current"))

	def test_p2k_debug_environment_names_are_explicit_and_sorted(self) -> None:
		self.assertEqual(
			tuple(sorted(HARNESS.P2K_DEBUG_ENVIRONMENT_NAMES)),
			HARNESS.P2K_DEBUG_ENVIRONMENT_NAMES,
		)
		self.assertIn("P2K_TROUGH", HARNESS.P2K_DEBUG_ENVIRONMENT_NAMES)
		self.assertIn("P2K_PLAYFIELD", HARNESS.P2K_DEBUG_ENVIRONMENT_NAMES)

	def test_config_abi_preserves_required_boundary_fields(self) -> None:
		fields = [name for name, _field_type in HARNESS.PinmameConfig._fields_]
		self.assertEqual(["audioFormat", "sampleRate", "vpmPath"], fields[:3])
		self.assertEqual("cb_OnSoundCommand", fields[-1])

	def test_initial_switch_parser_supports_default_and_explicit_states(self) -> None:
		self.assertEqual((18, 1), HARNESS._parse_initial_switch("18"))
		self.assertEqual((22, 0), HARNESS._parse_initial_switch("22:0"))
		with self.assertRaises(HARNESS.argparse.ArgumentTypeError):
			HARNESS._parse_initial_switch("18:2")

	def test_path_encoder_rejects_pinmame_buffer_overflow(self) -> None:
		with self.assertRaises(ValueError):
			HARNESS._path_bytes(Path("x" * HARNESS.PINMAME_MAX_PATH))

	def test_regular_segment_display_decodes_service_text(self) -> None:
		segments = [0x0071, 0x0877, 0x0039, 0x2201, 0x003F, 0x1873, 0x2500]
		self.assertEqual("FACTORY", HARNESS._decode_segment_frame(1, segments))

	def test_non_segment_display_is_not_decoded(self) -> None:
		self.assertIsNone(HARNESS._decode_segment_frame(14, [0x0877]))

	def test_decodes_nine_segment_alphanumeric_modules(self) -> None:
		self.assertEqual("   COIL", HARNESS._decode_segment_frame(9, [0, 0, 0, 0x039, 0x03F, 0x309, 0x038], True))
		self.assertEqual("1,SOO?", HARNESS._decode_segment_frame(9, [0x086, 0x06D, 0x03F, 0x03F, 0x001], True))
		self.assertEqual("8", HARNESS._decode_segment_frame(2, [0x07F], True))

	def test_nine_segment_text_needs_the_alphanumeric_6803_layout(self) -> None:
		layout = [(9, 0, 7), (9, 16, 7), (9, 32, 7), (2, 48, 1), (9, 50, 6)]
		recorder = HARNESS.Recorder()
		for index, (kind, left, length) in enumerate(layout):
			recorder.display_layouts[index] = {"type": kind, "left": left, "length": length}
			recorder.display_frames[index] = [0] * length
		# T on the single-character module, O EXIT on the one beside it, as the Atlantis switch test shows them.
		recorder.display_frames[3] = [0x301]
		recorder.display_frames[4] = [0x03F, 0, 0x079, 0x352, 0x309, 0x301]
		self.assertEqual("TO EXIT", recorder.current_display_text())
		self.assertEqual("T", recorder.snapshot_displays()[3]["text"])
		# Modules that have not drawn a frame yet do not hide the layout.
		del recorder.display_frames[1], recorder.display_frames[2]
		self.assertEqual(["", "T", "O EXIT"], [display["text"].strip() for display in recorder.snapshot_displays()])
		# Another driver's numeric nine-segment digits (1 and 9 from core_bcd2seg9) are not letters.
		numeric = HARNESS.Recorder()
		numeric.display_layouts[0] = {"type": 2, "left": 0, "length": 2}
		numeric.display_frames[0] = [0x300, 0x06F]
		self.assertEqual("", numeric.current_display_text())
		self.assertIsNone(HARNESS._decode_segment_frame(2, [0x300, 0x06F]))

	def test_plain_seven_segment_one_decodes_on_a_sixteen_segment_row(self) -> None:
		"""Data East alpha ROMs write the digit 1 as bare segments b+c.

		Observed on Laser War (lwar_a83) in Switch Test, where the name row for
		public switch 12 reads TROUGH 1. Before 0x0006 was mapped, every such
		digit decoded as "?", which is indistinguishable from a genuinely
		unreadable glyph and so blocked committing the name at all.
		"""
		segments = [0x2201, 0x1873, 0x003F, 0x003E, 0x083D, 0x0876, 0x0006]
		self.assertEqual("TROUGH1", HARNESS._decode_segment_frame(1, segments))

	def test_current_display_text_uses_a_cheap_segment_only_snapshot(self) -> None:
		recorder = HARNESS.Recorder()
		recorder.display_layouts[0] = {"type": 1}
		recorder.display_frames[0] = [0x0071, 0x0877, 0x0039, 0x2201, 0x003F, 0x1873, 0x2500]
		recorder.display_layouts[1] = {"type": 15}
		recorder.display_frames[1] = bytes(640 * 480 * 3)
		recorder.snapshot_displays = mock.Mock(side_effect=AssertionError("full snapshot must not run"))
		self.assertEqual("FACTORY", recorder.current_display_text())
		recorder.snapshot_displays.assert_not_called()

	def test_dmd_snapshot_records_hash_and_optional_graymap(self) -> None:
		recorder = HARNESS.Recorder()
		recorder.display_layouts[0] = {
			"type": 14, "top": 0, "left": 0, "length": 0,
			"width": 2, "height": 2, "depth": 4,
		}
		recorder.display_frames[0] = [0, 1, 15, 7]
		with tempfile.TemporaryDirectory() as directory:
			displays = recorder.snapshot_displays(Path(directory), 3, "After pulse 1: switch -3")
			self.assertEqual(hashlib.sha256(bytes([0, 1, 15, 7])).hexdigest(), displays[0]["pixel_sha256"])
			self.assertEqual(3, displays[0]["nonzero_pixels"])
			artifact = Path(displays[0]["artifact"])
			self.assertEqual("003-after-pulse-1-switch-3-display-0.pgm", artifact.name)
			self.assertEqual(b"P5\n2 2\n255\n\x00\x11\xffw", artifact.read_bytes())

	def test_dmd_snapshot_preserves_brightness_mode_pixels(self) -> None:
		recorder = HARNESS.Recorder()
		recorder.display_layouts[0] = {
			"type": 14, "top": 0, "left": 0, "length": 0,
			"width": 2, "height": 1, "depth": 4,
		}
		recorder.display_frames[0] = [0, 255]
		with tempfile.TemporaryDirectory() as directory:
			displays = recorder.snapshot_displays(Path(directory), 0, "booted")
			self.assertEqual(b"P5\n2 1\n255\n\x00\xff", Path(displays[0]["artifact"]).read_bytes())

	def test_video_frame_hash_suppresses_duplicate_frames(self) -> None:
		recorder = HARNESS.Recorder()
		recorder.record_video_frame(1, bytes([0, 0, 0]))
		recorder.record_video_frame(1, bytes([0, 0, 0]))
		recorder.record_video_frame(1, bytes([1, 0, 0]))
		self.assertEqual(2, recorder.video_change_counts[1])
		self.assertEqual(hashlib.sha256(bytes([1, 0, 0])).hexdigest(), recorder.video_frame_hashes[1])

	def test_packed_565_video_frames_widen_to_rgb24(self) -> None:
		# Since b7a60eb0 Pinball 2000 and the pinHeck colour displays hand over depth-16 frames.
		words = (ctypes.c_uint16 * 3)(0xF800, 0x07E0, 0x001F)
		self.assertEqual(
			bytes([255, 0, 0, 0, 255, 0, 0, 0, 255]),
			HARNESS._video_frame_rgb24(ctypes.addressof(words), 3, 16),
		)
		rgb = (ctypes.c_uint8 * 3)(1, 2, 3)
		self.assertEqual(bytes([1, 2, 3]), HARNESS._video_frame_rgb24(ctypes.addressof(rgb), 1, 24))

	def test_only_the_running_state_marks_the_emulator_ready(self) -> None:
		# PinmameRun reports 2 (starting) before 1 (running); the getters crash while it is starting.
		source = (ROOT / "tools/run_pinmame_harness.py").read_text(encoding="utf-8")
		self.assertIn("if state == 1:\n\t\t\trecorder.ready.set()", source)

	def test_video_snapshot_records_rgb_hash_and_optional_pixmap(self) -> None:
		recorder = HARNESS.Recorder()
		recorder.display_layouts[0] = {
			"type": 15, "top": 0, "left": 0, "length": 0,
			"width": 2, "height": 1, "depth": 24,
		}
		frame = bytes([255, 0, 0, 0, 0, 0])
		recorder.record_video_frame(0, frame)
		with tempfile.TemporaryDirectory() as directory:
			displays = recorder.snapshot_displays(Path(directory), 4, "P2K service menu")
			self.assertEqual("rgb24", displays[0]["pixel_format"])
			self.assertEqual(hashlib.sha256(frame).hexdigest(), displays[0]["pixel_sha256"])
			self.assertEqual(1, displays[0]["nonblack_pixels"])
			artifact = Path(displays[0]["artifact"])
			self.assertEqual("004-p2k-service-menu-display-0.ppm", artifact.name)
			self.assertEqual(b"P6\n2 1\n255\n" + frame, artifact.read_bytes())
		self.assertEqual(
			{"changed_frames": 1, "recorded_events": 1, "suppressed_events": 0},
			recorder.snapshot_video_event_summary()["0"],
		)

	def test_dmd_change_events_are_bounded_with_a_loss_summary(self) -> None:
		recorder = HARNESS.Recorder()
		for value in range(HARNESS.MAX_DMD_EVENTS_PER_DISPLAY + 4):
			recorder.record_dmd_frame(0, [value % 256, value // 256])
		display_events = [event for event in recorder.events if event["event"] == "display"]
		self.assertEqual(HARNESS.MAX_DMD_EVENTS_PER_DISPLAY, len(display_events))
		self.assertEqual({"changed_frames": 260, "recorded_events": 256, "suppressed_events": 4}, recorder.snapshot_dmd_event_summary()["0"])

	def test_changed_lamp_addresses_drive_snapshots(self) -> None:
		recorder = HARNESS.Recorder()
		recorder.record_lamp(88, 1)
		recorder.record_lamp(11, 1)
		recorder.record_lamp(88, 0)
		self.assertEqual([11], recorder.snapshot_active_lamps())

	def test_callback_solenoid_addresses_drive_snapshots_without_legacy_aliases(self) -> None:
		recorder = HARNESS.Recorder()
		recorder.record_solenoid(33, 255)
		recorder.record_solenoid(14, 255)
		recorder.record_solenoid(14, 0)
		self.assertEqual([33], recorder.snapshot_active_solenoids())

	def test_changed_gi_addresses_drive_snapshots(self) -> None:
		recorder = HARNESS.Recorder()
		recorder.record_gi(0, 9)
		recorder.record_gi(4, 255)
		recorder.record_gi(0, 0)
		self.assertEqual([4], recorder.snapshot_active_gis())

	def test_main_writes_partial_trace_and_fails_when_run_reports_failure(self) -> None:
		with tempfile.TemporaryDirectory() as directory:
			output = Path(directory) / "failed-run.json"
			argv = [
				"run_pinmame_harness.py", "--library", "pinmame64.dll", "--game", "lwar_a83",
				"--rom-path", "roms", "--work-dir", "state", "--output", str(output),
			]
			result = {"format": "pinmame-harness-run", "failure": {"type": "TimeoutError", "message": "diagnostic did not appear"}}
			with mock.patch.object(HARNESS, "run", return_value=result), mock.patch.object(HARNESS.sys, "argv", argv):
				self.assertEqual(1, HARNESS.main())
			self.assertEqual(result, json.loads(output.read_text(encoding="utf-8")))


if __name__ == "__main__":
	unittest.main()
