# Genie (1979): retained runtime bindings

Source: `extracted/script.vbs`, SHA-256 `1827b90b725c7806ea5f17c3de19ec007c74fe0150f7473c236c89a0ea72b417`. Line numbers count CR, LF and
CRLF each as one line end. Transcribed by a curator from the code, 2027-01-01. This records what the retained table does.

The table declares `cGameName="genie"`, UseSolenoids=1, UseLamps=1, UseGI=0 (line 5), and loads `GTS1.VBS` (8). It disables mechanism
handling (99). After two seconds a timer restores the solenoid mask (109). The tilt switch is 4 (116).

## SolCallback assignments (complete region, lines 65-85)

| Public address | Callback behavior |
| --- | --- |
| 1 | bsTrough.SolOut |
| 2 | sound "Knocker" |
| 3, 4, 5 | sounds "Chime1", "Chime2", "Chime3" |
| 6 | bsSaucer.SolOut |
| 7 | dtDrop1.SolDropUp |
| 8 | dtDrop2.SolDropUp |
| 17 | vpmNudge.SolGameOn |
| sLLFlipper | LeftFlipper and LeftFlipper1 move together |
| sLRFlipper | RightFliper: RightFlipper, RightFlipper1 and RightFlipper2 move together (77-85) |

## Outhole, kickout hole and targets (lines 120-134)

`bsTrough.initnotrough BallExit, 66, 60, 14` models a one-ball outhole with switch 66; `Drain_Hit` adds the ball to it (218).
`bsSaucer.InitSaucer TopHole, 41, 235, 6` models the kickout hole with switch 41; `TopHole_Hit` adds the ball (217). Angles and forces are
the table's own tuning.

| Instance | Objects in ordered InitDrop array | Switch array | Reset |
| --- | --- | --- | --- |
| dtDrop1 | sw20, sw21, sw23, sw24 | 20, 21, 23, 24 | solenoid 7 |
| dtDrop2 | sw30, sw70, sw31, sw71, sw60, sw74, sw61 | 30, 70, 31, 71, 60, 74, 61 | solenoid 8 |

The hit handlers call the positions of these arrays (236-247), except that `Sw61_Hit` calls position 6 and `Sw74_Hit` position 7, where the
array has 74 and 61. In this table those two targets report each other's switch.

## Direct switch handlers (complete region, lines 152-254 and 406-431)

| Address | Bound object(s) | Assertion |
| --- | --- | --- |
| 10 | SW10A, SW10B | set 1 at Hit, 0 at UnHit |
| 11 | SW11A, SW11B | set 1 at Hit, 0 at UnHit |
| 13 | SW13A, SW13B | set 1 at Hit, 0 at UnHit |
| 14 | SW14A, SW14B | set 1 at Hit, 0 at UnHit |
| 54 | SW54A, SW54B | set 1 at Hit, 0 at UnHit |
| 63 | SW63A, SW63B, SW63C | set 1 at Hit, 0 at UnHit |
| 73 | SW73A, SW73B | set 1 at Hit, 0 at UnHit |
| 53 | SW53A, SW53B, SW53C | set 1 at Hit, 0 at UnHit |
| 64 | SW64A, SW64B | set 1 at Hit, 0 at UnHit |
| 33 | SW33 | PulseSw at every Spin |
| 40, 44, 51, 63 | SW40, SW44, SW51, SW63 | PulseSw |
| 50 | sw50a, sw50d, SW50e, SW50f, sw50g, sw50h, sw50i | PulseSw |
| 43 | Bumper1 | PulseSw |
| 53 | Bumper2, Bumper3 | PulseSw |
| 50 | RightSlingShot, LeftSlingShot (406, 424) | PulseSw. The machine has one kicking rubber, at the left |

## Lamp region (complete assignments, lines 269-304)

`Set Lights(n)` puts each lamp's state on the light of its number, one to one: 4 on l4p, 5 to 33 on l5 to l33, 36 on l36. Lights 150 to
154, which no output drives, are Light1 to Light5 under the star buttons. Line 399 turns on the collection GI for good.

## Option dialog (lines 366-385)

The title is "System 1 (Multi-Mode sound) - DIP switches". Besides the options of the CPU board it offers two that belong to the sound board:
"Sound settings", mask 80000000 hex (public DIP 32), off "sounds", on "tones"; and "Attract tune", mask 10000000 hex (public DIP 29), off "no attract
tune", on "attract tune played every 6 minutes".
