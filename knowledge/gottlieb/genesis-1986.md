# Genesis (Gottlieb/Premier, 1986)

Coverage: **partial**. Identity, all six PinMAME driver variants, the complete System 80B controller address inventory, both 20-character alphanumeric display rows, runtime service-test and gameplay causality traces against the verified production ROM (`genesis.zip`), mechanism inventory, and observed playfield placements from the retained VPX table are established. No factory instruction manual or playboard location drawing for Game #705 is retained (Gottlieb manuals are absent from open archives and Cloudflare-gated on `pintech.app` and `pinside.com`), so physical wiring, contact polarity, Solenoid 3 / complement lamp drivers 48-50 / 32 unmapped matrix switches, full mechanism schematics, and validated spatial placements remain open.

The portable excerpts live under [evidence/excerpts/gottlieb.genesis.1986/](../../evidence/excerpts/gottlieb.genesis.1986/).

## Physical identity and firmware

IPDB #996 (Wayback capture `20250516153215id_`) and OPDB `Gr2wz-MLBob` identify **Genesis**, September 1986, Premier Technology (trade name Gottlieb), Model **705**, System 80B, 3,500 units, designed by John Trudeau with art by Don Marshall, Ken Hale, and Larry Day, and software by John Buras. The retained playfield artwork (`GenisisPF.png`) prints `no.705 "GENESIS"` on the lower-right apron margin.

The pinned PinMAME catalog (`46e1a01a0f73dc5ce163d98db1ae435883ecc450`, `src/wpc/gts80games.c:1374-1438`) declares six drivers sharing the exact same System 80B hardware configuration (`GEN_GTS80B`, `FLIP616` = `FLIP_SWNO(6, 16)`, `dispAlpha` two 20-character `CORE_SEG16` rows, `SNDBRD_GTS80B`, `GTS80_DISPALPHA`, `invSw = 0`, `gl_mGTS80BS1`):

- `genesis`: production English PROMs (`prom1.cpu` CRC `4a2f185c`, `prom2.cpu` CRC `ac9f3a0f`); all runtime evidence comes from this verified ROM set.
- `genesisf` (`#705X`, French) and `genesisg` (`#705Y`, German): localized game PROMs on the same sound ROMs.
- `genesifp`, `genesffp`, `genesgfp`: Flipprojets free-play builds replacing only `prom1` for credit handling on the same hardware.

## Controller contract

Use the [System 80B profile](../../controllers/pinmame/gts80b.json) at PinMAME `46e1a01a0f73dc5ce163d98db1ae435883ecc450`. Switch numbers are strobe digit then return digit (`00-77`); dedicated `-1` is the Slam Tilt input (with `invSw = 0`, public `0` is the normal state and public `1` is the slam state; physical contact construction requires the factory manual), and `-8..-2` are unused (`-4` has no diagnostic callback on `SNDBRD_GTS80B`).

Drive the lower flippers with `114` (left) and `112` (right). PinMAME copies them to matrix positions `06` and `16` every update via `FLIP_SWNO(6, 16)` (confirmed in Step 18 Switch Matrix Test: holding `114` reports `SWITCH 06 CLOSED`, holding `112` reports `SWITCH 16 CLOSED`) and synthesizes solenoids `47/48` (left) and `45/46` (right) while Game On (`Sol 10`) is active. Real flippers are cabinet-wired through Relay Q, not CPU-driven. Flipper lane-change switch `75` rotates the top `A-B-C` lane lamps (`L25-L27`); physical mounting of switch `75` requires the factory manual (the retained 1.0 VPX script sets `Controller.Switch(75)` in both flipper callbacks, whereas the corpus `Genesis (Premier 1986).vbs` script omits switch `75`).

Step 16 Lamp Test cycles lamps `2-11` and `15-47` while skipping the five relay/coil outputs on lamp drivers `0`, `1`, `12`, `13`, and `14`. Step 17 Relay & Solenoid Test pulses those five in exact order (`L00` Relay Q -> `L01` Relay T -> `L12` Motor Relay -> `L13` Auxiliary Lamp Relay -> `L14` Ball Release), followed by Solenoids `1` through `9`. Lamp `4` is Sound Command Bit 16 (`gts80.c:646`), not a bulb. Lamps `48-51` are hardware complements (`Z12` Q-bar) of `44-47`; `L51` is actively used as the alternating partner of `L47`, while `48-50` remain unknown without the factory manual.

CPU DIP switches `1-32` are displayed as four hex bytes in Step 19 (`40 C1 DB FF`). On `GTS80BS1` (`gts80s.c:999`), the Y-CPU reads `s80bs1_sound_input_r` at `$6000`; a static opcode scan of `genesis.zip` shows `yrom2.snd` reads `$6000` bit 6 (`BIT $6000; BVS +3` at `0xe0e0`, inverse of DIP `33` sound test) and bit 7 (`speech DRQ` at `0xe115` and `0xe7fc`), leaving `34-36` unused and `37-42` unknown without the sound-board parts list.

