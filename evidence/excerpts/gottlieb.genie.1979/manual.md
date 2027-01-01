# Gottlieb's instruction manual for Genie

"Genie", D. Gottlieb & Co., 22 page images on Scribd (document 223468180, uploaded by Tatooinesky). The digests of all images are in the
retained `pages.manifest.json`, SHA-256 `a7123eb3308682d4b1ca83cf63befca663bf7f3d16c98715e0666b8714ebf883`. Image N shows printed page N-2.
Transcribed by a curator on 2027-01-01. Running text is given in short, tables in full unless stated.

Printed pages 15 to 19 are the schematics C-19393, C-19410, C-19273, C-19271 and C-19272, and page 11 is C-19389. `factory-drawings.md` transcribes the
same six sheets from other copies; the sheets here show the same wires, pins and part numbers.

## Operation and bookkeeping (printed pages 1 to 6)

- Anti-cheat switches: one on the front door and one in the ball roll assembly, both normally closed. Opening one ends the game, and the coin chutes and the
  replay button stay dead for three seconds.
- Bookkeeping: the play/test button on the front door advances the steps. "Switch Button #25 on A1, the CPU control board" sets the figure on display to
  zero; the next press of the play/test button enters the zero. Without a press for 60 seconds the game returns to play.
- Replay scores and high game to date (steps 7 to 10): reset the figure with button #25, then the replay button raises it by 10,000 a press, or
  steadily while it is held; the play/test button enters it. A replay score left at zero is never awarded.
- Step 13: lamps, solenoids and switches in turn. A solenoid that fails or a switch that is closed does not stop the test; its number stands in the
  ball-in-play display. The game then returns to play, and does so at once if a tilt switch closes or an anti-cheat switch opens.
- Solenoids: 1 Outhole, 2 Knocker, 3 Tens, 4 Hundreds, 5 Thousands, 6 Kickout Hole, 7 Yellow Target Bank Reset, 8 Red and White Target Bank Reset.
- "NOTE: Genie Uses Prom Marked 'L'".

## Location drawing (printed page 5)

The sheet draws the playfield with every controlled lamp as a numbered circle and every switch with its number. Its switch list has "Outside Rollovers (2)"
for 73, where the switch sheet C-19273 prints (3); the drawing shows SW.73 at two lanes. Switch 50 is written at nine places beside the plastics, 54 at two
lanes, 63 at three lanes and one target, 64 at two buttons. The general illumination is not drawn.

Centres read on page image 07, in its pixels. The part names are those of the spatial report; `sw` names are the drop targets.

| Part | x | y |
| --- | ---: | ---: |
| insert L16 | 330.8 | 170 |
| insert L15 | 370.8 | 170 |
| insert L13 | 408.8 | 170.8 |
| insert L14 | 448.4 | 171.2 |
| insert L12 | 180 | 226.4 |
| insert L11 | 117.2 | 270 |
| insert L18 | 488 | 293.2 |
| insert L5 | 296 | 434 |
| insert L6 | 366.8 | 474.8 |
| insert L36 | 441.2 | 468.8 |
| insert L17 | 465.2 | 499.6 |
| insert L9 | 86.8 | 488.4 |
| insert L10 | 116.4 | 488 |
| insert L8 | 146.4 | 488 |
| insert L7 | 178 | 488.4 |
| insert L32 | 340.8 | 584.4 |
| insert L33 | 376 | 597.6 |
| insert L19 | 306.8 | 625.2 |
| insert L20 | 297.2 | 650.8 |
| insert L22 | 286.8 | 677.6 |
| insert L21 | 276 | 704 |
| insert L31 | 346.4 | 625.2 |
| insert L30 | 339.6 | 642.4 |
| insert L29 | 333.2 | 660 |
| insert L28 | 326.4 | 677.2 |
| insert L27 | 320 | 694 |
| insert L26 | 312.8 | 712 |
| insert L25 | 306 | 728.4 |
| insert L24 | 299.2 | 745.6 |
| insert L23 | 292.4 | 762.8 |
| insert L4 | 291.6 | 821.6 |
| lane 10A | 329.6 | 210.8 |
| lane 11A | 369.6 | 212 |
| lane 13A | 408 | 212 |
| lane 14A | 448.4 | 213.2 |
| lane 10B | 86 | 527.2 |
| lane 11B | 115.2 | 527.2 |
| lane 13B | 146 | 527.2 |
| lane 14B | 176.8 | 527.2 |
| lane 63A | 510.4 | 365.6 |
| lane 63B | 87.2 | 367.6 |
| lane 63C | 481.2 | 610.4 |
| lane 54A | 146.4 | 684.4 |
| lane 54B | 506.4 | 620.8 |
| lane 73A | 127.6 | 746.4 |
| lane 73B | 505.2 | 714.4 |
| star button 1 | 154.4 | 278.8 |
| star button 2 | 176.8 | 351.6 |
| star button 3 | 196.8 | 422 |
| star button 4 | 169.2 | 752 |
| star button 5 | 470.8 | 707.2 |
| top left bumper | 331.2 | 306.4 |
| top right bumper | 424 | 293.2 |
| bottom bumper | 155.6 | 609.6 |
| sw30 | 118.4 | 155.2 |
| sw70 | 140 | 155.2 |
| sw31 | 160.4 | 155.2 |
| sw71 | 182.8 | 155.2 |
| sw60 | 203.2 | 155.2 |
| sw74 | 224.4 | 155.2 |
| sw61 | 245.2 | 155.2 |
| sw20 | 336.4 | 417.2 |
| sw21 | 358 | 417.2 |
| sw23 | 379.2 | 417.6 |
| sw24 | 398.8 | 418 |

