# Centaur - G.I. flasher (W-1253 b)

Source: `Bally_1981_Centaur_Installation_and_General_Game_Operation_Instructions_with_schematics_OCR_searchable.pdf`, PDF page 46, the Aux. Driver (G.I. Flasher) board P2948-451 (M645-584). Read from the rendered page; the page's OCR layer carries another page's text.

| J1 | drawn function | on the board |
| ---: | --- | --- |
| 1 | N/U | |
| 2 | SWITCHED ILL BUSS | through R1, 330 ohm, to the LED anode (pin 1) of U1, a MOC 3011 |
| 3 | LAMP DRIVER BOARD SCR | the LED cathode (pin 2) of U1 |
| 4 | GATE | the opto-triac (pin 4) of U1, and on to the gate of the triac |
| 5 | KEY | |
| 6 | GND | through R2, 10 ohm, to the opto-triac (pin 6) of U1 |

Off the board the sheet draws one lamp marked "#44" between SWITCHED ILL BUSS and the LAMP DRIVER BOARD SCR line, the SCR to ground, and the triac "MOUNTED ON POWER MODULE AS-2518-54" between "TYP. G.I. LAMPS" (three lamp symbols in parallel, fed from G.I. BUSS) and two lines marked G.I. RETURN.
