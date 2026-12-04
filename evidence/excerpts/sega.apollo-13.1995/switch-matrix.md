# Apollo 13 — Switch Matrix Grid, dedicated switches and switch descriptions

Read from `Apollo_13_Manual.pdf` (IPDB 3592, 152 scanned pages, no text layer). The Switch Matrix Grid and the
Dedicated Switches table are on PDF page 30 (printed page 20, Section 3 Chapter 2, "Portals Service Menu
Diagnostics"); the "Switch Matrix Descriptions with Part Numbers and Locations" table and location drawing are on PDF
page 31 (printed page 21). Both pages were read from 200 dpi renders and checked against 400 dpi crops; the scan is
itself low resolution, so a 400 dpi render adds no detail. The Windows OCR pass was used only to find the pages.

## Matrix drives and returns (PDF 30)

| Column | Drive transistor | Drive wire | Connector |
| --- | --- | --- | --- |
| 1 | Q1 | GRN-BRN | CN5-1 |
| 2 | Q2 | GRN-RED | CN5-3 |
| 3 | Q3 | GRN-ORG | CN5-4 |
| 4 | Q4 | GRN-YEL | CN5-5 |
| 5 | Q5 | GRN-BLK | CN5-6 |
| 6 | Q6 | GRN-BLU | CN5-7 |
| 7 | Q7 | GRN-VIO | CN5-8 |
| 8 | Q8 | GRN-GRY | CN5-9 |

| Row | Return wire | Connector |
| --- | --- | --- |
| 1 | WHT-GRY | CN7-1 |
| 2 | WHT-VIO | CN7-2 |
| 3 | WHT-BLU | CN7-3 |
| 4 | WHT-GRN | CN7-5 |
| 5 | WHT-YEL | CN7-6 |
| 6 | WHT-ORG | CN7-7 |
| 7 | WHT-RED | CN7-8 |
| 8 | WHT-BRN | CN7-9 |

The grid header cell prints "Column (Drive)" and "Row (Return)". The row 5 connector reads `CN7-6` on the row 5 header
and the row 4 header reads `CN7-5`; no row prints `CN7-4`. The row 1 header wire is printed `WHT-GRY`.

## Typical switch schematic text (PDF 30)

"Typical Switch Schematic & Side View": `[Column: Switch Drive Wire]` `GRN-XXX`, `[Row: Switch Return Wire]`
`WHT-XXX`, "Blocking Diode" between the common terminal and the row wire; terminals labelled `N.O.` "Normally Open
Switch Terminal", `COM.` "Common Switch Terminal", `N.C.` "Normally Closed Switch Terminal". The side-view drawing shows
a leaf switch with `N.C.` `N.O.` `COM` terminals, wires `WHT` and `GRN`, and a diode marked `1N4001`.

"Dedicated Switch Schematic": "Dedicated Sw. Inputs" `GRY-XXX`, "Ground" `BLK`, with `N.O.` "Normally Open Switch
Terminal" and `COM.` "Common Switch Terminal" (common to ground).

## Menu text on the same page (PDF 30)

- "Switches are configured in an 8 x 8 Matrix of Columns (Switch Drives) and Rows (Switch Returns) with up to 64
  switches possible. The Switch Test Menu consists of two parts: Switch Test & Active Switches. (Flipper & Start Buttons
  are deactivated during Sw. Tests.)"
- Dedicated Switch Test: "select the "DED" Icon with either Flipper Button & press the Start Button (The service
  switches are deactivated during this test.). The display will describe the switch which includes the switch name,
  Return (Row) Wire, Column Wire, Part Nº, and the "Pin-Outs" from the CPU/SOUND Board."

## Switch Matrix Grid cells (PDF 30)

Switch number = (column − 1) × 8 + row. Each cell prints its name and, in a black box at the lower right, its number.
Names are as printed; line breaks are joined with a space. `NOT USED` cells are shaded.

