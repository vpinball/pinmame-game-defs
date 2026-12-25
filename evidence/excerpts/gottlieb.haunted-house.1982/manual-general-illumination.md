# Haunted House: general illumination, PDF 43 / printed 39

Source manual SHA-256 `168a1bc2e2198b03154835d45471eb5b3910f1619930c5c3fd48f9b86ad8c21f`. Sheet E-21597, "PLAYFIELDS, SOLENOIDS AND ILLUMINATION, SYSTEM 80, GAME #669", heading `PLAYFIELDS "NON-CONTROLLED" SOLENOIDS AND ILLUMINATION`. Printed text and wire numbers are literal.

| String | Feed | Return | Relay contacts between the source and the bulbs | Bulbs drawn |
|---|---|---|---|---|
| UPSTAIRS PLAYFIELD ILLUMINATION | A9P6/A9J6-2 `788` and A9P5/A9J5-9 `788` | A9P6/A9J6-1 `000` and A9P5/A9J5-8 `000` | T normally closed, then U normally closed | three on each connector, line continues dashed |
| MAIN PLAYFIELD ILLUMINATION | on the same line as the two upstairs feeds, no wire number printed | the `000` line | T normally closed, then U normally closed | three, line continues dashed |
| LOWER PLAYFIELD ILLUMINATION | A9P2/A9J2-12 `555` | A9P2/A9J2-11 `000` | T normally closed, then U normally open | three, line continues dashed |
| LOWER PLAYFIELD ILLUMINATION, `#313 (8)` | `888` | ground bus | from `388` (`+24V DC SWITCHED`) through U normally open | three, line continues dashed; the count `(8)` is printed |

- A12P8-1 `000` is `6.3V AC RETURN`; A12P8-2 `066` is `6.3V AC SOURCE`. Behind the normally closed T contact the wire is `266`, and it feeds both U contacts.
- `388` lies behind the normally open Q contact and the normally closed T contact in the +24 V supply (A12P8-3 `222`, then `855`).
- Number of bulbs: printed only for the #313 string. Note 3 of printed 38 makes the others #44.

Kicking rubbers on the same sheet: the main playfield has two contacts named `KICKING RUBBER SW.` in parallel on one `KICKING COIL`; the lower playfield also has two `KICKING RUBBER SW.` contacts in parallel on one `KICKING COIL`.
