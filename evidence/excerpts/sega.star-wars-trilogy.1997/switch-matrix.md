# Star Wars Trilogy — Switch Matrix Grid and dedicated switches

Read from `Sega_1997_Star_Wars_Trilogy_Manual.pdf` (IPDB 4054, 125 scanned pages, no text layer): the "SWITCH MATRIX GRID & DEDICATED SWITCHES"
drawing on PDF page 25 (printed page 20) and the table "Switch Matrix Grid Descriptions with Part Numbers and Locations"
on PDF page 26 (printed page 21). Every cell was read from a 300 dpi render. The ROM's own Switch Test names all 64
positions with the same drive and return wires (runtime evidence).

## Matrix drives and returns

| Column | Drive transistor | Drive wire | Connector |
| --- | --- | --- | --- |
| 1 | Q1 | GRN-BRN | CN5-P1 |
| 2 | Q2 | GRN-RED | CN5-P3 |
| 3 | Q3 | GRN-ORG | CN5-P4 |
| 4 | Q4 | GRN-YEL | CN5-P5 |
| 5 | Q5 | GRN-BLK | CN5-P6 |
| 6 | Q6 | GRN-BLU | CN5-P7 |
| 7 | Q7 | GRN-VIO | CN5-P8 |
| 8 | Q8 | GRN-GRY | CN5-P9 |

| Row | Receiver | Return wire | Connector |
| --- | --- | --- | --- |
| 1 | U400 | WHT-BRN | CN7-P9 |
| 2 | U400 | WHT-RED | CN7-P8 |
| 3 | U400 | WHT-ORG | CN7-P7 |
| 4 | U400 | WHT-YEL | CN7-P6 |
| 5 | U401 | WHT-GRN | CN7-P5 |
| 6 | U401 | WHT-BLU | CN7-P3 |
| 7 | U401 | WHT-VIO | CN7-P2 |
| 8 | U401 | WHT-GRY | CN7-P1 |

The Playfield Switch Wiring Diagram (PDF page 95, printed page 92) repeats the same wires, pins and drivers, prints the
drive transistors as 2N3904 and the return comparators as LM339AN, and draws every one of the 64 positions as a normally
open contact with a series diode.

## Matrix switches

Switch number = (column - 1) x 8 + row. "Grid" is the grid's cell text joined to one line; "Page 21" is the table's
description. A part cell the table prints once beside several rows is marked "(shared cell)". Switch 15 has two part cells,
TRANS and REC, and switch 56 has two, HANGER and CONTACT.