| # | Col | Row | Grid text |
| --- | --- | --- | --- |
| 1 | 1 | 1 | PLUMB BOB TILT |
| 2 | 1 | 2 | 4TH COIN SLOT |
| 3 | 1 | 3 | START BUTTON |
| 4 | 1 | 4 | RIGHT COIN SLOT |
| 5 | 1 | 5 | CENTER COIN SLOT / DBA |
| 6 | 1 | 6 | LEFT COIN SLOT |
| 7 | 1 | 7 | SLAM TILT |
| 8 | 1 | 8 | NOT USED |
| 9 | 2 | 1 | ABORT HAN-DLE BALL LAUNCH (hyphenated across lines: "ABORT HAN- / DLE BALL / LAUNCH") |
| 10 | 2 | 2 | 5-BALL TROUGH #1 (LEFT) |
| 11 | 2 | 3 | 5-BALL TROUGH #2 |
| 12 | 2 | 4 | 5-BALL TROUGH #3 |
| 13 | 2 | 5 | 5-BALL TROUGH #4 |
| 14 | 2 | 6 | 5-BALL TROUGH #5 (RIGHT) |
| 15 | 2 | 7 | 5-BALL TROUGH VUK OPTO |
| 16 | 2 | 8 | SHOOTER LANE |
| 17 | 3 | 1 | 8-BALL LOCK #1 (TOP) |
| 18 | 3 | 2 | 8-BALL LOCK #2 |
| 19 | 3 | 3 | 8-BALL LOCK #3 |
| 20 | 3 | 4 | 8-BALL LOCK #4 |
| 21 | 3 | 5 | 8-BALL LOCK #5 |
| 22 | 3 | 6 | 8-BALL LOCK #6 |
| 23 | 3 | 7 | 8-BALL LOCK #7 |
| 24 | 3 | 8 | 8-BALL LOCK #8 (BOT-TOM) |
| 25 | 4 | 1 | D-O-C-( K ) 4-BANK S-U |
| 26 | 4 | 2 | D-O-( C )-K 4-BANK S-U |
| 27 | 4 | 3 | D-( O )-C-K 4-BANK S-U |
| 28 | 4 | 4 | ( D )-O-C-K 4-BANK S-U |
| 29 | 4 | 5 | MOON 4-BANK S-U (LEFT) |
| 30 | 4 | 6 | MOON 4-BANK S-U (MID-LT) |
| 31 | 4 | 7 | MOON 4-BANK S-U (MID-RT) |
| 32 | 4 | 8 | MOON 4-BANK S-U (RIGHT) |
| 33 | 5 | 1 | LEFT TURBO BUMPER |
| 34 | 5 | 2 | BOTTOM TURBO BUMPER |
| 35 | 5 | 3 | RIGHT TURBO BUMPER |
| 36 | 5 | 4 | MOON HOME POSITION |
| 37 | 5 | 5 | MOON FORWARD POSITION |
| 38 | 5 | 6 | FOOD SINGLE STAND-UP |
| 39 | 5 | 7 | NOT USED |
| 40 | 5 | 8 | WATER SINGLE STAND-UP |
| 41 | 6 | 1 | SPINNER |
| 42 | 6 | 2 | NOT USED |
| 43 | 6 | 3 | ROCKET BALL EJECT |
| 44 | 6 | 4 | RIGHT RAMP EXIT LEFT |
| 45 | 6 | 5 | LEFT ORBIT |
| 46 | 6 | 6 | RIGHT ORBIT |
| 47 | 6 | 7 | RIGHT BALL EJECT |
| 48 | 6 | 8 | SUPER VUK (UNDER ARCH) |
| 49 | 7 | 1 | BATTERY 3-BANK S-U (ALL 3) |
| 50 | 7 | 2 | ROCKET HOME POSITION |
| 51 | 7 | 3 | ROCKET UP POSITION |
| 52 | 7 | 4 | LEFT TOP LANE |
| 53 | 7 | 5 | RIGHT TOP LANE |
| 54 | 7 | 6 | CENTER BALL EJECT |
| 55 | 7 | 7 | RIGHT RAMP ENTER |
| 56 | 7 | 8 | RIGHT RAMP EXIT RIGHT |
| 57 | 8 | 1 | LEFT OUTLANE |
| 58 | 8 | 2 | RIGHT OUTLANE |
| 59 | 8 | 3 | LEFT RETURN LANE |
| 60 | 8 | 4 | RIGHT RETURN LANE |
| 61 | 8 | 5 | LEFT SLINGSHOT |
| 62 | 8 | 6 | RIGHT SLINGSHOT |
| 63 | 8 | 7 | LT FLIPPER BUTTON VIA Q7 (ON SSFB) |
| 64 | 8 | 8 | RT FLIPPER BUTTON VIA Q5 (ON SSFB) |

