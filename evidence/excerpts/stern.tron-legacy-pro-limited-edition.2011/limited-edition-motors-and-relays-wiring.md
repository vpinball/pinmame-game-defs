# TRON Legacy Limited Edition motors and relays wiring

Source: Tron-Manual.pdf, PDF page 104, handwritten page mark `y13`, TRON PREMIUM, MOTORS & RELAYS WIRING, AUGUST 11, 2011. All four relays are 190-5004-00.

| RELAY ASSEMBLY | RELAY CABLE | COIL, ASSEMBLY SIDE | COIL, HARNESS SIDE | CONTACTS | GOES TO |
| --- | --- | --- | --- | --- | --- |
| Relay Assy 511-6919-00 | 036-5570-06-B9 | BRN, VIO BLK | BRN to +20V, BRN BLU to Q6 | BLK ORG 16VAC, WHT | motor 041-5103-00, Motor and Cable Assy 511-5063-00, `RECOGNIZER` |
| Relay Assy 511-6919-00 | 036-5570-06-B9 | BRN, VIO BLK | BRN to +20V, VIO BLK to Q6 | BLK ORG 16VAC, WHT | motor 041-5103-00, Motor and Cable Assy 511-5063-00, `3-BANK` |
| Disk Dir Relay Assy 511-6919-02 | 036-5570-08-B9 | BRN, VIO BLU | BRN to +20V, VIO BLU to Q3 | BRN WHT from the relay below, BRN drawn to +20V and Q5, WHT BRN, WHT RED | motor 041-5029-04, Motor and Cable Assy 511-5190-00 |
| Spin Disk Relay Assy 511-6919-01 | 036-5570-07-B9 | BRN, BLK BLU | BRN to +20V, BLK BLU to Q30 | BRN GRN drawn to +20V, BRN WHT | the direction relay's BRN WHT |

As drawn, the +20V line and Q5 meet at one point, which would short the driver to its supply. BRN GRN is the wire that the coil table gives to Q5. With Q5 on that wire, the motor stands between +20V and Q5, in series with the contacts of both relays.

The disc motor's terminals have a neon lamp and a .1uF capacitor across them.

The page keeps driver names from the Pro: it prints Q3 for the direction relay, whose VIO BLU wire the Limited Edition's coil table gives to Q22, and Q6 for both motor relays, of which VIO BLK is Q23's wire. It also draws Q6's BRN BLU to the relay of the motor marked RECOGNIZER. The coil table, the ROM's names (`RECOGNIZER MOTOR RELAY` for 23) and the known-working script agree that 6 moves the three-target bank and 23 the Recognizer, so this record follows them.