| # | Col | Row | Grid | Page 21 | Page-21 Col/Row | Part | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | NOT USED | NOT USED | 1 1 | (dashes) | shaded |
| 2 | 1 | 2 | 4TH COIN SLOT | 4TH COIN SLOT | 1 2 | (Export Use) | asterisk on the number |
| 3 | 1 | 3 | 6TH COIN SLOT | 6TH COIN SLOT | 1 3 | (Future Use) | asterisk on the number; name in italics |
| 4 | 1 | 4 | RIGHT COIN SLOT | RIGHT COIN SLOT | 1 4 | 180-5024-00 | asterisk on the number |
| 5 | 1 | 5 | CENTER COIN SLOT / DBA | CENTER COIN SLOT / DBA | 1 5 | Bill Acceptor | asterisk on the number |
| 6 | 1 | 6 | LEFT COIN SLOT | LEFT COIN SLOT | 1 6 | 180-5024-00 | asterisk on the number |
| 7 | 1 | 7 | 5TH COIN SLOT | 5TH COIN SLOT | 1 7 | (Future Use) | asterisk on the number; name in italics |
| 8 | 1 | 8 | NOT USED | NOT USED | 1 8 | (dashes) | shaded |
| 9 | 2 | 1 | NOT USED | NOT USED | 2 1 | (dashes) | shaded |
| 10 | 2 | 2 | NOT USED | NOT USED | 2 2 | (dashes) | shaded |
| 11 | 2 | 3 | NOT USED | NOT USED | 2 3 | (dashes) | shaded |
| 12 | 2 | 4 | 4-BALL TROUGH #1 (LEFT) | 4-BALL TROUGH #1 (LEFT) | 2 4 | 180-5119-00 (shared cell) |  |
| 13 | 2 | 5 | 4-BALL TROUGH #2 | 4-BALL TROUGH #2 | 2 5 | 180-5119-00 (shared cell) |  |
| 14 | 2 | 6 | 4-BALL TROUGH #3 | 4-BALL TROUGH #3 | 2 6 | 180-5119-00 (shared cell) |  |
| 15 | 2 | 7 | 4-BALL TROUGH VUK OPTO | 4-BALL TROUGH VUK OPTO | 2 7 | TRANS 520-5124-00 / REC 520-5125-00 |  |
| 16 | 2 | 8 | SHOOTER LANE | SHOOTER LANE | 2 8 | 180-5100-01 |  |
| 17 | 3 | 1 | 4-BANK DROP #1 (TOP) | 4-BANK DROP #1 (TOP) | 3 1 | 180-5158-00 (shared cell) |  |
| 18 | 3 | 2 | 4-BANK DROP #2 | 4-BANK DROP #2 | 3 2 | 180-5158-00 (shared cell) |  |
| 19 | 3 | 3 | 4-BANK DROP #3 | 4-BANK DROP #3 | 3 3 | 180-5158-00 (shared cell) |  |
| 20 | 3 | 4 | 4-BANK DROP #4 (BOTTOM) | 4-BANK DROP #4 (BOTTOM) | 3 4 | 180-5158-00 (shared cell) |  |
| 21 | 3 | 5 | DROP TARGET HOLE | DROP TARGET HOLE | 3 5 | 180-5145-02 |  |
| 22 | 3 | 6 | BIG RAMP ENTER (LEFT) | BIG RAMP ENTER (LEFT) | 3 6 | 180-5145-00 (shared cell) |  |
| 23 | 3 | 7 | BIG RAMP EXIT | BIG RAMP EXIT | 3 7 | 180-5145-00 (shared cell) |  |
| 24 | 3 | 8 | BIG RAMP ENTER (RIGHT) | BIG RAMP ENTER (RIGHT) | 3 8 | 180-5145-00 (shared cell) |  |
| 25 | 4 | 1 | NOT USED | NOT USED | 4 1 | (dashes) | shaded |
| 26 | 4 | 2 | NOT USED | NOT USED | 4 2 | (dashes) | shaded |
| 27 | 4 | 3 | NOT USED | NOT USED | 4 3 | (dashes) | shaded |
| 28 | 4 | 4 | (F)ORCE S-U | (F)ORCE S-U | 4 4 | 500-6138-01 (shared cell) |  |
| 29 | 4 | 5 | F(O)RCE S-U | F(O)RCE S-U | 4 5 | 500-6138-01 (shared cell) |  |
| 30 | 4 | 6 | FO(R)CE S-U | FO(R)CE S-U | 4 6 | 500-6138-01 (shared cell) |  |
| 31 | 4 | 7 | FOR(C)E S-U | FOR(C)E S-U | 4 7 | 500-6138-01 (shared cell) |  |
| 32 | 4 | 8 | FORC(E) S-U | FORC(E) S-U | 4 8 | 500-6138-01 (shared cell) |  |
| 33 | 5 | 1 | NOT USED | NOT USED | 5 1 | (dashes) | shaded |
| 34 | 5 | 2 | SPECIAL | SPECIAL | 5 2 | 500-5707-00 |  |
| 35 | 5 | 3 | X-WING HOME | X-WING HOME | 5 3 | 180-5119-00 (shared cell) |  |
| 36 | 5 | 4 | X-WING ENABLE | X-WING ENABLE | 5 4 | 180-5119-00 (shared cell) |  |
| 37 | 5 | 5 | X-WING LOADED | X-WING LOADED | 5 5 | 180-5145-02 |  |
| 38 | 5 | 6 | 3-BANK (BOTTOM) | 3-BANK (BOTTOM) | 5 6 | 500-6189-03 (shared cell) |  |
| 39 | 5 | 7 | 3-BANK (MID) | 3-BANK (MID) | 5 7 | 500-6189-03 (shared cell) |  |
| 40 | 5 | 8 | 3-BANK (TOP) | 3-BANK (TOP) | 5 8 | 500-6189-03 (shared cell) |  |
| 41 | 6 | 1 | NOT USED | NOT USED | 6 1 | (dashes) | shaded |
| 42 | 6 | 2 | NOT USED | NOT USED | 6 2 | (dashes) | shaded |
| 43 | 6 | 3 | RIGHT ORBIT TOP | RIGHT ORBIT TOP | 6 3 | 500-5707-00 |  |
| 44 | 6 | 4 | RIGHT ORBIT BOTTOM | RIGHT ORBIT BOTTOM | 6 4 | 500-5706-00 |  |
| 45 | 6 | 5 | TOP VUK | TOP VUK | 6 5 | 180-5116-00 |  |
| 46 | 6 | 6 | BOTTOM VUK | BOTTOM VUK | 6 6 | 180-5145-02 |  |
| 47 | 6 | 7 | LEFT ORBIT BOTTOM | LEFT ORBIT BOTTOM | 6 7 | 500-5707-00 |  |
| 48 | 6 | 8 | NOT USED | NOT USED | 6 8 | (dashes) | shaded |
| 49 | 7 | 1 | TOP TURBO BUMPER | TOP TURBO BUMPER | 7 4 | 180-5015-03 (shared cell) | row cell misprinted 4 |
| 50 | 7 | 2 | LEFT TURBO BUMPER | LEFT TURBO BUMPER | 7 2 | 180-5015-03 (shared cell) |  |
| 51 | 7 | 3 | RIGHT TURBO BUMPER | RIGHT TURBO BUMPER | 7 3 | 180-5015-03 (shared cell) |  |
| 52 | 7 | 4 | BOTTOM TURBO BUMPER | BOTTOM TURBO BUMPER | 7 4 | 180-5015-03 (shared cell) |  |
| 53 | 7 | 5 | LAUNCH BUTTON | LAUNCH BUTTON | 7 5 | 500-6121-06 |  |
| 54 | 7 | 6 | START BUTTON | START BUTTON | 7 6 | 500-6090-06 |  |
| 55 | 7 | 7 | SLAM TILT | SLAM TILT (On Coin Door) | 7 7 | 180-5022-00 | asterisk on the number |
| 56 | 7 | 8 | PLUMB BOB TILT | PLUMB BOB TILT | 7 8 | HANGER 535-5319-00 / CONTACT 535-7563-01 | asterisk on the number |
| 57 | 8 | 1 | LEFT OUTLANE | LEFT OUTLANE | 8 1 | 500-5707-00 (shared cell) |  |
| 58 | 8 | 2 | LEFT RETURN LANE | LEFT RETURN LANE | 8 2 | 500-5707-00 (shared cell) |  |
| 59 | 8 | 3 | LEFT SLINGSHOT | LEFT SLINGSHOT | 8 3 | 180-5054-00 |  |
| 60 | 8 | 4 | RIGHT OUTLANE | RIGHT OUTLANE | 8 4 | 500-5707-00 (shared cell) |  |
| 61 | 8 | 5 | RIGHT RETURN LANE | RIGHT RETURN LANE | 8 5 | 500-5707-00 (shared cell) |  |
| 62 | 8 | 6 | RIGHT SLINGSHOT | RIGHT SLINGSHOT | 8 6 | 180-5054-00 |  |
| 63 | 8 | 7 | NOT USED | NOT USED | 8 7 | (dashes) | shaded |
| 64 | 8 | 8 | NOT USED | NOT USED | 8 8 | (dashes) | shaded |

