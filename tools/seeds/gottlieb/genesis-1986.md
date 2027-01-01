# Genesis (Gottlieb/Premier, 1986)

Coverage: **author ready**. The switch matrix, the playboard drawing and the driver board of the factory manual come from photographs that owners posted; the ROM's service tests and a set of gameplay runs confirm the addresses and show the rules; photographs of several boards and machines place the parts.

The excerpts live under [evidence/excerpts/gottlieb.genesis.1986/](../../evidence/excerpts/gottlieb.genesis.1986/).

## Physical identity and firmware

IPDB #996 (Wayback capture `20250516153215id_`) and OPDB `Gr2wz-MLBob` identify **Genesis**, September 1986, Premier Technology (trade name Gottlieb), Model **705**, System 80B, 3,500 units, designed by John Trudeau with art by Don Marshall, Ken Hale and Larry Day, and software by John Buras. The playfield prints `no.705 "GENESIS"` on the lower-right apron margin, and the manual's sheets are marked USED ON GAME #705.

The pinned PinMAME catalog (`46e1a01a0f73dc5ce163d98db1ae435883ecc450`, `src/wpc/gts80games.c:1374-1438`) declares six drivers with the same System 80B hardware (`GEN_GTS80B`, `FLIP616` = `FLIP_SWNO(6, 16)`, `dispAlpha` with two 20-character `CORE_SEG16` rows, `SNDBRD_GTS80B`, `GTS80_DISPALPHA`, `invSw = 0`, `gl_mGTS80BS1`):

- `genesis`: production English PROMs (`prom1.cpu` CRC `4a2f185c`, `prom2.cpu` CRC `ac9f3a0f`); all runs here use this set.
- `genesisf` (`#705X`, French) and `genesisg` (`#705Y`, German): localized game PROMs on the same sound ROMs.
- `genesifp`, `genesffp`, `genesgfp`: Flipprojets free-play builds that replace only `prom1`.

## Controller contract

Use the [System 80B profile](../../controllers/pinmame/gts80b.json). Switch numbers are strobe digit, then return digit. Every contact that the factory matrix draws is normally open and reads 1 when closed. Input `-1`, the slam switch, is closed at rest in the door; public 0 is that normal state.

Drive the flippers with `114` (left) and `112` (right). PinMAME copies them to matrix `06` and `16`, which the cabinet wires as the advance buttons for entering initials, and makes up solenoids `47/48` and `45/46` from them while the game is on. The real buttons carry the coil current themselves, from relay Q's +24 V. The right flipper also closes its own contact, switch `75`, when it rises; PinMAME does not do that by itself, so the table has to.

With relay Q off the flippers, pop bumpers, kicking rubbers and kicking targets have no power. The bumpers, rubbers and targets fire from their own contacts without the CPU; the matrix contacts beside them (`71`, `72`, `45`, `65`) only score.

These lamp addresses are not simple bulbs:

| Lamp | Load |
| --- | --- |
| 0 | Relay Q, game over: power for everything above |
| 1 | Relay T, tilt: energized, it darkens the playboard illumination |
| 4 | Sound command bit 16 |
| 12 | Relay A, the robot's motor |
| 13 | Relay B, the chasing #67 bulbs beside the robot and in the lightbox |
| 14 | Ball release coil |
| 51 | The reverse of lamp 47, from the same latch |

Lamp drivers 48 to 50 and solenoid 3 have no load. Solenoids 4 and 7 are the #67 bulbs at the ramps.

The five switches of each coin chute choose the credits per coin. One of them alone gives 7 credits for 2 coins, 9, 5, 3 or 2 credits, at every chute alike. On the sound board only the input behind PinMAME's DIP 33 is read: the Y-CPU tests bit 6 of `$6000` at `$C0E0`. Hollywood Heat's manual shows the push button SW1 TEST on that line of the System 80B sound board; Genesis's own sheet was not found. Inputs 34 to 42 do nothing.

## Mechanisms

