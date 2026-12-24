# Jungle Lord — Power, Cabinet and Insert Board Wiring

Schematic Diagrams `16P-503-101`, the retained 28-page scan of an owner's copy. Red and blue handwriting on this copy is the owner's own repair and modification record. It is described where it touches a circuit read here and is never used as factory evidence.

## Power wiring diagram, PDF page 15

- The 6.3 VAC winding (taps 17/19, YEL) enters at 3P9-2 and passes F6, 20A.
- One side leaves unswitched: 3P8-6 WHT-YEL, 3P8-7 WHT, 3P8-8 WHT-YEL, 3P8-9 WHT-YEL.
- The other side, from 3P9-1, passes one contact of relay K1, `SPECIAL RELAY`, **drawn closed**, and leaves on 3P8-1 YEL, 3P8-2 VIO, 3P8-3 YEL and 3P8-4 YEL. Pin 5 is the key.
- These pairs feed four strings: 9P1 (pins 1, 2, 4, 5) the insert board; 8J8/8P8 the upper playfield and, through 8P5, the lower playfield; 7P1 (pins 1, 2) the cabinet. All four pass the one K1 contact, so energizing K1 puts out all four.
- K1's coil is on 3P7-1, with RED on 3P7-3. The sheet labels its driver `DRIVER BOARD SOL.11 (Q35)` with wire BRN-ORN. Table 4 of the booklet gives the Special Relay to solenoid 3, Q19, GRY-ORN, and gives 11, Q35, BRN-ORN to 5-Bank #3 Drop Target Reset.
- Flipper supply: 3P3-4 and 3P3-5 to 8P2-23 and 8P2-24, both ORN here, F4 20A. The solenoid sheet, PDF page 27, draws the same two wires BLU (3P3-4 to 8P2-23) and GRY (3P3-5 to 8P2-24). Solenoid supply: 38 V, F2 2.5A slow-blow.

## Cabinet wiring, PDF page 25

- 7SW1 Plumb Bob Tilt, 7SW2 Ball Roll Tilt and 7SW3 Credit Button on 7J1. Coin switches 4, 5 and 6, Slam Tilt 7 and High Score Reset 8 are on the coin door, 7J2/7P2. All are drawn normally open with a series diode.
- Bell 7L15 with its own interrupter contact, capacitor 7C1 and diode 7D15. Coin lockout 7L16. Both are cabinet parts.
- Flipper buttons 7SW72 (right) and 7SW73 (left), each with two contacts: one per flipper of its side.
- The four leads are drawn at 8J3/8P3 pin 3 (BLU-VIO, 7P1-8, right button), 15 (BLK-YEL, 7P1-31, right), 4 (BLU-GRY, 7P1-10, left) and 9 (BLK-BLU, 7P1-30, left). Table 4 and the solenoid sheet have 8P3-34, 33, 32 and 31 for the same wires. The buttons return through ORN-VIO (right, 2P12-1) and ORN-GRY (left, 2P12-2).
- 7SW74 Auto-Up/Manual-Down, 7SW75 Advance, 7SW76 Memory Protect Interlock (drawn closed).
- Three coin-door illumination bulbs on 7P2-1 and 7P2-2, fed through 7P1-1 and 7P1-2.
- This sheet draws the illumination supply at 3J8/3P8 as follows: 6.3 VAC from pins 4 (YEL) and 9 (WHT-YEL) of the power connector enters at pins 2 and 5; 3P8-6 (YEL) and 3P8-3 (WHT-YEL) are joined to pins 5 and 2; a bulb marked `UPPER PLAYFIELD` stands between them; 3J8-3 goes to 7P1-1 and 3J8-6 to 7P1-2. The power sheet has other pins and calls 3P8-5 the key.
- 49 and 50 are drawn as the cabinet's magnet buttons. Handwriting beside them records an owner's change.

## Insert board, PDF page 20

- The backbox bulbs are on 6.3 VAC, 9P1 pins 1 and 4 against pins 5 and 2.
- The controlled backbox lamps are column 1 on 9P1-7 and rows 1-7 on 9P1-8 to 9P1-14: lamps 1 to 7. 9B1, Same Player Shoots Again, is drawn as two bulbs; the others as one each.
