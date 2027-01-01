# Hook (Data East 1992): the chase lights on the ramp

Source: `Data_East_1992_Hook_English_Manual_1992_OCR_searchable_schematic_pages_45_to_67_are_cut_in_half.pdf`, PDF pages 37 (printed 33), 49 (printed 45), 50 and 93. Read from renders at 200 and 300 dpi.

## The CPU board's connector CN3

`Backbox Wiring Diagram`, PDF page 49. `N.U. CN1` stands over pins 1 to 5: these went to the display board of older games.

| Pin | Printed signal | Wire | Goes to |
| --- | --- | --- | --- |
| 1 | COMMA |  | N.U. |
| 2 | G |  | N.U. |
| 3 | F |  | N.U. |
| 4 | E |  | N.U. |
| 5 | D |  | N.U. |
| 6 | KEY |  |  |
| 7 | C | BLU-ORN | CHASE LIGHTS |
| 8 | B | BLU-RED | CHASE LIGHTS |
| 9 | A | BLU-BRN | CHASE LIGHTS |
| 10 | CA2 |  |  |
| 11 | CB2 |  |  |
| 12 | BLANKING |  |  |

CPU sheet 2, PDF page 63, brings port B of the 6821 at 11B to this connector: PB0 `SEG.A` to pin 9, PB1 to pin 8, PB2 to pin 7, PB3 to pin 5, PB4 to pin 4, PB5 to pin 3, PB6 to pin 2 and PB7 to pin 1.

## LIGHT CHASER BOARD 520-5054-01

PDF page 93.

| CN1 pin | Signal | Wire | From |
| --- | --- | --- | --- |
| 7 | IN 3 | BLU-ORG | CPU CN3-7 |
| 6 | IN 2 | BLU-RED | CPU CN3-8 |
| 5 | IN 1 | BLU-BRN | CPU CN3-9 |
| 4 | +5VDC | GRY | P.S. CN6-10 |
| 3 | GND | BLK | P.S. CN4-3 |
| 2 | KEY |  |  |
| 1 | GND | BLK | P.S. CN4-3 |

| CN2 pin | Signal | Wire |
| --- | --- | --- |
| 1 | OUT 1A | ORG-BRN |
| 2 | OUT 1B | ORG-BRN |
| 3 | OUT 2A | ORG-RED |
| 4 | OUT 2B | ORG-RED |
| 5 | KEY |  |
| 6 | OUT 3A | ORG-BLK |
| 7 | OUT 3B | ORG-BLK |

`TO CHASER LITES ON RAMP`. `NOTE THE GRY-WHT WIRE FROM P.S. CN6-3 PROVIDES +12VDC TO THE OTHER SIDE OF THE LAMPS`.

`Playfield Parts` on PDF page 37 lists `1. Chase Lights 500-5434-02`. No page prints how many bulbs the tube holds.

## What an owner who repaired them reports

Quoted from a Pinside topic that was read on 2026-12-25 and is retained in `external:pinmame-manuals/by-machine/data-east.star-trek.1991/photos/chase-posts/posts.txt`.

- Patofnaud, https://pinside.com/pinball/forum/topic/chase-rope-repair-in-data-east-st-and-hook, post 1: "DE uses 12VDC incandescent rope light containing 3 strands of lights and 1 common 12VDC power in both games." The two games are Star Trek and Hook.
