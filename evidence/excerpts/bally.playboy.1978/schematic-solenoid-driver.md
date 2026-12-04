# Playboy - A3 solenoid driver: momentary outputs, continuous outputs and the flipper enable relay

Transcribed from `Bally_1978_Playboy_Schematics.pdf`, PDF page 3, the "SOLENOID DRIVER VOLTAGE REGULATOR SCHEMATIC" sheet W-1183-11c (game 1116-E, "REG & SOLENOID DRIVE ASSEMBLY A3"; the title block is dated 5-26-78), read from native-resolution crops of the ~320 dpi scan. Transcribed here: the momentary-solenoid bank select inputs, the momentary outputs at the right-hand connectors (J2, J3, J1, J5), the continuous solenoid drivers at J4, the flipper circuit and the sheet's notes. The driver stage of each decoder output, and every connector pin its driver's collector reaches, are in the driver-stage table below; those routes were followed wire by wire over the scan with a line-following script and checked by eye on zoomed crops, a line crossing another without a junction dot being taken as not connected. Not transcribed: the +5 V regulator and the +190 VDC regulator. Component values are the sheet's own; "IN4004" is printed with a letter I. A bracketed letter under a connector name ("B", "C", "P") is the connector-code letter printed with it (note "CONNECTOR CODE" below).

## Momentary solenoid bank select

U2 is labelled "74154 BINARY TO ONE OF SIXTEEN DECODER". The inputs reach it from connector J4 (letter "B"), each pin marked with the AID test point asterisk, with R1-R4 100K pull-ups to +5:

| A3 J4 pin | PIA line | U2 pin | U2 input |
| ---: | --- | ---: | --- |
| 6 | PB0 | 23 | A |
| 5 | PB1 | 22 | B |
| 4 | PB2 | 21 | C |
| 3 | PB3 | 20 | D |
| 7 | CB2 | 19 | G2 |

CB2 is annotated "LOW WHEN SELECTED"; the bracket beside J4 is labelled "MOMENTARY SOLENOID" for PB0-PB3 and "SOLENOID BANK SELECT" for the group. U2 pin 18 (G1) goes to ground. U2's sixteen outputs are labelled 0 to 15 beside pins 1-11 and 13-17 (printed "0000-0" for output 0).

## Momentary solenoid outputs

Each output arrow ends at a connector pin on the right of the sheet. The load name is the label printed beside the pin; *(no label)* means none is printed.

| connector | pin | printed load |
| --- | ---: | --- |
| J2 | 9 | *(no label)* |
| J2 | 4 | *(no label)* |
| J2 | 10 | *(no label)* |
| J2 | 11 | *(no label)* |
| J2 | 5 | KNOCKER |
| J2 | 6 | *(no label)* |
| J2 | 12 | N/U |
| J3 | 7 | *(no label)* |
| J3 | 4 | *(no label)* |
| J1 | 5 | OUTHOLE |
| J1 | 2 | *(no label)* |
| J1 | 3 | *(no label)* |
| J5 | 10 | GROTTO KICKBACK |
| J5 | 12 | LEFT BUMPER |
| J5 | 11 | RIGHT BUMPER |
| J5 | 9 | BOTTOM BUMPER |
| J5 | 15 | LEFT SLINGSHOT |
| J5 | 13 | DROP TARGET RESET |
| J5 | 14 | RIGHT SLINGSHOT |
| J5 | 8 | *(no label)* |

The printed order of J5 is 10, 12, 11, 9, 15, (gap), 13, 14, (gap), 8, as listed. The J1 box is printed with its pins in the order 5, 2, 3, with the word OUTHOLE beside pin 5 only. The word KNOCKER is printed between the J2 box and the J4 box at the height of J2 pin 5.

## Momentary driver stages

Each U2 output runs through its series resistor into a CA3081 array transistor (U1, U3 or U4; note 6 below), then through a 120Ω resistor and an IN4004 diode to the base of its driver transistor, which has a 330Ω resistor to ground and a .002 capacitor from collector to base. The driver's collector is the output. The small number printed beside each series resistor is the 74154 pin (1 to 11, then 13 to 17; pin 12 is ground), not the output number. Pins reached are listed in the order the collector line meets them; a pin reached through a junction dot is a branch of the same collector.

