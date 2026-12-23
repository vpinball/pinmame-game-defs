# Maverick VPX script bindings

Source: `script.vbs` embedded in "Maverick (Data East 1994) VPW v1.3.vpx" (script SHA-256 `684e97edb6c6e65e4769a38691b4e20808f2180456f2380cdc3d0b17f267eb8e`), summarized factually. cGameName `mav_402`.

## Solenoid callbacks (lines 107-139)

| Output | Callback | Effect |
| --- | --- | --- |
| 1 | SolLockout | releases a ball from the trough stack to BallRelease |
| 2 | bsTroughKick.SolOut | kicks the ball held at 15 (BallRelease) into the shooter lane |
| 3 | SolSkillshot | fires the SkillShot plunger |
| 4 | SolLUBankAuto | drops all five targets 25-29 (the manual ties the autodrop to the center three) |
| 5 | SolLUBank | raises 25-29 |
| 6 | SolCDTBank | raises 22-24 |
| 7 | SolRDTBank | raises 33-36, and also asks for a target 37 that does not exist |
| 8 | vpmSolSound Knocker | sound only |
| 9 | SolRdiv | swaps the back-panel ramp diverter (diverterWall, PrimiDiverter2) |
| 11 | GIRelay | switches the G.I. lights; lit while 11 is off |
| 12 | LockRelease | opens the riverboat lock |
| 13 | SolLDTLwrBank | raises 17-21 |
| 14 | VukTopPop | lifts the ball held in TopVUK |
| 15 | SolBallDeflector | on: drops the wall Deflector_ON that turns an orbit ball into the paddle wheel, raises the wall Deflector_on2 across the wheel's mouth and lowers PDeflector001 along z; off: the reverse |
| 16 | SolWheel | turns the paddle wheel (RedWheel) while on |
| 22 | SolKickBack | fires the KickBack plunger under the left arch |
| 25-32 | flasher routines | the playfield flash lamps |
| sLRFlipper | SolRFlipper | moves RightFlipper |
| sLLFlipper | SolLFlipper | moves LeftFlipper |
| sURFlipper | SolURFlipper | moves URightFlipper; the VPM library's constant is 34 |

17-21 are commented out: the bumpers and slings act from the table's own hits. 10 has no callback.

## Switches

- Trough (lines 145-205): `bsTrough.InitSw 0,14,13,12,11,0,0,0`, a ball stack with no object per switch; `bsTroughKick.InitSaucer BallRelease,15,...`.
- Rollovers 16, 37-40, 47, 49, 52-55, 57, 60-62 set and clear their switch from the trigger of the same number (lines 460-510).
- 32, 44 and 56 pulse from gates; 30, 50 and 58 pulse from targets; 41-43 pulse from BumperTL, BumperB and BumperTR; 51 and 59 from the slingshot walls.
- Drop targets 17-29 and 33-36 use the DTHit routines (lines 770-905).
- 45 and 46 come from a two-position visible lock (`vLock.InitVlock`, lines 515-535), listed `sw46, sw45`; its trigger 45 lies nearer the backglass than 46.
- 31 is set while a ball rests in TopVUK and cleared by the kick (lines 540-575).

## Paddle wheel (lines 365-440)

A ball that passes the deflector into the wheel is carried through three helper kickers and dropped into the lock lane while the wheel turns.

## Lamps (lines 1397-1532)

Lamps map to the lights `l<n>`, with two lights each for 37, 46 and 55 and a pair of bulbs in each bumper cap. Lamp 9 drives only the sprite F9; 33-35 drive only the primitives PrimL33-PrimL35. 63 and 64 light the cabinet buttons.

## Table defects noted (not machine facts)

- SolRDTBank raises a target 37; 37 is the first top lane rollover.
- SolLUBankAuto drops five targets where the manual's autodrop acts on the center three.
