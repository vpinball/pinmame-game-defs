# Tales of the Arabian Nights: flipper button run on totan_14

LibPinMAME harness run made on 2026-12-24 against `totan_14` (ROM archive SHA-256
`3ec0c9147f0a91cab94aa40ca931dfed3fa7e999f450daac0b2c43bbd092dab6`) from a new, empty state directory, with the committed
scenario `tools/harness-scenarios/wpc-95/totan-flipper-button-polarity.json` (SHA-256
`aa0f75ddfb5a3f32129ee233f6b9751f745b75de4ef06bd7cf5ea6e1a60b3de3`) and `--handle-mechanics 1`. The library is
`pinmame64.dll` built from pinned PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450`, SHA-256
`8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5`. The run directory is retained as
`external:pinmame-runtime-evidence/tales-of-the-arabian-nights-1996/totan_14-flipper-button-polarity/`: `run.json` SHA-256
`e28cb9c5101d4e94fddc4ff9afa19e259e9381ca27f9704fd0861763d0949b1c`, pinned with the copied scenario, display frames and
PinMAME state directory by its manifest (SHA-256 `ccd1e45de7a9b47a39ee71c6afb97820cf2c9e94f579983e0c9277ee3b603753`, 23
files, 590591 bytes). The harness wrote switches directly; PinMAME keyboard handling was off.

The scenario presents four balls on trough switches 32-35, presses service Escape once, closes the coin door, inserts two
coins and presses Start. The trough eject (solenoid 9) first fires at 39.391 s, so a game is running. Every output change of
solenoids 45-48 in the run, with the writes around them:

| Time (s) | Event |
| ---: | --- |
| 42.618 | switch 112 written 1 |
| 42.619 | solenoid 45 (Lower Right Flipper Power) 1, solenoid 46 (Lower Right Flipper Hold) 1 |
| 42.647 | solenoid 45 0 |
| 43.619 | switch 112 written 0 |
| 43.631 | solenoid 46 0 |
| 44.620 | switch 114 written 1 |
| 44.629 | solenoid 47 (Lower Left Flipper Power) 1, solenoid 48 (Lower Left Flipper Hold) 1 |
| 44.660 | solenoid 47 0 |
| 45.621 | switch 114 written 0 |
| 45.630 | solenoid 48 0 |
| 46.622 | switch 118 written 1 |
| 46.628 | solenoids 47 and 48 1 |
| 46.663 | solenoid 47 0 |
| 47.623 | switch 118 written 0 |
| 47.638 | solenoid 48 0 |
| 48.624 | switch 116 written 1 |
| 48.642 | solenoids 45 and 46 1 |
| 48.669 | solenoid 45 0 |
| 49.626 | switch 116 written 0; solenoid 46 0 |
| 50.627 | switch 115 written 1 |
| 51.632 | switch 115 written 0 |

## Reading

The ROM treats public 112, 114, 116 and 118 at level 1 as a pressed cabinet button: each write of 1 pulses the power
winding and holds the hold winding until the write of 0. 116 fires the lower right flipper as 112 does and 118 the lower
left one as 114 does, so the ROM reads both optos of each button. The driver's mask byte for the flipper column is 0x00 and
WPC-95 reads the column complemented (`WPC_FLIPPERSW95` returns `~swMatrix`), so the contact the switch matrix sees at each
button rests open. 115 moved no flipper. The run proves emulator-facing polarity and causality, not opto construction or
which switches are fitted.