| U2 output | U2 pin | series R | array | 120Ω R | diode | driver | collector reaches |
| ---: | ---: | --- | --- | --- | --- | --- | --- |
| 0 | 1 | R57 | U1 | R5 | CR2 | Q2 (printed "SE9302 (X15)") | J2-4, J1-3 |
| 1 | 2 | R58 | U1 | R7 | CR1 | Q1 | J2-9, J1-2 |
| 2 | 3 | R59 | U1 | R9 | CR5 | Q5 | J2-10 |
| 3 | 4 | R60 | U1 | R11 | CR6 | Q6 | J2-11 |
| 4 | 5 | R61 | U1 | R13 | CR7 | Q7 | J2-12 (N/U) |
| 5 | 6 | R62 | U1 | R15 | CR3 | Q3 | J2-5 (KNOCKER), J3-4 |
| 6 | 7 | R63 | U1 | R17 | CR4 | Q4 | J1-5 (OUTHOLE) |
| 7 | 8 | R64 | U3 | R19 | CR8 | Q8 | J5-10 (GROTTO KICKBACK) |
| 8 | 9 | R65 | U3 | R21 | CR13 | Q13 | J5-12 (LEFT BUMPER) |
| 9 | 10 | R66 | U3 | R23 | CR14 | Q14 | J5-11 (RIGHT BUMPER) |
| 10 | 11 | R67 | U3 | R25 | CR9 (smudged; the 9 can read as an E) | Q9 | J5-9 (BOTTOM BUMPER) |
| 11 | 13 | R68 | U3 | R27 | CR10 | Q10 | J5-15 (LEFT SLINGSHOT) |
| 12 | 14 | R69 | U3 | R29 | CR12 | Q12 | J5-13 (DROP TARGET RESET) |
| 13 | 15 | R70 | U3 | R31 | CR11 | Q11 | J5-14 (RIGHT SLINGSHOT) |
| 14 | 16 | R71 | U4 | R33 | CR16 | Q16 | J2-6, J3-7, J5-8 (one vertical line, met by Q16's collector at a dot beside J5-8) |
| 15 | 17 | *(none)* | | | | | printed "OPEN" |

Every momentary output pin listed in the outputs table above is reached by exactly one collector. "SE9302 (X15)" is printed once, beside Q2.

## Continuous solenoid drivers

| A3 J4 pin | sheet label | PIA line | driver | output |
| --- | --- | --- | --- | --- |
| 8 | FLIPPER DISABLE | PB6, CONT. 1 | R37 3.9K, U4 pins 3 and 2 (P/03081), R38 120Ω, CR15 IN4004, Q15 SE9302 (R39 330Ω, C11 .002) | the K1 relay coil (pins 8 and 7), labelled "FLIPPER ENABLE RLY.", returned to "43 VDC", with CR20 IN4004 drawn across the coil |
| 11 | *(no label beside the pin)* | PB4, CONT. 2 | R40 3.9K, U4 pins 9 and 10 (P/03081), R41 120Ω, CR17 IN4004, Q17 SE9302 (R42 330Ω, C12 .002) | J5 pin 7, "N/U" |
| 10 | *(no label beside the pin)* | PB7, CONT. 3 | R43 3.9K, U4 pins 12 and 11 (P/03081), R44 120Ω, CR18 IN4004, Q18 SE9302 (R45 330Ω, C13 .002) | J2 pin 15, "N/U"; a junction dot on the same line also takes it up to J5 pin 3 ("N/U") and down to J3 pin 9 ("N/U"). Q19's COIN LD. line crosses that vertical line without a dot |
| 9 | COIN LOCK OUT | PB5, CONT. 4 | R46 3.9K, U4 pins 14 and 13 (P/03081), R48 120Ω, CR19 IN4004, Q19 SE9302 (R47 330Ω, C14 .002) | J2 pin 8, "COIN LD." (the leading C of the label is faint in the scan; read as "COIN LD.") |

J4 pin 12 is "N/U"; pins 1 and 2 are printed stacked beside "N/U" and "KEY" (pin 1 "N/U", pin 2 "KEY" by the plug sheet's numbering). J5 pin 3 and J3 pin 9 are "N/U" on the vertical line that Q18's collector reaches at a junction dot beside J2 pin 15; Q19's COIN LD. line to J2 pin 8 crosses that line without a dot; J3 pins 24 and 23 are labelled "+43V SOLENOID GRD." The J3 box that carries pins 9, 24 and 23 and the J2 box for the flipper switches and pins 15 and 8 are printed with connector-code letters "B" and "C" respectively.

## Flipper circuit

The K1 contacts sit between the flipper buttons and the flipper coils. The relay coil is drawn between pin 8 (top, connected to the CONT. 1 driver output) and pin 7 (to "43 VDC"):

| connector | sheet label |
| --- | --- |
| J2 pin 2 (code C) | "6 FLIPPER SW." labelled "LEFT" on the contact side; "TO LEFT FLIPPER BUTTON" |
| J2 pin 1 (code C) | "5 FLIPPER SW." labelled "RIGHT" on the contact side; "TO RIGHT FLIPPER BUTTON" |
| J1 pin 8 (code P) | "TO LEFT FLIPPERCOIL" (as printed) |
| J1 pin 9 (code P) | "TO RIGHT FLIPPER COIL" |
| J3 pin 5 (code B) | "TO A2J3-9", fed from the "FLIPPER ENABLE RLY." line |

Contact numbers printed on the relay are "4" (J1 pin 8 side, paired with "6") and "3" (J1 pin 9 side, paired with "5"); a dashed line joins the two contacts to the relay coil pin 8. Each button reaches its coil line only through K1.

## Notes printed on the sheet

> 1. E-710, LAMBDA - LAS 1405 / NATIONAL - LM323 K / FAIRCHILD - 78H05KC
> 2. J1-KK156-3 PIN KEY PIN 7 / J2-KK156-15 PIN KEY PIN 3 / J3-KK100-25 PIN KEY PIN 2 / J4-KK100-12 PIN KEY PIN 2 / J5-KK156-15 PIN KEY PIN 6
> 3 PREFIX ALL REFERENCE DESIGNATIONS WITH "A3".
> 4 "U1","4","3" PINS 5 AN*(illegible)* ARE *(illegible)*ROUNDED. (the middle and the first letter of the last word are lost in the scan)
> 5 VOLTAGES SHOWN ARE FOR A GAME-UP CONDITION.
> 6. "U1","U3" *(illegible)* D"U4" ARE CA3081.
> 7. ✱ INDICATES 'AID' TEST POINT

"CONNECTOR CODE": C - ROUTE TO CABINET CONN; B - ROUTE TO BLACKBOX CONN; P - ROUTE TO PLAYFIELD CONN.

"LAST NUMBER USED": R72, C29, Q23, CR21, VR1; "N/U C9,C10"; "N/U Q20".