## Dedicated Switches table (PDF 30)

Header: `GND` / `IC U206 INPUTS`; the ground column is headed "Ground" `BLK` `CN6-1`. The input labels are printed on
shaded cells.

| Input | Wire | Connector | Cell | Tag |
| --- | --- | --- | --- | --- |
| 1 | GRY-BRN | CN6-2 | NOT USED (shaded) | DS-1 |
| 2 | GRY-RED | CN6-3 | NOT USED (shaded) | DS-2 |
| 3 | GRY-ORG | CN6-4 | NOT USED (shaded) | DS-3 |
| 4 | GRY-YEL | CN6-6 | NOT USED (shaded) | DS-4 |
| 5 | GRY-GRN | CN6-7 | NOT USED (shaded) | DS-5 |
| 6 | GRY-BLU | CN6-8 | Normal: Volume / In Test: Left RED BUTTON | DS-6 |
| 7 | GRY-VIO | CN6-9 | Normal: Service Credits / In Test: Right GRN BUTTON | DS-7 |
| 8 | GRY-BLK | CN6-10 | Normal: Begin Test / In Test: Enter BLK BUTTON | DS-8 |

No input prints `CN6-5`.

## Switch Matrix Descriptions with Part Numbers and Locations (PDF 31, printed page 21)

Title as printed: "Switch Matrix Descriptions with Part Numbers and Locations" followed by a dagger mark. Subtitle:
"The switch locations correspond with the Switch Nº in the table below and the Switch Maxtrix Grid." (spelling
"Maxtrix" as printed). Columns: Sw Nº, Col Nº, Row Nº, Switch Matrix Description, Part Nº. An asterisk `*` is printed
in front of the description on the rows marked below. "(shaded)" is a shaded cell.

