# Bone Busters Inc. in two videos

Frames of two machines, kept as contact sheets under review-artifacts/bone-busters-inc-1989/video. Each cell prints its time in the video. sources.json gives title, channel and address.

| sheet | SHA-256 |
| --- | --- |
| `73ynY1Y40OE-0138-topper-and-sweep.jpg` | 36b353cfbacedcbdeeddb892826a312254ae0408cc98990abeda2559fe01a1b2 |
| `73ynY1Y40OE-0302-skull-speaks.jpg` | 0bd958311186d4ebb2dbbce1af06bb134ce1bc59c79c22902c8ccf02751a2b34 |
| `73ynY1Y40OE-0655-backglass-sweep.jpg` | 2bd27272453922d53b0dbeeea4b8d95ccd24ade3c7ba345c5935932b8f57f808 |
| `SGEzPctUEGY-3012-ramp-light-show.jpg` | e786853b4b7078082b5a2406314c664839e40b3d8b323268edc13107161079a0 |
| `SGEzPctUEGY-3607-multiball-release.jpg` | 462d013276e55d40f94f6eefbbfaf0feea464bae5efdd5fcaed4885718555fac |
| `SGEzPctUEGY-3655-game.jpg` | e48b7b1cfb2f498dd1d42415a514212ce1844277b393a2fc4c36ccc16b6bd438 |
| `SGEzPctUEGY-0548-0897-0904-jackpot-lane.jpg` | 2c0b58f38b57e1c0b276eb1bafacec582d3824c1cd262391fdc8c146515f0128 |
| `SGEzPctUEGY-0860-1600-jackpot-lane.jpg` | dca1a49461f2b0233c6e37464568cca6c71ad03dd5a863f4365a4a8c8cb7ca74 |

## Relay B, lamp output 15: the sweep in the backglass

In the attract mode of the ROM the outputs 1 and 15 go on together for 4.9 s. In `73ynY1Y40OE-0138-topper-and-sweep.jpg` and `73ynY1Y40OE-0655-backglass-sweep.jpg` the playfield lighting, the title in the backglass and the topper go dark for as long, and red lights run across the backglass.

## Relay C, lamp output 18, and the jaw relay, 19: the skull speaks

The ROM holds 18 for two to three seconds during each sentence, switches 19 on and off in time with the words, and pulses solenoid 3 once. In `73ynY1Y40OE-0302-skull-speaks.jpg` the skull on top of the machine shows a steady red light in its eyes for 2.0 s, while the jaw moves. One flash of solenoid 3 is too short for that light.

## Relay A, lamp output 14: the lane of the Opera Jackpot

The ROM holds 14 exactly while lamp 29, the skull's eye on the playfield, is on. In `SGEzPctUEGY-0860-1600-jackpot-lane.jpg` the upper row shows the eye lit: after the four arrows of the centre lane, the arrows of the left lane light one after the other, at 860.09 s and 860.18 s the first two. In the lower row the eye is dark; the centre lane runs in the same way, and the left lane stays dark during its four steps. The middle row of `SGEzPctUEGY-0548-0897-0904-jackpot-lane.jpg` shows the left lane again, with the eye lit.

## The chaser

It runs all the time, in the same order: first bus, second bus, four centre arrows from the front to the rear, four left arrows from the front to the rear. A step takes about 0.089 s, a round about 0.885 s. The outputs of the ROM do not change with it.

## Relay S, lamp output 13: flash lamps

In `SGEzPctUEGY-3012-ramp-light-show.jpg` and `SGEzPctUEGY-3607-multiball-release.jpg` the flashes come in the order of the ROM's pulses, S6, S5, S1 after a ramp and S1, S3, S2, three or four times each, before the balls of the multiball are released. S6 lights the blue dome in the rear left corner and a lamp at the centre ramp, S5 white lamps at both sides of the top centre rollover, S1 the domes in the rear right corner, S2 the right edge and the area of the upper right flipper.

## Relay T, lamp output 1

While it is on, the lighting of the playfield and the topper are dark, and so is the insert with the taxi and HO! HO! HO!. The inserts WATER TOWER BONUS and LIGHTS RANDOM LOCK and the star rollovers 2 and 3 stay lit.
