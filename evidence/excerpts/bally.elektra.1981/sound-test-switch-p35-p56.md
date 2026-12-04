# Elektra Squawk & Talk test switch: parts list (PDF page 35) and schematic (PDF page 56, W-1250-2b)

- Source: `Bally_1981_Elektra_Installation_And_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf`, PDF pages 35 and 56.
- Method: both pages were rendered at 150 dpi (page 35 1275 x 1650, page 56 2550 x 1650) and read from the renders.
- Region: on page 35, the heading and item 65 of the components parts list (items 26-86 are on the page; the other rows are not transcribed). On page 56, the test switch and the MPU pins it connects to, and the title-block name, assembly and game fields; the rest of the schematic is not transcribed.

## Page 35 (printed page 30)

Heading: "SQUAWK & TALK MODULE", "AS 2518-61B", "COMPONENTS PARTS LIST". Columns "ITEM", "QTY.", "REFERENCE DESIGNATION", "DESCRIPTION", "BALLY PART #".

| ITEM | QTY. | REFERENCE DESIGNATION | DESCRIPTION | BALLY PART # |
|---|---|---|---|---|
| 65 | 1 | SW. 1 | P.C.B. Switch | E-658-1 |

## Page 56

Title block: name "SQUAWK & TALK SCHEMATIC A8", "ASSEM NO USED" "AS-2518-61", part number at the top right "W-1250-2b", game "#1239".

- "SW1" "TEST SW" is drawn as a normally open push contact between ground and the line to pin 6 of "U1" "MPU" "MC6802 OR MC6808", which is labelled "NMI" (overbar) on the chip. The same line is pulled up to +5 V through "R2" (printed "R2 3.3K (X4)"; R3, R4 and R5 pull up pins 2, 3 and 4). Checked on a 300 dpi crop.
- A "SELFTEST LED" (LED1, with "R6 470 1/2 W" and "Q1 2N3904") is drawn below it, switched by Q1 through "R7 8.2K".

The sheet is generic to the Squawk & Talk assembly. Its title calls the board A8; the Elektra backbox sheet (PDF page 46) heads the sound connector "SQUAWK + TALK SYSTEM MODULE A14" and also prints A8J1 pin references.
