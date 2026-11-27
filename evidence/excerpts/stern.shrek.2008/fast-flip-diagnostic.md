# Stern Shrek (2008) — public solenoid 33 (S.A.M. game-on state) diagnostic

Status: transcribed from the retained diagnostic log by the curator; the log lines below are copied verbatim.

## Why this run exists

Pinned PinMAME `src/wpc/sam.c` (revision `46e1a01a0f73dc5ce163d98db1ae435883ecc450`) sets `samlocals.fastflipaddr = 0x01068fde` for `shr_141` only (lines 1699-1700: `else if (strncasecmp(gn, "shr_141", 7) == 0) samlocals.fastflipaddr = 0x01068fde;`); `shr_130` has no fast-flip address. Its VBLANK handler (lines 2258-2268) reads the 16-bit game-RAM word at that address with `cpu_readmem32ledw` and, while it equals `0x01`, sets `coreGlobals.physicOutputState[CORE_MODOUT_SOL0 + SAM_FASTFLIPSOL - 1].value = 1.0f` (`SAM_FASTFLIPSOL` is 33, line 56); otherwise it sets it to 0.

The `shr_141` gameplay probe ran under a memory wrapper so that the retained evidence shows whether this ROM sets that word, and whether PinMAME then reports public solenoid 33.

## Run

| Field | Value |
| --- | --- |
| Directory | working root `review-artifacts/shrek-2008/harness/gameplay-probe-shr_141/`, manifest `manifest.json` SHA-256 `12c15c672fe496fe8cb272c423059899df595b4f011c80fc7022895858fb372a` |
| Driver | `shr_141`, from `shr_141.zip` (member `shr_141.bin`, CRC `362f3a3b`, SHA-1 `3de2cc7ddafaf818216a56d33314e08241d61bf0`; pinned `sam.c` lists CRC `f4f847ce` and SHA-1 `d28f9186bb04036e9ff56d540e70a50f0816051b` for the same size, so this is a different dump of V1.41 from the one PinMAME pins, and the fast-flip address is the pinned driver's, not one derived from this image) |
| Emulator | `pinmame64.dll` built from `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, SHA-256 `8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5` |
| Scenario | `tools/harness-scenarios/stern/shrek-2008-gameplay-probe.json`, SHA-256 `020992d968b7ef17b68666f5679957a5efbe15123c43802342c4230bb22bbddd` (the same scenario as the plain `shr_130` gameplay probe) |
| Wrapper | `memprobe.py` (retained in the run directory, SHA-256 `ccfff80e339ecec2b06dfd8dd315cf760f2b2dc630ab651caec409fc2bc10360`), run with `HARNESS_TOOLS=<repository>/tools` (the wrapper imports the harness from there), `FF_ADDR=0x01068fde FF_SPAN=8` and `FF_LOG=<run-dir>/fastflip-word.json`: runs `tools/run_pinmame_harness.py` unchanged, and after each of the harness's output polls reads 8 bytes of main-CPU memory at `0x01068fde` with `PinmameReadMainCPUMemory` and calls `PinmameGetSolenoid(33)`, logging a line whenever either value changes |
| Raw trace | `run.json` SHA-256 `a6c46377e151039e12df9ac187ab5d9977ae9dd1e55e28b28f1791d109aaaf00` |
| Log | `fastflip-word.json` SHA-256 `7a1c3f300f89c6551d386dcd2caab86b325cac78865a400be84cbb9dc8c2b478` |

## Log (verbatim, three entries)

| `event_index` | `got` | `bytes` | Sampled between trace events |
| ---: | ---: | --- | --- |
| 4 | 8 | `0000000000000000 get33=0` | 3 (0.375 s, `display_available`) and 4 (0.672 s, the first G.I. event) |
| 5 | 8 | `0000080000000004 get33=0` | 4 (0.672 s, the first G.I. event) and 5 (1.328 s, the first display frame) |
| 23422 | 8 | `0100080000000004 get33=1` | 23421 (36.844 s, lamp 42 on) and 23422 (36.859 s, solenoid 20); the Start button press (step 12, public switch 16) is at 36.812 s |

`event_index` is the recorder's event count when the wrapper sampled, so a row was sampled after trace event `event_index - 1` and before trace event `event_index`; the third column names both. The first two bytes are the little-endian word `sam.c` tests: it is first logged as `0x0001`, together with `PinmameGetSolenoid(33)` returning 1, in the poll sampled 32 to 47 ms after Start is pressed. The wrapper logs only changes, so the last poll that still read 0 carries no time: both values are first observed on in that sample. Neither value changes again before the run ends at 123.906 s (through the served and plunged ball, the pop bumper and slingshot hits, the drop-target banks, both ejects and the held flipper buttons).

The raw trace of the same run holds **no** `solenoid` event for public 33; its solenoid events cover public 1, 2, 3, 4, 5, 7-16, 20, 23, 24, 31 and 32.

## Reading

On `shr_141` the ROM sets the fast-flip word at game start and PinMAME publishes public solenoid 33 as 1 to a caller that polls it. In this run the harness's `OnSolenoidUpdated` callback recorded no event for public 33. Pinned `src/wpc/core.c` does include public 33 in the S.A.M. solenoid state it reports (`core_getAllPhysicSols`, the "33 [SAM, SPIKE 1] fake GameOn solenoid for fast flips" block), so this run does not establish why no callback arrived, or whether a callback consumer receives the state under other output settings; it shows only that polling returns it. On `shr_130` pinned PinMAME publishes nothing at public 33, because the driver has no fast-flip address.
