# Photographs and videos

All files are in `manuals/by-machine/capcom.pinball-magic.1995`; a `sources.json` in each folder gives the addresses and a manifest pins the files. The pixel reads are in the seeds
`pinball-magic-1995-photo-register.json`, `-cameras.json` and `-undersides.json` in `tools/seeds/capcom`. They were made by independent readers on gridded crops, without table data.

## Pictures with reads (`pinside/`)

| Picture | Source | Shows | Read |
| --- | --- | --- | --- |
| `8273030_pinside_forum_8273030_8_b102ae23af17.jpg` | post 8273030 | a bare board from above | every window and hole |
| `6291705_3b3de8808a7f.jpg` | post 6291705 | another owner's bare board from above | every window and hole |
| `8301564_pinside_forum_8301564_1_227f9a66b7bb.jpg` | post 8301564 | a wired underside | the two sockets behind Matra Magna's window, the opto pairs under the bottle |
| `8466096_pinside_forum_8466096_01554402102d.jpg` | post 8466096 | the underside of a second machine | the same |
| `8308111_pinside_forum_8308111_1_5680ac93212a.jpg` | post 8308111 | the first underside, left side | the opto pairs |
| `8468749_pinside_forum_8468749_3_78eca832294e.jpg` | post 8468749 | the second underside, left side | the opto pairs |
| `8305720_pinside_forum_8305720_1_7daac54c10c2.jpg` | post 8305720 | the first underside, rear | the captive ball's six sockets |
| `8308111_pinside_forum_8308111_2_3ee59eaf368b.jpg` | post 8308111 | the same, from elsewhere | the same six |
| `9225372_pinside_market_216713_3_db8d742e0218.jpg` | post 9225372 | an assembled playfield | domes, signs and the stage's five lamps |
| `8595117_pinside_forum_8595117_2_58230a29dbd6.jpg`, `8595117_pinside_forum_8595117_bbfce8f11a9b.jpg` | post 8595117 | a second assembled playfield, twice | the same |
| `2386808_pinside_forum_2386808_afd24b0527fc.jpg`, `2386808_pinside_forum_2386808_de864ff5af92.jpg` | post 2386808 | a third one, twice | domes and signs; the lamps of the critic's triangle |
| `2386110_pinside_forum_2386110_37cfec41bdea.jpg` | post 2386110 | a fourth one | the lamps of the critic's triangle |
| `8642606_35ad4ffe9ba0.jpg` | post 8642606 | the stage's sign | its words only: 1, 3, 10, 4 and 2 MILLION from left to right, the 10 under the large white dome |

## Lamp test video (`video-lamp-test/`)

An owner runs the ROM's Single Lamp Test through all 128 positions, with the display and the playfield in view. Frames every half second, and every tenth where a lamp was in doubt. Each step shows the position's label and the lamps that light. What it settled:

- which hole belongs to each general illumination address, one or two lamps each: GI 5 (public 28) and GI 6 (29) light one lamp, GI 1 to 4 and 7 to 12 light two, GI 13 to 15 (105-107) one;
- the order of the captive ball's row, of the colour ball and of the magicians' tricks, which is the ROM's and the wiring sheets', not the printed matrix tables';
- the signs over the left ramp: 99 (RAMP LOCK 1) is the left one, 98 the middle one, 97 (RAMP LOCK 2) the right one;
- the stage sign, from left to right 1, 3, 10, 4 and 2 million (113 to 117 in order).

## Solenoid test video (`video-solenoid-test/`)

The same owner runs the Solenoid Test. Frames every half second, and every tenth in the folder `fine/`, which catch the flashes:

| Step | Seconds into the video | What lights on the playfield |
| --- | --- | --- |
| S24 | 69.7, 72.7 | the red dome at the left rear |
| S26 | 60.4, 63.4, 172.5 | the left wall beside the bottle |
| S27 | 58.0, 171.5 | Matra Magna's window |
| S28 | 43.8, 49.8, 169.9 | the green dome beside the trunk; the red dome stays dark |
| S29 | 38.3, 168.0 | two places at the rear, behind the spinner |
| S30 | 32.8, 35.8, 165.6 | the stage sign's middle dome, the same as lamp 115 |
| S31 | 161.9 | the star bumper's dome |
| S32 | 154.7 | the right edge below the hat |

## Restoration video (`video-restoration-1/`)

A playfield stripped down to the board with its lamps still fitted, one frame a second. At 247-250 and 257-259 seconds a bulb stands in the small hole in the rear lane, which is the socket of GI 6 (public 29).

## Underside repair pages (`aaarpinball/`)

Pictures of a repaired machine. They show two leaf switches at each lower slingshot, one behind each end of the rubber, and the stage assembly taken apart: two doors, one opener for both, and the kicker that throws the ball out through them.
The pictures of post 4328581 in `pinside/` show the same two switches.

## Where the pictures disagree

One restored machine (the first bare board) had two general illumination sockets wired in other colours than sheet 9: one with the yellow and green wire, two with blue and orange ones. The machine in the video and a second restored machine agree with the sheet, which this record follows.
