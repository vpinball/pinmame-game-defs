# High Roller Casino — Cabinet and Coin Door Wiring

Transcribed from `Stern_2001_High_Roller_Casino_Manual.pdf` (Stern *High Roller Casino* game manual, 170-page PDF with a text layer), PDF page 112 (printed page 98).

- "UK ONLY: 2 Extra Cabinet Buttons for the Post Save™ Feature are used. The Left Button operates the Left Outlane Ball Deflector. The Right Button operates the Right Outlane Ball Deflector. Both buttons pushed together operate the Center Up/Down Post. Both buttons are located under the Flipper Buttons." Left: GRN-BRN and WHT-BRN; right: GRN-BRN and WHT-GRY, a diode 1N4001 each.
- Service buttons at CPU CN6: pin 10 GRY-BLK BEGIN TEST / ENTER: BLACK; pin 9 GRY-VIO SERVICE CREDITS / RT.: GREEN; pin 8 GRY-BLU VOLUME / LEFT: RED. Flipper buttons: pin 4 GRY-ORG right, pin 2 GRY-BRN left. Ground BLK at CN7 pin 10.
- Memory Protect Switch: BLK-RED at CN6 pin 12 and BLK.
- Coin meter: RED 22, J16-7 +5VDC; VIO-GRY 78, J7-10 Q24.
- Coin switches on GRN-BRN, CN5-P1 (Sw. Drive 1): 4th coin slot WHT-RED (European Use), 6th coin slot WHT-ORG (Future Use), right coin slot WHT-YEL.
- G.I. lamps on the coin door: YEL-WHT and WHT-GRN, 6.3V AC, from J15.
- J16-3 is labelled +12VDC.
