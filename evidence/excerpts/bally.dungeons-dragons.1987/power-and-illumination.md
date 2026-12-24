# Dungeons & Dragons - power distribution and general illumination

Preliminary manual PDF page 46 (printed 2-5), BACKBOX M051-00H06-A006 sheet 1 of 3, POWER DISTRIBUTION.

- PJ1 TO PLAYFIELD: 1 N/U; 2 wire 10 "0A FEATURE LITES"; 3 N/U; 4 N/U; 5 wire 31 N/U; 6 wire 31 N/U; 7 wire 60 "SOL.BUSS+43V.D.C."; 8 N/U; 9 wire 43 "GEN. ILL. BUS *"; 10 N/U; 11 wire 43 "GEN. ILL. BUS *"; 12 wire 80 "0B FEATURE LITES". "* = 32 GI LAMPS".
- PJ2 TO CABINET: 1 wire 60 N/U; 2 wire 43 POWER LINE GND.; 3 wire 80 14VDC (+5V UNREG); 4 wire 41 GEN.ILL. RETURN; 5 wire 70 FLIPPER SW. RETURN; 6 wire 36 GEN.ILL. BUSS.
- PJ4 WITHIN BACKBOX: 1 N/U; 2 N/U; 3 wire 10 GEN. ILL. BUS; 4 wire 50 G.I. RETURN+SJ1-15; 5 wire 43 N/U; 6 wire 40 SJ1-6,D1J1-22,D2J1-22; 7 wire 28 D1J1-12,D2J1-12; 8 wire 80 N/U; 9 wire 10 D1J1-23,D2J1-23.
- Transformer: 120V winding to "34W LIGHT BULB BACK BOX ILLUMINATION"; 6.4V winding (YEL pin 12, YEL-BLK pin 8 of J5) for the general illumination; 48V CT winding to PHASE C (BLK-RED) and PHASE D (BLK-BLU) "FOR PLAYFIELD AND BACKBOX BRIGHT LIGHTS", its centre tap GRN-YEL to PJ6-1, which the power module (page 52) ties to ground. Playfield sheet 3 (page 45) draws a 1N4004 in series with every bright light.
- FUSE BOARD outputs J2, as this sheet prints them: 1 48 BRT FLASH LEFT; 2 48 BRT LEFT SLING; 3 81 BRT RIGHT SLING; 4 81 BRT FLASH RIGHT; 6 93 BRT SWORD; 7 86 BRT MIDDLE SKILL; 8 86 BRT EXTRA BALL; 9 84 BRT DROP TARGET; 10 84 BRT BOTTOM SKILL; 11 97 BRT SHIELD; 12 97 BRT TOP SKILL; 13 83 BRT CENTER; 14 83 BRT DUST; 15 87 BRT DRAGON 2; 16 57 BRT DRAGON 3; 17 93 BRT DRAGON 1. Playfield sheet 3 prints 11 and 12, and 13 and 14, the other way round, and the fuse board drawing on operating manual PDF page 86 agrees with sheet 3.

Preliminary manual PDF page 42 (printed 2-1), cabinet diagram: "GEN ILL BUSS(5.9 VAC)", two COIN DOOR LIGHTS between PJ2-6 wire 38 and PJ2-4 wire 41. The two sheets print the PJ2-6 wire as 38 and 36.

Preliminary manual PDF page 52, POWER MODULE A084-91785-D000: the playfield illumination leaves J1-9 and J1-11 behind fuse FU7 (15A) with its returns on J1-5 and J1-6 (the pins the power distribution sheet marks N/U); the backbox illumination leaves J4-2 and J4-3 behind FU6 (15A); the cabinet lights leave J2-6. No relay or transistor stands in these lines.
