# Quicksilver factory lamp plug A5J1 and public lamp 6

`4110759_ce2073dc957f` shows a red 28-position plug that the poster took from the wire bundle of their Quicksilver playfield. Position 1 is at the left. An empty position shows a dark slot and has no wire.

| Position | In the plug | Printed load of J1 |
| ---: | --- | --- |
| 1 | contact and wire | BLU-R, bonus 2,000 |
| 2 | contact and wire | PUR-W, bonus 3X |
| 3 | contact and wire | R-G, center bank 10,000 |
| 4 | empty | none |
| 5 | empty | none |
| 6 | contact and wire | BRN-R, stand-up V |
| 7 | contact and wire | Y-G, right bank 3X |
| 8 | contact and wire | G-B, bonus 10,000 |
| 9 | contact and wire | GREY, bonus 6,000 |
| 10 | contact and wire | GREY-Y, stand-up L |
| 11 | contact and wire | B-O, divider 3 |
| 12 | empty | none |
| 13 | contact and wire | W-BLU, stand-up E |
| 14 | contact and wire | GREY-O, bonus 2X |
| 15 | empty | none (SCR Q10, public 6) |
| 16 | contact and wire | BLACK, right bank 2X |
| 17 | contact and wire | PURPLE, bonus 9,000 |
| 18 | contact and wire | BRN-B, bonus 1,000 |
| 19 | contact and wire | GREY-G, bonus 5,000 |
| 20 | empty | none |
| 21 | empty | none |
| 22 | empty | none |
| 23 | contact and wire | BLU-W, center bank 5,000 |
| 24 | contact and wire | BRN-BLU, flashing extra ball |
| 25 | contact and wire | PUR-B, divider 4 |
| 26 | contact and wire | GREY-R, shoot again |
| 27 | empty | none |
| 28 | contact and wire | B-W, right bank 25,000 |

The eight empty positions are exactly the ones for which the [playfield lamp list](playfield-lamp-wiring-list-a.md) prints no load. The wire colours agree with the printed ones. One differs in shade: the wire at 16 looks blue-grey where the list prints BLACK.

The picture shows one machine. The wiring-kit maker's [connector lists](kit-connector-lists.md) have no J1-15 either, and every lamp socket seen on the undersides belongs to a listed lamp or to the general illumination.

## What the ROM does with public 6

In the retained gameplay run, attract mode begins after the power-up flash, 13 s into the run. From there on every one of the 25 times public 6 turns on, public 8 and 60 turn on with it, and all three turn off together 25 times. The groups below light in this order, and all 125 steps of the run follow it:

| Step | Top lanes and K | Bonus multiplier | Right bank |
| ---: | --- | --- | --- |
| 1 | 28 (I) | 37 (4X) | 39 (4X) |
| 2 | 12 (C) | 21 (3X) | 23 (3X) |
| 3 | 59 (K) | 5 (2X) | 7 (2X) |
| 4 | 60 (Q) | **6** | 8 (25,000) |
| 5 | 44 (U) | 53 (5X) | 55 (5X) |

The first and last ladders have five lamps. The bonus multiplier has four, 2X to 5X, and public 6 fills the fifth place. The ROM drives it in a lamp show that is laid out for ladders of five; no lamp is fitted there.