## Playboard information (printed page 8)

Rubber rings:

| Letter | Part | Quantity |
| --- | --- | ---: |
| A | A-10217 | 21 |
| B | A-10219 | 2 |
| C | A-10220 | 6 |
| D | A-10221 | 3 |
| E | A-10222 | 3 |
| F | A-10223 | 1 |
| G | A-10226 | 1 |
| H | A-13149 | 2 |
| I | A-13151 | 3 |
| J | A-14793 | 1 |
| K | A-15705 | 12 |

Parts list:

| No. | Part |
| ---: | --- |
| 1 | A-3290 Ball Gate. |
| 2 | C-19183 Plastic Shield Set. |
| 3 | Red Pop Bumper A-13905 & (2) A-15200 Cap in Red & Yellow. |
| 4 | C-15646 Red Rollover Guide. |
| 5 | C-15647 Yellow Rollover Guide. (3) |
| 6 | Rollover Button D-11968 & D-11966 Red Insert. (5) |
| 7 | 4 Pos. Drop Target Bank A-13179 in Black. |
| 8 | 7 Pos. Drop Target Bank A-15177 in White & Blue. |
| 9 | A-17300 Rollunder Gate Shield. |
| 10 | A-17299 Rollunder Gate Wire Form. |
| 11 | A-16452 Metal Flat Rail. |
| 12 | A-5337 Metal Flat Rail. |
| 13 | A-19477 Spinning Target. |
| 14 | A-9383 Target. (Switch B-18075) |
| 15 | A-17385 Purple Target. (2) (Switch B-18075) |
| 16 | A-14787 White Target. (Switch B-18075) |
| 17 | A-19099 Hole Guard. |
| 18 | A-5775 Ball Guide Rail. |
| 19 | A-4831 Ball Guide Rail. |
| 20 | A-3722 Ball Guide Rail. |
| 21 | A-6931 Ball Guide Rail. (3) |
| 22 | A-14505 Ball Guide Rail. |
| 23 | A-14568 Ball Guide Rail. |
| 24 | A-14571 Ball Guide Rail. |
| 25 | A-17106 Ball Guide Rail. (3) |
| 26 | A-18070 Ball Guide Rail. (8) |
| 27 | A-13798 Ball Snubber. (2) |
| 28 | C-18945 Ball Return Unit. |
| 29 | C-11241 Small Flipper. (2) |
| 30 | C-13150 Jumbo Flipper. (3) |
| 31 | D-18982 Top Arch "I" |
| 32 | Yellow Pop Bumper A-13905 & A-19479 Cap in Red |

Clear Plastic Post 1" High (56). Clear Plastic Post 1-3/16" High (3). C-17492 Siamese Post (2).

The drawing marks the small flippers (29) at the two upper ones and the jumbo flippers (30) at the three lower ones, the ball gate at the right end of the top arch, and
the rollunder gate between the seven-target bank and the top lanes. Five groups of posts have a liberal ("LIB.") and a conservative ("CON.") position: the
post island right of the left lanes, the upper and the lower end of the right plastic, the posts at the two right targets, and the top of the plastic beside the right return lane.

## Electronic sound (printed pages 9 to 12)

- The board plays tunes for the tilt switch, a coin, the credit button and game over, and tones or sounds for the scoring switches and for the carry
  from 10's to 100's and from 100's to 1000's.
- "Either tones or sounds are selectable with SWITCH S1." Location drawing: S1 "OFF = SOUNDS ON = TONES".
- "An attract mode tune will play every six minutes when the game is idle, if SWITCH S2 is off." Location drawing: S2 "OFF = ATTRACT MODE TUNE PLAYS EVERY 6
  MINUTES ON = NO ATTRACT TUNE".
- TEST SWITCH S3 plays all tunes, tones and sounds in turn, sounds or tones as S1 is set.
- Schematic C-19389: S1 and S2 connect PB7 and PB4 of U2 to ground when they are on.
- The volume control is a potentiometer on the board. PROM U4 bears the letter of the game PROM plus SND.
