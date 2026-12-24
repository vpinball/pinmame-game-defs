# Sinbad WS 1.0: retained runtime bindings

Source: `extracted/script.vbs`, SHA-256
`141485632ab55afb2f52cc369602edeb7f206261974d9ca6b01dd69e423bb7df`.
The embedded script uses Windows-1252 encoding and mixes CR, LF and CRLF line ends; line numbers count every one of them
as a line end. Transcribed by a curator from the code, 2026-12-24. This records what the retained table does.

The table declares `cGameName="sinbad"` (line 789), loads `gts1.vbs` (792), and sets UseSolenoids=1, UseLamps=0, UseGI=1. It
disables mechanism handling (920). After two seconds a timer restores the solenoid mask (933). The tilt switch is 4 (941).

## SolCallback assignments (complete region, lines 798-811)

| Public address | Callback behavior |
| --- | --- |
| 1 | bsTrough.SolOut |
| 2 | knocker sound |
| 3 | sound "10pts" |
| 4 | sound "100pts" |
| 5 | sound "1000pts" |
| 6 (`WYTar`) | WYRaised: half a second later dtDropW.DropSol_On |
| 7 (`PTar`) | PRaised: half a second later dtDropP.DropSol_On |
| 8 (`RTar`) | RRaised: half a second later dtDropR.DropSol_On |
| sLLFlipper | SolLFlipper: LeftFlipper and Flipper2 move together (858-864) |
| sLRFlipper | SolRFlipper: RightFlipper and Flipper1 move together (866-871) |

## Ball stack and targets (lines 945-959)

`bsTrough.initnotrough ballrelease, 66, 55, 6` models a one-ball outhole with switch 66. `Drain_Hit` adds the ball to it
(1423). The launch values are the table's own tuning.

| Instance | Objects in ordered InitDrop array | Switch array | Reset |
| --- | --- | --- | --- |
| dtDropW | TW1, TY1, TY2 | 20, 21, 24 | solenoid 6 |
| dtDropP | TP1, TP2, TP3 | 30, 31, 34 | solenoid 7 |
| dtDropR | TR1, TR2, TR3, TR4 | 50, 51, 60, 61 | solenoid 8 |

## Direct switch handlers (complete region, lines 1335-1430)

| Address | Bound object(s) | Assertion |
| --- | --- | --- |
| 10 | Spinner1 | PulseSw at every Spin |
| 14 | Bumper1, Bumper2 | PulseSw |
| 40 | SW40, SW40b | set 1 at Hit, 0 at UnHit |
| 41 | SW41 | set 1 at Hit, 0 at UnHit |
| 41 | TargetSW41a, TargetSW41c | PulseSw |
| 44 | SW44, SW44b | set 1 at Hit, 0 at UnHit |
| 54 | SW54a to SW54h | PulseSw |
| 70 | SW70 | set 1 at Hit, 0 at UnHit |
| 71 | SW71 | set 1 at Hit, 0 at UnHit |
| 74 | SW74a to SW74d | set 1 at Hit, 0 at UnHit; the light LS74a to LS74d of the same button goes out meanwhile |
| 60 | LeftSlingshot, RightSlingshot (1399-1400) | PulseSw. The table has no such objects, so the handlers never run |
| 64 | TargetExtraBall (1401) | PulseSw. No such object either |

## Lamp region (complete assignments, lines 1493-1528)

`NFadeL` puts each lamp's state on the light of its number, one to one: 4 to 11 on L4 to L11 and 14 to 34 on L14
to L34. Lamps 1 to 4 are read once more for the backglass texts Game Over, Tilt, High Score To Date and Same Player
Shoots Again. There is no light for 12, 13, 35 and 36. The lights are inserts without a bulb. The
general illumination is the lights GIPL1 to GIPL42 (array aGiLights, lines 145-147), which no controller output drives.
Of these, GIPL30 to 33 and GIPL37 to 40 stand behind the drop targets: a dropped target turns its light on, the bank reset
turns them off. The hit handler of TargetSW41a turns GIPL34 off for a moment.
