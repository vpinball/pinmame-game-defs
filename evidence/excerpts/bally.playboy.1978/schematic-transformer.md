# Playboy - transformer assembly sheet: the A2 connectors J1, J2 and J3 and their supplies

Transcribed from `Bally_1978_Playboy_Schematics.pdf`, PDF page 5, the "POWER TRANSFORMER MODULE SCHEMATIC" W-1185-1c (title block game number "1074-E", dated "FEB 21 1977"; the sheet is shared between games). Pins are listed in the order the sheet draws them. The last column says which drawn line each pin joins; it is a reading of the drawing, not printed text.

## J1 PLAYFIELD

| pin | printed | joins |
| ---: | --- | --- |
| 1 | GEN. ILL. RET. | ground line |
| 7 | SW. ILL. BUS. | 5.4 VDC line |
| 8 | GEN. ILL. BUS. | 7.3 VAC line |
| 6 | SOLENOID BUS. | 43 VDC line |
| 4 | KEY | *(not connected)* |
| 3 | SPARE | *(not connected)* |
| 5 | GENERAL ILL. BUS | jumper to J3-11 |
| 2 | GENERAL ILL. RET. | ground line |

## J2 CABINET

| pin | printed | joins |
| ---: | --- | --- |
| 6 | A.C. POWER | fuse F6, 3A (SB) |
| 7 | A.C. RET | A.C. return |
| 2 | SOLENOID BUS | 43 VDC line |
| 1 | GEN. ILL. BUS. | 7.3 VAC line |
| 5 | GEN. ILL. RET. | ground line |
| 9 | FLIP SW. RET. | ground line |
| 10 | POWER LINE GRD | ground line |
| 3 | SPARE | *(not connected)* |
| 4 | SPARE | *(not connected)* |
| 8 | KEY | *(not connected)* |

## J3 BACKBOX

| pin | printed | joins |
| ---: | --- | --- |
| 9 | RELAY | 43 VDC line |
| 12 | Z.C. INPUT, A4J4-15 | 43 VDC line |
| 13 | SOLENOID BUS. | 43 VDC line |
| 5 | TO REG (190) INPUT | 230 VDC |
| 11 | GEN. ILL BUS | 7.3 VAC line |
| 6 | SW. ILL BUS | 5.4 VDC line |
| 8 | TO REG (+5) INPUT | 11.9 VDC |
| 2 | GEN. ILL. RET. | ground line |
| 3 | SW. LAMP RET. | ground line |
| 4 | SW. LAMP RET | ground line |
| 14 | SW. LAMP RET. | ground line |
| 15 | TO REG (+5) RET. | ground line |
| 16 | TO REG 190 RET. | ground line |
| 17 | TO REG +5 FILT RET. | ground line |
| 18 | TO REG (190) FILT RET. | ground line |
| 19 | SOLENOID RET. BUS. | ground line |
| 20 | SOLENOID RET. BUS. | ground line |
| 10 | GEN. ILL. BUS. | jumper to J3-11 |
| 7 | KEY | *(not connected)* |
| 1 | GEN. ILL. RET. | ground line |

## Secondaries

| winding terminals | printed | fuse | test point |
| --- | --- | --- | --- |
| 2, 6 | 49VAC | F4 5A | TP5 43VDC |
| 8, 10 | 173VAC | F2 .75A (SB) | TP2 230VDC |
| 11, 18 | 7.3VAC | F5 20A | TP4 7.3VAC |
| 13, 14 | 7.8VAC | F1 10A | TP1 5.4VDC |
| 15, 16 | 12VAC | F3 4A | TP3 11.9VDC |

Terminal 18 of the 7.3 VAC winding joins the ground line. The general illumination buses therefore have no switch and no driver between the F5 fuse and the connectors.

## Notes and revisions about the general illumination

- "2. VOLTAGES SHOWN ARE FOR GAME IN POWER-UP CONDITION."
- Change 1 B: "ADDED JUMPER J1-5 TO J3-1" (the last digits run into the frame); the drawing joins J1-5, J3-11 and J3-10.
- Change 2 D: "J1-2 READ "GND"".