Notes on the table page: "Note: The ¥ Coin Switch (for Japan) is 180-5091-00". "* The following switches are located in the
cabinet and are not noted in the diagram above: 2 4 5 6 55 56". "The following switches are not used: 1 8 9 10 11 25 26 27 33
41 42 48 63 64". Switches 3 and 7 carry the asterisk in the table but are missing from the first list.

## Dedicated switches

IC U206 inputs; ground is BLK on CN6-P1 and -P11.

| Input | Wire | Connector | Printed name | Label |
| --- | --- | --- | --- | --- |
| 1 | GRY-BRN | CN6-P2 | #1 LEFT FLIPPER BUTTON | DS-1 |
| 2 | GRY-RED | CN6-P3 | #2 LEFT FLIPPER E.O.S (End-of-Stroke) | DS-2 |
| 3 | GRY-ORG | CN6-P4 | #3 RIGHT FLIPPER BUTTON | DS-3 |
| 4 | GRY-YEL | CN6-P6 | #4 RIGHT FLIPPER E.O.S. (End-of-Stroke) | DS-4 |
| 5 (Not Used) | GRY-GRN | CN6-P7 | NOT USED (shaded) | DS-5 |
| 6 | GRY-BLU | CN6-P8 | #6 VOLUME (RED BUTTON) (Normal) (In Test: LEFT) | DS-6 |
| 7 | GRY-VIO | CN6-P9 | #7 SERV. CRED. (GREEN BUTTON) (Normal) (In Test: RIGHT) | DS-7 |
| 8 | GRY-BLK | CN6-P10 | #8 BEGIN TEST (BLACK BUTTON) (Normal) (In Test: ENTER) | DS-8 |

## Cabinet switch parts (PDF page 63, printed page 60, General Switches)

- Flipper Stack Power Switch 180-5160-00, quantity 2 (the two cabinet flipper buttons' contacts).
- Service switch set 180-5012-03.
- Dual switch 500-5808-00: memory protect 180-5000-00 and power interlock 180-5136-00.

## Country DIP switches (PDF page 5, printed DR. 3, "CPU DIP SWITCH SETTINGS, LOC. SW300 CPU/SOUND BOARD")

Positions printed ON; every other position of the eight is printed OFF. "*All countries not noted use the "USA Setting"".

| Country | ON | Country | ON | Country | ON |
| --- | --- | --- | --- | --- | --- |
| USA * | none | FRANCE | 2, 3 | NORWAY | 2, 4 |
| AUSTRIA | 1 | GERMANY | 1, 2, 3 | SWEDEN | 1, 2, 4 |
| BELGIUM | 2 | ITALY | 4 | SWITZERLAND | 3, 4 |
| BRAZIL | 1, 3, 4 | JAPAN | 1, 4 | UK | 1, 3 |
| CANADA | 1, 2 | NETHERLANDS (Holland / Dutch) | 3 | | |

The same page heads itself "INSTALL 4 BALLS!" and "is a 4-Ball Game!".
