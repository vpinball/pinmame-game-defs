# Fire! — ROM and Jumper Table and Solenoid Table (PDF page 2, no printed folio)

Source: `Williams_1987_Fire_Instruction_Manual.pdf` (75 pages, SHA-256
`ca74750161c39853dfcb77d477376b08ceea094fa6c322dd372fd49d589c5c60`), PDF page 2. The page prints no
folio; it carries the "FIRE! ROM and Jumper Table" above the "FIRE! Solenoid Table". Read visually from
the 300 dpi grayscale render (`pages-hi/page-002.png`); the scan has no text layer and Windows OCR was
used only to locate pages. Every row and every column is transcribed. Superscript note markers are
written `^n`.

## FIRE! ROM and Jumper Table

| Game | System 11A CPU Rev. | P/N - U15 Game µP | P/N - U27 G. ROM 1 | P/N - U26 G. ROM 2 | P/N - U21 S. ROM 1 | P/N - U22 S. ROM 2 | P/N - U24 Sound µP | Jumpers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PIN•BOT | -, A | 5400-09150-00 | A-5343-549-2 | A-5343-549-1 | A-5343-549-4 | A-5343-549-3 | 5400-09150-00 | W1, 2, 4, 5, 7, 8, 11, 12, 13, 14, 16, 17, and 18 |
| TIC TAC STRIKE | -, A | (vertical arrow) | Not Used | A-5343-1919-1 | A-5343-1919-3 | A-5343-1919-2 | (vertical arrow) | W1, 2, 4, 5, 7, 8, 11, 12, 13, 14, 16, 17, and 18 |
| MILLIONAIRE | -, A | (vertical arrow) | A-5343-555-2 | A-5343-555-1 | A-5343-555-4 | A-5343-555-3 | (vertical arrow) | W1, 2, 4, 5, 7, 8, 11, 12, 13, 14, 16, 17, and 18 |
| F-14 TOMCAT | -, A | (vertical arrow) | A-5343-554-2 | A-5343-554-1 | A-5343-554-4 | A-5343-554-3 | (vertical arrow) | W1, 2, 4, 5, 7, 8, 11, 12, 13, 14, 16, 17, and 18 |
| FIRE! | -, A | (arrow down) | A-5343-556-2 | A-5343-556-1 | A-5343-556-4 | A-5343-556-3 | (arrow down) | W1, 2, 4, 5, 7, 8, 11, 12, 13, 14, 16, 17, and 18 |

Part numbers printed on two lines (`A-5343-` / `556-2`) are joined.

## FIRE! Solenoid Table

Column headers as printed: `Sol. No.` | `Function` | `Solenoid Type` | `Wire^1 Color` | `Connections`
spanning `CPU Bd.` and `Playfield/ Cabinet` | `Driver Trans.` | `Solenoid Part Number / Flashlamp Type`
with the small line `b = Backbox    p = Playfield` under that heading.

In rows 01A to 08C the two wire colours of an A/C pair are printed inside braces, the `CPU Bd.` cell
prints the A row's pin on the first line and the C row's bracketed wire colour on the second, and the
`Playfield/Cabinet` cell prints `8P3-n (to Bm on` on the A row and `Diode Sw. Bd.)` on the C row. Each
printed line is kept as its own row.