## Ball transport, mechanisms, and proven ROM findings

- **Two-ball trough and outhole:** Outhole switch `55` triggers Solenoid `9` (Outhole Kicker) to feed the trough; `#2 Trough` switch `74` is closed when both balls rest in the trough. Lamp driver `14` pulses the Ball Release coil to serve a ball to the manual plunger lane.
- **Vari-Target (proven Solenoid 1 reset):** Four progressive switches (`40`, `50`, `60`, `70`) light `L5-L8` (`10,000`-`40,000`). The gameplay probe proves the ROM fires **Solenoid 1** at every ball serve and after Vari-Target stroke/release to reset the ratcheting Vari-Target. The retained VPX script comments out `SolCallback(1)` because it simulates a mechanical spring return instead.
- **Center 3-bank drop targets:** Switches `41`, `51`, and `61` hold closed while down; completing all three fires **Solenoid 6** to reset the bank (also pulsed at power-up and each ball serve).
- **Arms Lock and Legs Lock kickers:** Upper-left Arms Lock (`43`) fires **Solenoid 5** and awards an `A-R-M-S` letter; upper-right Legs Lock (`73`) fires **Solenoid 2** and awards a `L-E-G-S` letter. Both trigger flasher bursts on **Solenoids 4 and 7** and support 2-ball multiball capture when enabled.
- **Regenerator / Lifeforce robot:** Under the tinted center playfield window sits the Lifeforce robot reveal mechanism driven by **Lamp 12 (Motor Relay)** and illuminated by an auxiliary lamp show driven by **Lamp 13 (Auxiliary Lamp Relay)** (IPDB notes flashers around the robot and behind the translite) plus four controlled colored lamps (`L15` blue, `L16` green, `L17` orange/amber, `L18` red) positioned as two co-located pairs along the mid-playfield upper edge of the Regenerator window (`y ≈ 0.515`).
- **Ramp flashers (`Sol 4` and `Sol 7`):** `gts80.c` types both Solenoid 4 and Solenoid 7 as two `#67` bulbs with a 4 Ohm resistor; `gts80.c:670` has a copy-paste comment calling Solenoid 7 "Left Ramp flashers", while the retained VPX script binds `SolCallback(4)` to left lights (`fl2`, `fl3`) and `SolCallback(7)` to right lights (`fr2`, `fr3`).
- **Parallel scoring switches:** Return inlanes share switch `44` (flashing `L19` `SPOT LETTER`), four pop bumpers share switch `71` (coils fire independently via skirt switches/driver boards), and both slingshots share switch `72`.
- **Alternating `L47`/`L51` pair:** `L47` lights Right Outlane `50,000` (`l47`) and Left Kicking Target `10,000` (`l47b`); its hardware complement `L51` lights Left Outlane `50,000` (`l51`) and Right Kicking Target `10,000` (`l51b`).

## Spatial evidence and remaining blockers

Playfield coordinates come from `Genesis (Gottlieb 1986) 1.0.vpx` (`952 x 1974` VPX units, normalized via `x / 952.0`, `y / 1974.0`; details in [spatial-mapping.txt](../../evidence/excerpts/gottlieb.genesis.1986/spatial-mapping.txt) and [reports/spatial/gottlieb/genesis-1986.md](../../reports/spatial/gottlieb/genesis-1986.md)). Every placement remains `observed` because no factory location drawing is retained for a callout check:

- Obtain the factory Gottlieb Genesis (#705) Instruction Manual and schematics to verify physical wiring, contact construction/polarity, relay/switch mounting locations, DIP switch table, Solenoid 3 fitment, complement drivers `48-50`, and the 32 unmapped switch matrix addresses (`00-05`, `10-15`, `20-26`, `30-36`, `46`, `56`, `66`, `76`, `67`, `77`).
- Place the 17 body-part letter lamps (`L28-L44`: `A-R-M-S`, `B-R-A-I-N`, `B-O-D-Y`, `L-E-G-S`): the retained VPX table models them only as upright `Flasher` decal sprites (`A_RMS`..`LEGS_`) at `y = 414.09`, which are excluded per `docs/SPATIAL.md`; their physical socket locations require the factory manual.
- Place trough switch `74`, flipper lane-change switch `75`, and GI `0` playboard illumination sockets (none modeled as physical objects in the retained VPX table).
- Validate playfield switch, lamp, flasher, and coil placements against the factory playboard location drawing and measure physical lamp sockets (including the co-located mid-playfield Regenerator pairs `L15`/`L17` and `L16`/`L18`).