- **Trough.** Two balls. The outhole closes `55`, solenoid 9 kicks the ball into the trough, and `74` closes when both are there. Lamp 14 is a pulse of about 1.2 s; it pushes one ball to the shooter lane.
- **Vari-target.** The ball pushes it back along its slot and it stays where it stopped. Positions `40`, `50`, `60` and `70` score 10,000 to 40,000 and light L5 to L8. Solenoid 1 releases it 0.5 to 0.8 s after the last contact. **Switch 40 has to be open while the target is at rest.** With 40 held closed the ROM scores 10,000 and fires solenoid 1 again and again, although the factory drawing shows the wiper at contact 1. The retained table leaves solenoid 1 out.
- **Drop targets.** `41`, `51`, `61` stay closed while their targets are down. Solenoid 6 raises all three, at power-up, at every ball and after the third has gone down.
- **Top left hole (`43`, solenoid 5) and top right kicker (`73`, solenoid 2).** The ramps lead to them. A ball gives a letter of ARMS or LEGS and is kicked out about 1.5 s later; one that stays is kicked again every two seconds.
- **Two-ball play.** With a body part complete the ROM can keep the ball in the hole: it pulses lamp 14 for a second ball, doubles the scoring multiplier, and kicks the held ball out once the other ball has scored. In the runs the left hole did this with BRAIN complete and with BRAIN and BODY complete; the right kicker kicked the ball out as usual until LEGS was complete too, and on the second ball it released none. The full rule was not worked out. A table only has to follow the coils and must not release a ball by itself.
- **Regenerator.** See below.

## The Lifeforce robot

A dark window covers the opening in the middle of the board. The robot stands below it on a carrier whose black side faces the window at rest. A 2-1/2 RPM gear motor at the front end turns the carrier once around, which takes 24 seconds.

Once ARMS, BRAIN, BODY and LEGS are complete, L24 LIFE FORCE flashes. A full stroke of the vari-target then makes the ROM pulse lamp 12 for 0.15 s. Relay A holds itself through the motor's zero position switch until the carrier is back at rest, so the ROM sends nothing more and has no switch to watch. Lamp 13 rises at the same moment and stays on for about 17 s. To recreate it, start one revolution at the rising edge of lamp 12 and end it at the rest position; do not stop the motor when lamp 12 falls.

While lamp 13 is on, an auxiliary board of its own steps five pairs of #67 bulbs, five bulbs on each side of the opening, and a second board does the same in the lightbox. PinMAME publishes only the relay, so the chase has to be made by the table. Which bulb of the window belongs to which pair is not known. In play lamp 13 blinks once for a letter and six times for a complete part.

Four coloured windows lie at the rear edge of the opening, below the board: L15 ARMS, blue, and L17 BRAIN, orange, on the left; L16 LEGS, green, and L18 BODY, red, on the right. They show which parts are complete.

## Rules that the lamps follow

From the instruction card and the runs, with PinMAME's default option switches:

- ARMS comes from the left hole, LEGS from the right kicker, BRAIN from the two side lanes, BODY from completed top lanes. A full vari-target stroke gives a letter too; with SPOT LETTER flashing after a return rollover it gives one in every part. The letters are L28 to L44 on the upright panel behind the board.
- Each completed part advances the scoring multiplier. Three parts light the extra ball, all four light the specials at the kicking targets, which change sides with each other (S31 and S32 change both rules).
- L47 and L51 take turns: 10,000 at one kicking target with 50,000 at the outside rollover of the other side.

## Positions

The retained table draws its playfield from a scan of a real bare board. Holes, slots and inserts are read on that scan and confirmed on photographs of other boards. Cameras fitted to the photographs place the parts that are not on the board's surface: the robot's bulbs and windows below it and the letters on the panel behind it. The tilt contact on the playboard, the trough switch, the ball release and seventeen bulbs of the general illumination, which the table does not model, have places too. See the [spatial report](../../reports/spatial/gottlieb/genesis-1986.md).

Coin, start, play/test, tilt and slam contacts in the cabinet follow the manufacturer's System 80B cabinet drawing E-25888, in the copy printed in Robo-War's manual, because Genesis's own cabinet sheet was not found. The ROM and the table use the same addresses.