| Sol. No. | Function | Solenoid Type | Wire Color | CPU Bd. | Playfield/Cabinet | Driver Trans. | Solenoid Part Number / Flashlamp Type |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 01A^3 | Outhole Kicker | Switched | Vio-Brn | 1P11-1 | 8P3-1 (to B1 on | Q33 | AE-23-800-01 |
| 01C^3 | L. Rescue & 3-Bank Flashers | Switched | Blk-Brn | (Gry-Brn) | Diode Sw. Bd.) | Q33 | #89 flashlamps 4p |
| 02A^3 | Ball Shooter Lane Feeder | Switched | Vio-Red | 1P11-3 | 8P3-2 (to B2 on | Q25 | AE-23-800-03 |
| 02C^3 | R. Rescue & 3-Bank Flashers | Switched | Blk-Red | (Gry-Red) | Diode Sw. Bd.) | Q25 | #89 flashlamps 4p |
| 03A^3 | Left Ramp Raise | Switched | Vio-Orn | 1P11-4 | 8P3-3 (to B3 on | Q32 | AE-24-900-02 |
| 03C^3 | Center Ramp Flashers | Switched | Blk-Orn | (Gry-Orn) | Diode Sw. Bd.) | Q32 | #89 flashlamps 2p |
| 04A^3 | Left Ramp Lower | Switched | Vio- Yel | 1P11-5 | 8P3-4 (to B4 on | Q24 | SM-26-600-DC |
| 04C^3 | Window & FIRE Flashers | Switched | Blk-Yel | (Gry-Yel) | Diode Sw. Bd.) | Q24 | #89 flashlamps 2p |
| 05A^3 | Fireplug | Switched | Vio-Grn | 1P11-6 | 8P3-5 (to B5 on | Q31 | AE-23-800-06 |
| 05C^3 | Right Ramp Lower | Switched | Blk-Grn | (Gry-Grn) | Diode Sw. Bd.) | Q31 | SM-26-600-DC |
| 06A^3 | Right Lock-up | Switched | Vio-Blu | 1P11-7 | 8P3-6 (to B6 on | Q23 | AE-23-800-02 |
| 06C^3 | Lwr L. 3-Bank & L. B'box Flash | Switched | Blk-Blu | (Gry-Blu) | Diode Sw. Bd.) | Q23 | #89 flashlamps 2b,1p |
| 07A^3 | Right Ramp Raise | Switched | Vio-Blk | 1P11-8 | 8P3-7 (to B7 on | Q30 | AE-24-900-02 |
| 07C^3 | Lwr R. 3-Bank & R. B'box Flash | Switched | Blk-Vio | (Gry-Vio) | Diode Sw. Bd.) | Q30 | #89 flashlamps 2b,1p |
| 08A^3 | Knocker (or Ticket Dispenser) | Switched | Vio-Gry | 1P11-9 | 8P3-8 (to B8 on | Q22 | AE-23-800-03 |
| 08C^3 | Bell | Switched | Blk-Gry | (Gry-Blk) | Diode Sw. Bd.) | Q22 | AE-23-800-02 |
| 09 | Center Ramp Motor | Controlled | Brn-Blk | 1P12-1 | 8P3-9 | Q17 | 5580-12145-00^4 |
| 10 | General Illum. (Playfield) | Controlled | Brn-Red | 1P12-2 | 8P3-10 | Q9 | 5580-12145-00^4 |
| 11 | General Illum. (Backbox) | Controlled | Brn-Orn | 1P12-4 | 6P3-5 | Q16 | 5580-12145-00^4 |
| 12 | Solenoid A/C Select Relay | Controlled | Brn-Yel | 1P12-5 | 8P3-12 | Q8 | 5580-12145-00^4 |
| 13 | Flames/Motor Relay (P'fld) | Controlled | Brn-Grn | 1P12-6 | 8P3-13 | Q15 | 5580-12145-00^4 |
| 14 | Flames Flasher (B'box) | Controlled | Brn-Blu | 1P12-7 | 8P3-14 | Q7 | #89 flashlamps |
| 15 | Left Kickbig | Controlled | Brn-Vio | 1P12-8 | 8P3-15 | Q14 | AE-23-800-03 |
| 16 | Window Lites Relay | Controlled | Brn-Gry | 1P12-9 | 8P3-16 | Q6 | 5580-12145-00^4 |
| 17 | Not Used | Special #1 | Blu-Brn | 1P19-7 | 8P3-17 | Q75 | (blank) |
| 18 | Not Used | Special #2 | Blu-Red | 1P19-4 | 8P3-18 | Q71 | (blank) |
| 19 | Upper Left Kicker | Special #3 | Blu-Orn | 1P19-3 | 8P3-19 | Q73 | AE-24-900-02 |
| 20 | Upper Right Kicker | Special #4 | Blu-Yel | 1P19-6 | 8P3-20 | Q69 | AE-24-900-02 |
| 21 | Lower Left Kicker | Special #5 | Blu-Grn | 1P19-8 | 8P3-21 | Q77 | AE-23-800-03 |
| 22 | Lower Right Kicker | Special #6 | Blu-Blk | 1P19-9 | 8P3-22 | Q79 | AE-23-800-03 |
| - | Right Flipper | - | Orn-Vio [Blu-Vio] | 1P19-1 | 7P1-15 [7P1-16,8P3-34]^2 | - | FL11630-50VDC |
| - | Left Flipper | - | Orn-Gry [Blu-Gry] | 1P19-2 | 7P1-18 [7P1-19,8P3-32]^2 | - | FL11630-50VDC |

Notes printed under the table, verbatim:

> Notes: 1. Wire colors, except flipper Orn-Vio and Orn-Gry, are ground connections (to coil terminal
> with unbanded end of diode). Flipper Orn-Vio and Orn-Gry wires connect from CPU Board to flipper
> switch. 2. Flipper connections shown in braces are from flipper switch to flipper coil. 3. "A"
> coils are pulsed, when Sol. 12 is de-energized; "C" coils are pulsed, with Sol. 12 energized. Wire
> colors in brackets are those from respective A and C terminals corresponding to the B terminal
> connection listed for the Diode Switching Board, which controls the device pulsing by Sol. 12. 4.
> Relay (p/n 5580-12145-00) is mounted on Relay Bd. p/n C-11677-2 or C-11677-3.

Uncertain cells: none.
