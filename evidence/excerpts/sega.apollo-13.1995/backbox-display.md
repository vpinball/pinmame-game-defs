# Apollo 13 — Backbox general parts and layout (dot matrix display)

Read from `Apollo_13_Manual.pdf` (IPDB 3592): PDF page 64 (printed page 54, Section 4 Chapter 1 "Parts Identification &
Location", "Backbox - General Parts") and PDF page 3 ("NEW BACKBOX LAYOUT, FUSE & RELAY LOCATIONS"). Read from 200 dpi
renders; the part-number column on PDF 64 is blurred in the scan, and readings marked `[?]` are best readings.

## Backbox - General Parts (PDF 64)

Drawing labels: "Display Power Supply Board" (item 4), "CPU / Sound Board" (5), "I / O Power Driver Board" (6),
"2-Flipper SSFB Board" (7), "128 X 32 Dot Matrix Display Bd." (18A), "Display Controller Board" (18B). Notes printed:
"Item 8 snaps into Items 18I/J located in back."; "Item 18B is located behind 18A. Item 18F is located between Items 18B
& 18A."; "Item 18C is located in back."; "Please see the inside cover for fuse descriptions and locations."

| Nº | Part Name | SPI Part Nº |
| --- | --- | --- |
| 1 | Apollo 13 Backbox Header | 515-6468-19-44 |
| 2 | Back Box Lock | 355-5008-00 |
| 3 | 7-Vent Hole Grill 2½" x 18" | 545-5072-02 |
| 4 | Display Power Supply Board (New) † | 520-5138-00 |
| 5 | CPU / Sound (2 X 4MB) Board (New) † | 520-5136-02 |
| 6 | I / O Power Driver Board (New) † | 520-5137-00 |
| 7 | 2-Flipper SSFB Board (New Location) | 520-5080-00 |
| 8 | Lock Pin / Lock Pin Bracket Assy. (New) | 500-5916-01 |
| 9 * | Apollo 13 Lights Insert Assembly * | 505-6003-44-44 |
| 10 * | Lights Insert Slide Latch Special (New) * | 535-7554-00 |
| 11 * | Lights Insert Hinge Male (Qty. 2) * | 390-5014-01 |
| 12 * | Lights Insert Hinge Female (Qty. 2) * | 390-5014-00 |
| 13 * | Backglass Clear 26½" x 19¾" * | 660-5018-00 |
| 14 * | Apollo 13 Backglass Artwork * | 830-5244-00 |
| 15 * | 26-7/16" Plastic Extrusion * | 545-5018-08 |
| 16 * | 18-3/4" Plastic Extrusion * (Qty. 2) | 545-5018-09 |
| 17 * | Glass Channel 26-7/16" * | 545-5021-02 |
| 18 | Apollo 13 Speaker Panel Assembly | 500-5995-00-44 |
| 19 * | Ribbon Cable, 14-Pin * (Display Controller Bd. to Dot Matrix Display Bd.) | 036-5260-00 |
| 20 * | Ribbon Cable, 20-Pin * (CPU/Sound Bd. to I/O Power Driver Board) | 036-5000-04 |
| 21 * | Ribbon Cable, 26-Pin * (CPU/Sound Bd. to Display Controller Board) | 036-5001-00 |
| 22 * | Fuse Description Decal | 820-6152-44 |

Item 8 assembly includes (sub-rows): Lock Pin `530-5397-00`; Lock Pin Bracket `535-7564-00`; 3/8"-24 Jam Nut (Qty. 2)
`240-5319-00`.

"ORDERING ABOVE (ITEM 18) ASSEMBLY PART Nº WILL INCLUDE" (shaded rows; part numbers `[?]` where blurred):

| Ref | Part Name | SPI Part Nº |
| --- | --- | --- |
| A | 128 X 32 Dot Matrix Display Bd. | 520-5052-00 [?] |
| B | Display Controller Board | 520-5055-01 [?] |
| C | Panel Hinge (Female) (Qty. 2) | 390-5026-00 [?] |
| D | Speaker Panel (Hinged) | 525-5365-03 [?] |
| E | Apollo 13 Speaker Plexi w/Artwork | 830-5647-01 [?] |
| F | Static Shield | 535-6437-00 [?] |
| G | Speakers 4X4 Quam 89-9572 (Qty. 2) | 031-5004-00 [?] |
| H | Apollo 13 Speaker Grill w/Artwork (Qty. 2) | 830-5648-00 [?] |
| I | Push Button Release Assembly (New) | 515-6481-00 [?] |
| J | Push Button Release Bracket (New) | 535-7582-00 [?] |
| K * | 3/16" X 1/4" Self-Adhesive Foam 2.6 Feet | 626-5026-00 [?] |
| L * | Ground Straps XXXX (replace -XX with the inches required, e.g. 4" = -04, etc.) | 600-5006-XX |
| M * | 3-Lug Stand-Up Long Socket (Qty. 8) | 077-5009-00 [?] |
| N * | #44 Bulb (Qty. 8) | 165-5000-44 |
| O * | Sq. Light Covers (See Color Chart at end of Sec. 4, Chp. 2 & replace the -XX- w/the number) | 550-5019-XX |
| P | Top Channel Glass Retainer | 545-5452-02 |

Footers: "An asterisk ( * ) indicates items are not noted in the above pictorial." "† Note 1: When ordering PC Boards with
ROMS, please specify the Game." "†† Note 2: Indicate Manufacturer."

"Removal of...:" text: Insert (Item 9) (Not Shown): undo latch (item 10) and swing completely open; disconnect wire
harness; push up insert until female hinges (item 12) are freed from male hinges (item 11); reverse to reinstall.
Speaker Panel (Item 18): on the upper left of the panel push down on the Push Button Release Assy. (Item 18I) releasing the
Lock Pin (Item 8) and swing back; disconnect wire harness; lift out right side of panel/hinges (18C) from the backbox;
reverse to reinstall.

## NEW BACKBOX LAYOUT, FUSE & RELAY LOCATIONS (PDF 3)

Layout labels: "Display Power Supply Bd." with `F1`; "CPU / Sound Board" with `SW300`, "U7 SOUND/OPSYS EPROM", "No Fuses
on this board", "U210 CPU/ OPSYS EPROM", "U212 CMOS RAM", "3x AA", "VOICE ROMS U36 U21 U17", "U37* * Not used this game."; "I
/ O Power Driver Board" with fuses `F24 F25 F26 F27 F9 F22 F23 F8 F7`, `F6 F28 F21 F20`, bridges `B1 B2 B3 B20 B21`, and
"G.I. Relay"; "2-Flipper SSFB Board" with `F2 F1 F4 F3`. Text near the cabinet drawing: "Display Controller Bd. (holds
Display ROM LOC: ROM 0) is positioned behind the 128 X 32 Dot Matrix Display Board. (Both boards have no fuses.)".

Bridge table ("All Bridges rated 35A @ 100v"): B1 Bridge +50v DC High Current Coils; B2 Bridge +20v DC Low Current
Coils; B3 Bridge +12v/-12v DC Snd/Disp./Logic; B20 Bridge +18v DC Illumination; B21 Bridge +5v DC Logic Voltage.

Quick Reference Fuse Chart (Backbox): Display Power Supply Board `F1` 3/4A 250v Slo-Blo 90v DC High Voltage Display;
2-Flipper SSFB Board `F1` 3A 250v Slo-Blo 50v DC Output (all fuses) Lower Right Flipper, `F2` 3A 9v AC Holding, `F3` 3A
50v DC Output Lower Left Flipper, `F4` 3A 9v AC Holding; I/O Power Driver Board `F6` 7A 50v DC Primary High Power
Coils & Flippers, `F7` 5A 20v DC Low Power Coils, `F8` 5A 12v DC Logic Power, `F9` 5A 12v DC Logic Power, `F20` Not Used
(shaded), `F21` 5A 50v DC Coils, `F22` 8A 18v DC Controlled Lamps, `F23` 4A 5v DC Logic, `F24` 5A 6.3v AC G.I. Lamp Insert
Left, `F25` 5A 6.3v AC G.I. Lamp Lower Half Playfield, `F26` 5A 6.3v AC G.I. Lamp Insert Right & Coin Door, `F27` 5A 6.3v
AC G.I. Lamp Upper Half Playfield, `F28` 3A 24v AC Special Relay/Motors (24v Motor). Cabinet fuses: service outlet box
main fuse line 1X 8A (Int'l) 2X 5A; Shaker Motor Bd. `F2` and `F3` 2-1/2A 250v Slo-Blo 9v DC; other (under playfield
near back) 4A 250v Slo-Blo 50v DC Moon Magnet. Cabinet notes: "Fuses in the Cabinet: 1 under the playfield for the magnet
in the moon. 2 on the left side of the cabinet (near front) for the Shaker Motor."; "Memory Protect & Coil Power Interlock
Switches."; "Volume Control & Service Switches are located on the Coin Door (Red, Green & Black Buttons)."; "Shaker Motor
located in cabinet (near front left)"; "8" speaker & transformer in cabinet bottom."

## Notes

- The dot matrix display is the "128 X 32 Dot Matrix Display Bd." (ref 18A, `520-5052-00` [?]) mounted on the speaker
  panel below the playfield-facing backbox, with its Display Controller Board (18B) behind it, joined by the 14-pin
  ribbon cable `036-5260-00`; the CPU/Sound board feeds the Display Controller Board by the 26-pin ribbon `036-5001-00`.
- The fuse chart reads "Lower Right Flipper" for SSFB F1 and "Lower Left Flipper" for F3, agreeing with the SSFB
  layout's "RIGHT OUTPUT" over F1/F2 and "LEFT OUTPUT" over F3/F4.
