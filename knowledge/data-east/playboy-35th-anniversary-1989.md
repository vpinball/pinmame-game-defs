# Data East Playboy 35th Anniversary (1989)

Machine definition: `machines/partial/data-east/playboy-35th-anniversary-1989.json`

## Identity and controller contract

Pinned PinMAME publishes one driver only: `play_a24`, from `CORE_GAMEDEF(play,a24,...)`. An exhaustive search found no `CORE_CLONEDEF` and no second catalog driver for the title. The single-driver record is deliberate, not an overlooked clone family.

`INITGAMES11(play, GEN_DE, de_dispAlpha2, FLIP1516, SNDBRD_DE1S, 0, S11_MUXDELAY)` must be decoded against `core_tGameData`, not guessed from local argument names. It sets generation `GEN_DE` (`0x1000`), display layout `de_dispAlpha2`, `hw.flippers=FLIP1516`, zero switch/lamp/custom-solenoid offsets, `hw.soundBoard=SNDBRD_DE1S`, `hw.display=0`, `hw.gameSpecific1=S11_MUXDELAY`, and `sxx.muxSol=10`. The display layout supplies two seven-character alphanumeric and two seven-character numeric displays; all are controlled backbox devices with `not_applicable` playfield spatial records.

`S11_MUXDELAY` is bit `0x10`, documented as “delay mux solenoid by one IRQ.” In `pia0b_w`, Playboy retains the current PIA port-B byte and publishes the previous byte. `updsol` then uses solenoid 10/K1 to expose the common eight drivers as A-side public outputs 1-8 or C-side 25-32. This compensates for the ROM's relay timing so the decoded public states land in the correct bank. A VPX-style recreation consuming PinMAME outputs 1-8 and 25-32 must not add another delay or rebuild the raw mux. A raw PIA/board emulator must reproduce the one-IRQ latch; a physical recreation may still model K1 relay construction and sound.

Pinned `s11.c` types output 9 as a bulb, 11 as GI, 12-15 as bulbs, and 25-32 as eight muxed #89 bulbs under K1 at output 10. The manual instead fits physical coils at 25-30 and 32, with branch 31 unfitted. The core type is output/PWM metadata, not physical-fitment authority, so the disagreement stays a conflict.

## Address coverage

- Inputs enumerate service switches -7/-6, DIP/jumper 0, and matrix addresses 1-64.
- Outputs enumerate lamps 1-64 and System 11 public solenoids 1-50.
- Solenoid 23 is Game On; 24 is unused; 33-44 are inert; 45-48 are synthetic lower-flipper winding states; 49 is a simulation-only shooter state; 50 is reserved.
- Solenoid 10 is K1, which selects the C-bank block at public outputs 25-32.

The controller id is `pinmame.dataeast`, not `pinmame.system-11`: sharing PinMAME's `s11.c` implementation does not turn the physical Data East CPU/driver board into Williams System 11 hardware. The reviewed shared profile now supplies the platform address contract. The machine-level `inversion_applied_by_emulator` flag is true because consumers receive normalized public states and must not invert them again. Independently, `INITGAMES11` leaves Playboy's per-game `wpc.invSw` array all zeroes.

The manual prints physical flipper EOS contacts at matrix 15/16, but `FLIP1516` makes the non-fliptronic core overwrite those public addresses with left/right cabinet-button state. This is a PinMAME public-address behavior rather than a description of the physical EOS wiring, and no physical EOS state can be inferred from them. The button state comes from PinMAME's flipper column, `CORE_FLIPPERSWCOL` (internal column 11), which `core_swSeq2m(n) = n + 7` publishes at switches 81-88: with keyboard handling off `core_updateSw` copies the right button (82) into 16 and the left button (84) into 15 on every update, and fabricates 45/46 from 82 and 47/48 from 84. **A recreation drives 82/84, never 15/16**; a write to 15/16 is overwritten on the next update. The other six column positions are end-of-stroke and upper-button bits this driver does not use and the ROM cannot read, so they are recorded unused. The retained table never writes 15/16: its flipper keys reach `DE2.VBS` `vpmKeyDown`/`vpmKeyUp`, which write `swLRFlip = 82` and `swLLFlip = 84` (`DE2.VBS`, unlike `DE.VBS`, names the staged upper keys 81/83).

## Lamp mapping and object accounting

The active table uses `SetLamp`: 16 active occurrences, with no `Lampz.MassAssign` and no `vpmMapLights`. Mapping claims therefore remain specific to this retained implementation.

Only 55 numeric `L*` Light objects exist for 64 addresses. The nine absent names are 26, 32, and 57-63. They are not missing outputs: `UpdateLamps` explicitly routes all nine to same-number Flasher objects, and the manual location drawing puts those exact addresses in a separate backbox/back-panel box. They therefore have controlled `not_applicable` playfield-spatial records. The drawing does not locate PINBALL-letter lamps 41, 49, 53-56, or 64 in either its backbox box or playfield plan. Their same-number table objects are presentation proxies flagged as backglass; those centers are withheld without turning the manual's silence into a false playfield claim.

Numeric Light objects 41, 49, 53, 54, 55, 56, and 64 are executable consumers but are flagged `is_backglass=true` in the retained table. The manual location drawing does not locate these PINBALL-letter lamps in either its backbox box or playfield plan. Their names prove consumption, not a physical socket plane, so their coordinates are withheld as unresolved placement evidence rather than classified as a source conflict. All remaining Light centers are only candidate placement evidence.

## Mechanism topology

