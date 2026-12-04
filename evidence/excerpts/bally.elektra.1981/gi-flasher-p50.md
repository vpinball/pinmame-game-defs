# Elektra G.I. flasher schematic (PDF page 50, W-1253 b)

- Source: `Bally_1981_Elektra_Installation_And_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf`, PDF page 50.
- Method: the page was rendered at 150 dpi (2550 x 1650) and read whole from the render.
- Region: the whole drawing and the title block's name, assembly and game fields; the title-block boilerplate is not transcribed.

## Title block

Name "G I FLASHER (SCHEMATIC)", part no. "W-1253 b", "ASSEM. NO. USED" "AS-2518-68", game "#1219", drawn "FFC" "1-22-81".

## Board

The dashed board outline is labelled "P2948-451 (M645-584)"; connector "J1" on its right edge.

- J1-6 "GND", drawn to ground; R2 "10Ω" from that line to U1 pin 6.
- "U1" "MOC 3011": LED side pin 1 through "R1 330Ω" to J1-2 "SWITCHED ILL BUSS"; pin 2 to J1-3 "LAMP DRIVER BOARD SCR". Triac side pin 6 (to R2) and pin 4 to J1-4 "GATE".
- J1-1 "N/U".
- J1-5 "KEY".

## Outside the board

- A "#44" lamp is drawn between the SWITCHED ILL BUSS line (J1-2) and the LAMP DRIVER BOARD SCR line (J1-3); an SCR symbol takes the J1-3 line to ground.
- J1-4 GATE runs to the gate of a triac in a dashed box labelled "MOUNTED ON POWER MODULE AS-2518-54". The triac switches "TYP. G.I. LAMPS" (three lamp symbols drawn) between "G.I. BUSS" and two "G.I. RETURN" lines.

The sheet's game number is #1219, so the board drawing is generic to the assembly; the Elektra playfield sheet (PDF page 44) places one such driver on each panel, 1A17 (top) and 2A17 (lower), with a G.I. FLASHER LITE on each.