| Sw | Col | Row | Description as printed | Part Nº |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | * PLUMB BOB TILT (See Section 4, Chapter 1) | (blank; the description text runs across the part cell) |
| 2 | 1 | 2 | * 4TH COIN SLOT (On Coin Door) | (shaded) |
| 3 | 1 | 3 | START BUTTON (Left of Coin Door) RED | 500-5026-07 |
| 4 | 1 | 4 | * RIGHT COIN SLOT (On Coin Door) | 180-5024-00 |
| 5 | 1 | 5 | * CENTER COIN SLOT / DBA | 180-5024-00 |
| 6 | 1 | 6 | * LEFT COIN SLOT (On Coin Door) | 180-5024-00 |
| 7 | 1 | 7 | * SLAM TILT | 180-5022-00 |
| 8 | 1 | 8 | Not Used (shaded) | (shaded) |
| 9 | 2 | 1 | ABORT HANDLE BALL LAUNCH | 180-5061-00 |
| 10 | 2 | 2 | 5-BALL TROUGH #1 (LEFT) | 180-5119-00 |
| 11 | 2 | 3 | 5-BALL TROUGH #2 | 180-5119-00 |
| 12 | 2 | 4 | 5-BALL TROUGH #3 | 180-5119-00 |
| 13 | 2 | 5 | 5-BALL TROUGH #4 | 180-5119-00 |
| 14 | 2 | 6 | 5-BALL TROUGH #5 (RIGHT) | 180-5119-00 |
| 15 | 2 | 7 | #5-BALL TROUGH VUK OPTO | (TRANS) 520-5124-00; (REC) 520-5125-00 |
| 16 | 2 | 8 | SHOOTER LANE (AUTO BALL LAUNCH) | 515-6514-00 |
| 17 | 3 | 1 | 8-BALL LOCK TROUGH #1 (TOP) | 181-5000-00 (one cell spanning 17-24) |
| 18 | 3 | 2 | 8-BALL LOCK TROUGH #2 | (merged with 17) |
| 19 | 3 | 3 | 8-BALL LOCK TROUGH #3 | (merged with 17) |
| 20 | 3 | 4 | 8-BALL LOCK TROUGH #4 | (merged with 17) |
| 21 | 3 | 5 | 8-BALL LOCK TROUGH #5 | (merged with 17) |
| 22 | 3 | 6 | 8-BALL LOCK TROUGH #6 | (merged with 17) |
| 23 | 3 | 7 | 8-BALL LOCK TROUGH #7 | (merged with 17) |
| 24 | 3 | 8 | 8-BALL TROUGH #8 (BOTTOM) | (merged with 17) |
| 25 | 4 | 1 | D-O-C-( K ) 4-BANK STAND-UP (TOP) | 515-5966-02 |
| 26 | 4 | 2 | D-O-( C )-K 4-BANK STAND-UP (MID-TOP) | 515-5966-02 |
| 27 | 4 | 3 | D-( O )-C-K 4-BANK STAND-UP (MID-BOT) | 515-5966-02 |
| 28 | 4 | 4 | ( D )-O-C-K 4-BANK STAND-UP (BOTTOM) | 515-5966-02 |
| 29 | 4 | 5 | MOON 4-BANK STAND-UP (LEFT) | 515-5967-08 |
| 30 | 4 | 6 | MOON 4-BANK STAND-UP (MIDDLE-LEFT) | 515-5967-08 |
| 31 | 4 | 7 | MOON 4-BANK STAND-UP (MIDDLE-RIGHT) | 515-5967-08 |
| 32 | 4 | 8 | MOON 4-BANK STAND-UP (RIGHT) | 515-5967-08 |
| 33 | 5 | 1 | LEFT TURBO BUMPER | 180-5015-03 |
| 34 | 5 | 2 | BOTTOM TURBO BUMPER | 180-5015-03 |
| 35 | 5 | 3 | RIGHT TURBO BUMPER | 180-5015-03 |
| 36 | 5 | 4 | MOON HOME POSITION | 180-5019-00 |
| 37 | 5 | 5 | MOON FORWARD POSITION | 180-5019-00 |
| 38 | 5 | 6 | FOOD SINGLE STAND-UP (LEFT) | 515-5967-04 |
| 39 | 5 | 7 | Not Used (shaded) | (shaded) |
| 40 | 5 | 8 | WATER SINGLE STAND-UP (RIGHT) | 515-5967-05 |
| 41 | 6 | 1 | SPINNER | 180-5010-04 |
| 42 | 6 | 2 | Not Used (shaded) | (shaded) |
| 43 | 6 | 3 | ROCKET BALL EJECT | 180-5116-00 |
| 44 | 6 | 4 | RIGHT RAMP EXIT LEFT | 515-6469-00 |
| 45 | 6 | 5 | LEFT ORBIT | 500-5707-00 |
| 46 | 6 | 6 | RIGHT ORBIT | 500-5707-00 |
| 47 | 6 | 7 | RIGHT BALL EJECT | 180-5116-00 |
| 48 | 6 | 8 | SUPER VUK (UNDER ARCH) | 180-5116-00 |
| 49 | 7 | 1 | BATTERY 3-BANK STAND-UP (ALL 3) | 515-5967-06 |
| 50 | 7 | 2 | ROCKET HOME POSITION | 180-5052-00 |
| 51 | 7 | 3 | ROCKET UP POSITION | 180-5052-00 |
| 52 | 7 | 4 | LEFT TOP LANE | 500-5707-00 |
| 53 | 7 | 5 | RIGHT TOP LANE | 500-5707-00 |
| 54 | 7 | 6 | CENTER BALL EJECT | 180-5116-00 |
| 55 | 7 | 7 | RIGHT RAMP ENTER | 180-5090-00 |
| 56 | 7 | 8 | RIGHT RAMP EXIT RIGHT | 515-6469-00 |
| 57 | 8 | 1 | LEFT OUTLANE | 500-5707-00 |
| 58 | 8 | 2 | RIGHT OUTLANE | 500-5707-00 |
| 59 | 8 | 3 | LEFT RETURN LANE | 500-5707-00 |
| 60 | 8 | 4 | RIGHT RETURN LANE | 500-5707-00 |
| 61 | 8 | 5 | LEFT SLINGSHOT | 180-5054-00 |
| 62 | 8 | 6 | RIGHT SLINGSHOT | 180-5054-00 |
| 63 | 8 | 7 | * LT FLIPPER PWR SW (BUTTON VIA Q7) | 180-5122-00 |
| 64 | 8 | 8 | * RT FLIPPER PWR SW (BUTTON VIA Q5) | 180-5122-00 |

