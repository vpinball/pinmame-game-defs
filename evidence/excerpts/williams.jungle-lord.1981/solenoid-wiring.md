# Jungle Lord — Solenoid Wiring Sheet

Schematic Diagrams `16P-503-101`, the retained 28-page scan of an owner's copy, PDF page 27. Red and blue handwriting on this copy is the owner's own repair and modification record. It is described where it touches a circuit read here and is never used as factory evidence.

- Coils follow Table 4 of the instruction booklet: same functions, wire colors, driver transistors and 8P3 pins. Solenoid 3 ends at 8P3-3, `N/C`; 15 and 16 are not on this sheet.
- Designators: the coil on the solenoid 14 line (Q41, BRN-BLU, 8P3-14) is lettered `8L15`, `5-BANK# DROP TARGET RELEASE`. The ball ramp thrower carries no designator. 8L13 is lettered `5-BANK#5 (BOT.)`. Diode numbers `8D146` and `8D152` each appear twice.
- Solenoid 20, Mini-Ball Kicker, is drawn from 2J12 pin 5 with Q8. Table 4 prints 2P12-6. The Driver Board Logic Diagram, sheet 2 (PDF page 12), draws Q8, `SWITCH TRIGGERED SOLENOID 4 DRIVE`, on 2J12-6.
- Special switches: each of the three (8SW65, 8SW66 and 8SW67 for solenoids 17, 18 and 19) is drawn as **two parallel contacts**, normally open, with a 22 uF capacitor and 100 ohm resistor across them.
- Their returns are drawn at 8P6/8J6 pin 10 (solenoid 17, ORN-BRN) and pin 11 (solenoid 18, ORN-RED). Table 4 prints 8P6-5 and 8P6-6. Pin 11 is also drawn for the solenoid 17 coil.
- Lower flipper coils are drawn at 8P6/8J6 pin 13 (right, BLU-VIO) and pin 12 (left, BLU-GRY). Table 4 prints 8P6-3 and 8P6-4. Pin 12 is also drawn for the solenoid 18 coil.
- Magnets: relay 8L21 switches the left magnet 8L29 through fuse 8F2 (8A); relay 8L22 switches the right magnet 8L28 through fuse 8F1 (8A).

## Flippers

Four tapped coils: 8L24 bottom left, 8L25 bottom right, 8L26 upper left, 8L27 upper right.

- Each cabinet button has two contacts. One grounds the bottom coil of its side and the other the upper coil, through the flipper relay Z1 on the driver board.
- Only the two bottom coils connect to the supply, at 8P5/8J5-23 (left) and -24 (right).
- The far end of each upper coil goes to the **tap** of the bottom coil on its side, through 8P5/8J5-22 (ORN, left) and -21 (BRN, right).
- The bottom flipper's contact joins that tap to the switched end of its coil. While it is closed, the button holds both ends of the upper coil at ground. When it opens, the upper coil is fed through the winding of the bottom coil.
- Each upper coil has a contact of its own across the same part of its winding.
