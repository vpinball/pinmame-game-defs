# Factory serial 24 driver board

Literal connector transcription from PDF 155, printed 3-25, "Serial 24 Driver Board A-21967-2 (For Life Light Feature)", and the register routing of its schematic, PDF 156, printed 3-26.

| Pin | Wire | Printed purpose |
| --- | --- | --- |
| J2-1 | BRN-WHT | Sol.37 from Power Driver Board J110-1 |
| J2-2 | BLU-WHT | Sol. 40 from Power Driver Board J110-5 |
| J2-3 | YEL-WHT | Sol. 39 from Power Driver Board J110-4 |
| J2-4 | ORG-WHT | Sol. 38 from Power Driver Board J110-3 |
| J2-5 | KEY | [blank] |
| J2-6 | BLK | Ground from Power Driver Board J138-3 |
| J2-7 | GRY-YEL | +12V from Power Driver Board J138-2 |
| J3-1 | YEL-BRN | To Right 24 LED Board |
| J3-2 | YEL-RED | To Right 24 LED Board |
| J3-3 | YEL-ORG | To Right 24 LED Board |
| J3-4 | YEL-BLK | To Right 24 LED Board |
| J3-5 | YEL-GRN | To Right 24 LED Board |
| J3-6 | YEL-GRN | To Right 24 LED Board |
| J3-7 | YEL-VIO | To Right 24 LED Board |
| J3-8 | YEL-GRY | To Right 24 LED Board |
| J3-9 | KEY | [blank] |
| J3-10 | GRY | To Right 24 LED Board |
| J4-1 | RED-BRN | To Right 24 LED Board |
| J4-2 | RED-BLK | To Right 24 LED Board |
| J4-3 | RED-ORG | To Right 24 LED Board |
| J4-4 | RED-YEL | To Right 24 LED Board |
| J4-5 | N/C | [blank] |
| J4-6 | N/C | [blank] |
| J4-7 | N/C | [blank] |
| J4-8 | KEY | [blank] |
| J4-9 | N/C | [blank] |
| J4-10 | N/C | [blank] |
| J5-1 | YEL-BRN | To Left 24 LED Board |
| J5-2 | YEL-RED | To Left 24 LED Board |
| J5-3 | YEL-ORG | To Left 24 LED Board |
| J5-4 | YEL-BLK | To Left 24 LED Board |
| J5-5 | YEL-GRN | To Left 24 LED Board |
| J5-6 | YEL-BLU | To Left 24 LED Board |
| J5-7 | KEY | [blank] |
| J5-8 | YEL-VIO | To Left 24 LED Board |
| J5-9 | YEL-GRY | To Left 24 LED Board |
| J5-10 | GRY | To Left 24 LED Board |
| J6-1 | RED-BRN | To Left 24 LED Board |
| J6-2 | RED-BLK | To Left 24 LED Board |
| J6-3 | RED-ORG | To Left 24 LED Board |
| J6-4 | RED-YEL | To Left 24 LED Board |
| J6-5 | N/C | [blank] |
| J6-6 | KEY | [blank] |
| J6-7 | N/C | [blank] |
| J6-8 | N/C | [blank] |
| J6-9 | N/C | [blank] |
| J6-10 | N/C | [blank] |

This sheet prints J3-6 as YEL-GRN, like J3-5; the LED board's sheet 3-27 prints YEL-BLU for the same connection, as both sheets do for J5-6.

| Register (4094) | Serial input | Outputs 1 to 8 |
| --- | --- | --- |
| U2 | DA | transistors Q1 to Q8, labels DA1 to DA8, J3-1 to J3-8 |
| U3 | output of U2 | outputs 1 to 4: Q9 to Q12, DA9 to DA12, J4-1 to J4-4; outputs 5 to 8: bus labels only, no transistor drawn |
| U4 | DB | Q17 to Q24, DB1 to DB8, J5-1 to J5-6, J5-8 and J5-9 |
| U5 | output of U4 | outputs 1 to 4: Q25 to Q28, DB9 to DB12, J6-1 to J6-4; outputs 5 to 8: bus labels only, no transistor drawn |

The component drawing on 3-25 also shows places for Q13 to Q16 and Q29 to Q32; the schematic does not draw them and the connector pins on their side are N/C.