Asterisks are printed on rows 1, 2, 4, 5, 6, 7, 63 and 64.

Printed note beside the 17-24 part cell: "Note: All 8 positions are included in this special membrane switch." (printed
in italics as "Note: All 8 positions are included in this spe-cial mem-brane switch."), part `181-5000-00`.

Legend Note: a white box = "Switches located above playfield."; a black box = "Switches located below playfield."

"The following switches are located in the cabinet and are not noted in the diagram above:" 1, 2, 4, 5, 6, 7, 63, 64
(printed as black boxes).

"The following switches are not used:" 8, 39, 42.

## Location drawing box colours (PDF 31)

White box (above playfield): 17, 18, 19, 20, 21, 22, 23, 24, 41, 44, 55, 56.

Black box (below playfield): 3, 9, 10, 11, 12, 13, 14, 15, 16, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38,
40, 43, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 57, 58, 59, 60, 61, 62; and 1, 2, 4, 5, 6, 7, 63, 64 in the cabinet
list.

Drawing positions (words): 17-20 are along the top left edge over the round bulb-like lock positions with 21-24 down
the left edge beneath; 36 and 37 are at the upper right on the big moon ring assembly; 46 is on the right edge near
37; 47 is at the right edge about two thirds down; 45 is on the left edge; 41 is on the left a little below 45; 57-62
are the outlane, return lane and slingshot positions at the bottom; 10-16 run in a diagonal line along the five-ball
trough at lower right (16 at the shooter lane); 48 is at the lower left; 3 and 9 sit outside the playfield below its
bottom edge (left and right).

## Notes

- Names differ slightly between the grid and the table: 9 "ABORT HANDLE BALL LAUNCH" (both); 16 grid "SHOOTER LANE",
  table "SHOOTER LANE (AUTO BALL LAUNCH)"; 24 grid "8-BALL LOCK #8 (BOTTOM)", table "8-BALL TROUGH #8 (BOTTOM)"; 17-23
  grid "8-BALL LOCK #n", table "8-BALL LOCK TROUGH #n"; 38 grid "FOOD SINGLE STAND-UP", table adds "(LEFT)"; 40 grid
  "WATER SINGLE STAND-UP", table adds "(RIGHT)"; 63 and 64 grid "LT/RT FLIPPER BUTTON VIA Q7/Q5 (ON SSFB)", table
  "LT/RT FLIPPER PWR SW (BUTTON VIA Q7/Q5)"; 3 grid "START BUTTON", table adds "(Left of Coin Door) RED"; 30/31 grid
  "(MID-LT)"/"(MID-RT)", table "(MIDDLE-LEFT)"/"(MIDDLE-RIGHT)"; 15 table "#5-BALL TROUGH VUK OPTO".
- Switch 1 prints a part cell that is blank; its description text overflows into it.