Script causality plus manual construction establishes a serial three-ball trough and eject, outhole feeder, VUK, Champagne saucer, two-sensor Grotto path with kickout, three-face resetting drop bank, Laser Kick outlane kickback, two flippers, two slingshots, three pop bumpers, seven fixed PLAYBOY standups, three fixed center standups, manual shooter, and passive lanes/ramps/spinner. The fixed target banks are not drop banks: their drawings show independent leaf-switch stations and no reset coil.

The printed coil/flash location page adds a separate backbox inset to the playfield plan. It proves that outputs 3, 4, 8, 9, 12, 14 and 15 include backbox bulbs even though every retained VPX effect for those outputs sits in playfield space; output 12's four clear inset symbols already equal its complete schematic quantity. Three 5/6-like and two 13/16-like inset glyphs remain deliberately unassigned. The certain per-address minima are retained in the output notes. The diagram supports physical-plane classification and broad feature locations, but its grouped bubbles, unresolved small digits and lack of a registered coordinate frame do not support normalized socket centers.

The Laser Kick uses candidate Kicker001 geometry because `Kicker001_Hit` explicitly publishes switch 17. The off-bounds sw17 helper and unbound visible sw17a are excluded. On this CPU board only the trigger switch and the enable line reach the six switched drivers, no PIA line does, so the wiring gives these coils no public address. The record uses the project's convention, the order of Data East's later REV.B board (docs/PLATFORMS.md): 17=SP4 left pop, 18=SP2 right pop, 19=SP1 center pop, 20=SP3 left slingshot, 21=SP5 right slingshot and 22=SP6, unfitted. An earlier version of this record had 17=SP1, 18=SP3, 19=SP4, 20=SP6, 21=SP5 and 22=SP2. **Public 17-22 always read 0**: PinMAME would publish the PIA lines there, and the program sets all six high at start-up and never lets one fall. A recreation fires the coils from their switches. The manual, retained table geometry, and working script agree on the pop switches: Bumper2 is the center pop at switch 47 and Bumper3 is the right pop at switch 48; their SP1/SP2 coils are public outputs 19 and 18. Hidden Grotto transfer construction and special-solenoid pulse timing remain unresolved.

## Literal transcription and reconciliation

The 76-page manual has SHA-256 `0c4be366c30942919b7101c69acfb6563ac8bc6cd5aaaac0bad24ae5b9b1afa7` and a 76,678-character text layer. That layer was not trusted for multi-column tables: all decisive switch, lamp, coil and construction cells were read from 300/400 dpi renders. Excerpts preserve printed capitalization, abbreviations and typos such as `Ctr 3 Bank-Mid`, `DropTar. 50K`, `pinbAll`, `mansIon`, schematic `23-1200`, and chart `12-1200`. Normalized semantic labels appear only in the machine record, while disagreements remain in its reconciliation conflicts.

## Retained table and geometry

The table SHA-256 is `3b32aeacee1c5beb1c723e6e1bba79ae269deb36cc56101201b5d171a7a8336b`, contains 1,748 gameitems, and binds `Const cGameName = "play_a24"`. Its exact bounds are right 952 and bottom 1974. Both values are asserted before normalization, and no other machine's geometry is reused.

## Runtime diagnostic evidence

Two successful LibPinMAME runs used ROM archive SHA-256 `194feee96aec0a6000dffb31af0baa5f133f00507c532b61148a56d5cde02e27`, native-library SHA-256 `ca33d8fd92ff8f797db2628604db50ae02c8d6b95cd0d6718ce74833980d145d`, and fresh isolated state directories. Hash-pinned raw-run checkpoints matched the English `SWITCH TEST` and `COIL TEST` titles. The automatic scenario observed one complete ordered output cycle: `1, 10, 25, 2, 10, 26, 3, 10, 27, 4, 10, 28, 5, 10, 29, 6, 10, 30, 7, 8, 10, 32, 9, 10, 11, 12, 13, 14, 15, 16`. This validates that K1 interleaves the left and right public banks in the ROM's own diagnostic sequence; it does not by itself identify physical bulb or coil fitment. Watched branch 31 did not appear in that captured cycle, but the negative observation does not prove the address dead or unfitted.

The named flipper actions have held-state readback: public switch 15 was active with synthetic outputs 47/48, and public switch 16 was active with 45/46. The runtime source is consequently attached to those six public assertions. The remaining direct pulse actions ran while the ROM's automatic Coil Test continued, had no held-state switch readback, and cannot exercise the driver's empty `ssSw` mapping. They make no claim about switch delivery, special-solenoid causality, or public outputs 17-22.

## Coverage and blockers

Status remains `partial`; `coverage.missing` is [`output_semantics`, `mechanism_behavior`, `polarity`, `spatial_placement`, `unresolved_conflicts`].

- `output_semantics`: callback group aliases/comments and core C-bank bulb typing disagree with printed physical functions.
- `mechanism_behavior`: hidden Grotto transfer geometry and hardware-triggered special-coil pulse behavior are absent.
- `polarity`: no original-machine trace reconciles the K1 relay, the flipper windings, and raw versus decoded output states. The controller-facing level of switches 15/16 is settled: `core_updateSw` copies the cabinet-button bits at 82/84 into them.
- `spatial_placement`: table objects are presentation candidates, flash groups lack socket surveys, and seven routed PINBALL lamps are not located by the manual's drawing at all.
- `unresolved_conflicts`: seven source disagreements remain first-class. Three further records, the flipper end-of-stroke naming pair and the table's background flasher on public 19, are kept as ignored and do not block.

## Recreation boundary

Consume PinMAME's decoded public mux outputs without adding another IRQ delay. Read public 15/16 as flipper-button state rather than physical EOS contacts, and drive the buttons at 82/84. Do not convert presentation proxies into extra hardware, infer socket locations from names, or erase the manual/core and manual/table disagreements.
