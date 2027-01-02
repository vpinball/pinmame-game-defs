"""Run the standard harness with explicitly synthetic SlugFest cam feedback.

The ramp motor (21) and the three pitch-speed circuits (22, 23 and 24) drive
single cams whose optos the ROM watches on 55 and 54, and the card motor (27)
pushes a card past opto 23. Nothing moves those parts in an emulator, so this
host model does. Its windows and delays are inputs to the experiment, never
measurements of the factory parts: every feedback write is recorded under its
own event name, apart from emulator output observations.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import time

import run_pinmame_harness as harness
import slugfest_harness

RAMP_MOTOR = 21
RAMP_OPTO = 55
PITCH_OUTPUTS = (22, 23, 24)
PITCH_OPTO = 54
CARD_MOTOR = 27
CARD_OPTO = 23
CARD_PULSE_S = 0.1


def parse_windows(text: str) -> tuple[tuple[float, float], ...]:
    """Blocked intervals of one cam turn, as `start-end` fractions."""
    windows = []
    for part in filter(None, text.split(",")):
        start, end = (float(value) for value in part.split("-"))
        if not 0 <= start < end <= 1:
            raise ValueError(f"cam window outside one turn: {part}")
        windows.append((start, end))
    return tuple(windows)


def blocked(phase: float, windows: tuple[tuple[float, float], ...]) -> int:
    return int(any(start <= phase < end for start, end in windows))


def main() -> int:
    parser = harness.build_parser()
    parser.description = __doc__
    parser.add_argument("--ramp-period", type=float, default=1.0, help="Seconds per cam turn while 21 is on")
    parser.add_argument("--ramp-windows", default="0.3-0.48,0.6-1")
    parser.add_argument("--ramp-phase", type=float, default=0)
    parser.add_argument("--ramp-stuck", choices=("clear", "blocked"), help="Hold opto 55 although the motor turns")
    parser.add_argument("--pitch-periods", default="0.6,0.9,1.3", help="Seconds per turn for 22, 23 and 24")
    parser.add_argument("--pitch-windows", default="0.2-0.8")
    parser.add_argument("--pitch-phase", type=float, default=0)
    parser.add_argument("--pitch-stuck", choices=("clear", "blocked"), help="Hold opto 54 although the motor turns")
    parser.add_argument("--card-delay", type=float, help="Seconds of motor 27 until one card passes opto 23; omitted, no card ever does")
    args = parser.parse_args()
    if args.game != "sf_l1":
        parser.error("the model was written for sf_l1")
    if args.scenario:
        slugfest_harness.check_targets(json.loads(args.scenario.read_text(encoding="utf-8")))
    periods = tuple(float(value) for value in args.pitch_periods.split(","))
    if args.ramp_period <= 0 or len(periods) != 3 or min(periods) <= 0:
        parser.error("cam periods must be positive")
    ramp_windows, pitch_windows = parse_windows(args.ramp_windows), parse_windows(args.pitch_windows)
    phases = {RAMP_OPTO: args.ramp_phase % 1, PITCH_OPTO: args.pitch_phase % 1}
    stuck = {RAMP_OPTO: args.ramp_stuck, PITCH_OPTO: args.pitch_stuck}
    last_poll: float | None = None
    last_rates = {RAMP_OPTO: 0.0, PITCH_OPTO: 0.0}
    written: dict[int, int] = {}
    card_run, card_passed = 0.0, False
    original_poll, original_text = harness._poll_outputs, harness.Recorder.current_display_text

    def poll(library, recorder) -> None:
        nonlocal last_poll, last_rates, card_run, card_passed
        original_poll(library, recorder)
        now = time.monotonic()
        delta = 0 if last_poll is None else now - last_poll
        last_poll = now
        for opto, rate in last_rates.items():
            phases[opto] = (phases[opto] + rate * delta) % 1
        pitch = [1 / period for output, period in zip(PITCH_OUTPUTS, periods) if library.PinmameGetSolenoid(output)]
        last_rates = {
            RAMP_OPTO: 1 / args.ramp_period if library.PinmameGetSolenoid(RAMP_MOTOR) else 0.0,
            PITCH_OPTO: max(pitch, default=0.0),
        }
        for opto, windows in ((RAMP_OPTO, ramp_windows), (PITCH_OPTO, pitch_windows)):
            state = int(stuck[opto] == "blocked") if stuck[opto] else blocked(phases[opto], windows)
            library.PinmameSetSwitch(opto, state)
            if written.get(opto) != state:
                recorder.record("host_cam_feedback", number=opto, state=state, phase=round(phases[opto], 4))
                written[opto] = state
        if args.card_delay is not None:
            if not library.PinmameGetSolenoid(CARD_MOTOR):
                card_run, card_passed = 0.0, False
            elif not card_passed:
                card_run += delta
            state = int(args.card_delay <= card_run < args.card_delay + CARD_PULSE_S)
            card_passed = card_run >= args.card_delay + CARD_PULSE_S
            library.PinmameSetSwitch(CARD_OPTO, state)
            if written.get(CARD_OPTO, 0) != state:
                recorder.record("host_card_feedback", number=CARD_OPTO, state=state, motor_run_s=round(card_run, 4))
                written[CARD_OPTO] = state

    harness._poll_outputs, harness.Recorder.current_display_text = poll, slugfest_harness.dmd_text
    try:
        result = harness.run(args)
    finally:
        harness._poll_outputs, harness.Recorder.current_display_text = original_poll, original_text
    result["host_model"] = {
        "implementation": Path(__file__).name,
        "implementation_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "ramp_period_s": args.ramp_period, "ramp_blocked_windows": ramp_windows,
        "ramp_initial_phase": args.ramp_phase, "ramp_opto_stuck": args.ramp_stuck,
        "pitch_periods_s": periods, "pitch_blocked_windows": pitch_windows,
        "pitch_initial_phase": args.pitch_phase, "pitch_opto_stuck": args.pitch_stuck,
        "card_delay_s": args.card_delay, "card_pulse_s": CARD_PULSE_S,
    }
    content = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(content.encode("utf-8"))
    return 1 if result["failure"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
