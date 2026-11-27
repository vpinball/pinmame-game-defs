# Stern Shrek (2008) — assemblies, parts, wiring and test text (manual transcription)

Status: **transcribed from the rendered factory pages; not independently reviewed.** Literal extracts; no source-authority, polarity or spatial decision.

## Source and transcription envelope

| Field | Value |
| --- | --- |
| Source | *Shrek Pinball Service Game Manual*, Stern Pinball, Inc., February 2008, v1.0+ (downloaded 2026-11-27 from `https://wp.sternpinball.com/wp-content/uploads/2018/11/Shrek_Manual.pdf`) |
| PDF SHA-256 | `7674b1b3f61673cb43a9020bc4bac642d46e38796e40ade552622d16a6fcf81a` |
| Locator | PDF pages **3**, **29-30**, **41**, **44**, **68-75**, **90-91**, **95-118** (printed Section 4, Chapter 2, pages 71-94; PDF page = printed page + 24 in the Blue Pages), **121**, **126**, **133-135**, **159-163**, **166-168** (printed Section 5, Chapter 4, pages 109-111, 135-139, 142-144). The flipper assemblies (PDF 92-94), the G.I. page (123), the 3-flipper page (127) and the mini-playfield lamp PCB (164-165) are in the sibling files `manual-gi-and-flippers.md` and `manual-mini-playfield-led-board.md`. |
| Method | Visual transcription of 300 dpi renders of the cited pages. Item tables are transcribed where a row names an electrical device (coil, switch, opto, lamp/socket, motor, magnet, PCB) or states the mechanism's function; fastener, spring, bracket, rubber, decal and plastic rows are left out unless quoted. |
| Not transcribed | The Spanish card back (PDF page 30); the power-transformer jumper diagrams (PDF page 129) and the cabinet and coin-door wiring (PDF pages 130-131), whose dedicated-switch connector blocks are transcribed in `manual-switch-matrix.md`; backbox and cabinet parts rows without a switch, lamp or coil device (PDF pages 68-71). PDF pages 124-125 and the coil chart are covered by `manual-switch-matrix.md`, `manual-lamp-matrix.md` and `manual-coil-chart.md`; PDF page 121 is repeated here only as the coil and flash-lamp labels needed to read the assembly pages. |

## Set-up, fuse chart and instruction card (PDF pages 3, 29 and 30)

### PDF page 3 (printed "DR. 1", Find-It-In-Front: Dr. Pinball)

- Left illustration caption: "For Proper Operation of this Pinball Game, < 4 > Pinballs must be installed in the 4-Ball Trough!" with the drawing note "To install pinballs, roll into the ball trough from above the playfield."
- Right illustration caption: "THIS GAME ▲ INSTALL 1 MINI-PINBALL ON THE UPPER MINI-PLAYFIELD."
- "QUICK REFERENCE FUSE CHART" header: "3/4A S.B. 200-5000-17 | 3A S.B. 200-5000-08 | 4A S.B. 200-5000-06 | 5A S.B. 200-5000-01 | 7A S.B. 200-5000-03 | 8A S.B. 200-5000-05". Footer: "Stern Pinball®, Inc. ©2006" and "820-6384-00 Rev. A".

BACKBOX FUSES, "I/O POWER DRIVER BOARD with RED LED STATUS INDICATORS (if any RED LED is OFF, check the fuse)":

| Fuse | Rating | Voltage | Function | Printed bracket |
| --- | --- | --- | --- | --- |
| F1 | 5A S.B. | 5.7VAC | G.I. Lamps | [BROWN-WHITE⇄WHT-BRN] |
| F2 | 5A S.B. | 5.7VAC | G.I. Lamps | [YELLOW⇄WHITE-YEL Circuit] |
| F3 | 5A S.B. | 5.7VAC | G.I. Lamps | [GREEN⇄WHITE-GRN Circuit] |
| F4 | 5A S.B. | 5.7VAC | G.I. Lamps | [VIOLET⇄WHITE-VIO Circuit] |
| F5 | 7A S.B. | 50VDC | Coils / Flippers | [48VAC feed to BRDG 1] |
| F6 | 3A S.B. | 24VAC | Motor or Special Application | — (printed blank) |
| F7 | 4A S.B. | 50VDC | Magnet(s) or Special Application | — (printed blank) |
| F8 | 3A S.B. | 50VDC | Coils | — (printed blank) |
| F9 | 8A S.B. | 18VDC | Control Lamps | [13VAC feed to BRDG 4] |
| F10 | 5A S.B. | 20VDC | Coils / Flashers | [16VAC feed to BRDG 2] |
| F11 | 4A S.B. | 5VDC | Logic Power | [8VAC feed to BRDG 5] |
| F12 | 5A S.B. | 12VDC | Audio | [19VAC feed to BRDG 3] |
| F13 | 5A S.B. | 12VDC | Audio | [19VAC feed to BRDG 3] |

"DISPLAY POWER SUPPLY BOARD": F1, 3/4A S.B., 90VDC, High Voltage Dot Display Board.

"CABINET FUSES, POWER (SERVICE OUTLET) BOX (Access through Coin Door inside cabinet, front bottom.)": 8A S.B. "110-120V Main Line US / Canada / Japan"; 5A S.B. "220-240V Main Line International".

"PLAYFIELD FUSES, FLIPPER OR SPECIAL APPLICATION (Coil Fuses are located under the playfield near assembly.)": "3A S.B. 50VDC R. Flipper [BLU-YEL⇄RED-YEL]"; "3A S.B. 50VDC L. Flipper [GRY-YEL⇄RED-YEL]"; "3A S.B. 50VDC Additional Flipper Coil, if used."; "3A S.B. 50VDC Spcl. Application Coil, if used."; "For location & more details on fuses, see Sec. 5, Chp. 2."

Photo captions: "Inside Coin Door"; "Playfield Power Interlock Switch"; "4-Button Switch Set: For operational usage, see Sec. 3, Chapter 1, Service Menu Introduction."; "Service Outlet (on Power Box), if equiped."; "On/Off Switch (Under Cabinet)"; "US / Canada / Japan : 8 Amp 250v Slo-Blo Fuse"; "International : 8 Amp 250v Slo-Blo Fuse"; "Transformer on Cabinet Bottom".

### PDF pages 29 and 30 (printed Section 2, Chapter 1, pages 5 and 6, "Game Operation & Features")

PDF page 29 is generic operating text (starting a game, team play, tournament play, features, replay, game endings, match, initials). Sentences with device content, verbatim: "Closure of the Plumb Bob Tilt Switch according to the number of tilts set, Standard Adj. 22, Tilt Warnings (Default = 2) or prolonged closure, will end the current Ball-In-Play. Closure of the Slam Tilt Switch on the Coin Door ends the current game(s)." and "When in video mode, the ball-in-play is "held" (usually in a Scoop, Eject Saucer or lock of some sort)." Starting a game: "...a ball is served to the Shooter Lane." The page names no shot of this game.

PDF page 30 (printed page 6) carries the Instruction Card ("Below is a COPY of the Game Instruction Card (SPI Number: 755-51A5-12-Y English Front / Spanish Back)"). English front, verbatim:

"To Play Donkey's Mini-Pinball, spell P-I-N-B-A-L-L by hitting the Captive Balls. After spelling P-I-N-B-A-L-L, shoot Shrek's Swamp Scoop to start "Donkey Pinball" on the mini-playfield."

"Donkey Pinball  The name of each character is spelled out in lights on the mini-playfield. Each mini-playfield shot adds a 'letter' to a character's name. Spell out each character's name to light their face on the playfield. Get all the character faces to start Donkey Multiball."

"Multiball  Hit the 4-Bank Drop Targets to advance to Multiball."

"Castle Guard  Shoot the Puss In Boots Target (upper left) to lower the Castle Guard Target and advance the Castle Guard Award. Collect all 5 Castle Guard Awards to start Repay Your Debt."

"Pinocchio 1-Bank Drop Target  Hit the Pinocchio 1-Bank Drop Target to raise the Ball Saver Post and make Pinocchio lie!"

"Extra Ball  Shoot the Left Ramp multiple times to light the Extra Ball Shot."

"Hint: Shoot the Spinner Target (right orbit) to light Shrek's Swamp."

Footer: "Shrek®, Ears and Shrek "S" TM & © 2008 DreamWorks L.L.C., Shrek Evergreen TM & ©2008 DreamWorks Animation L.L.C. Stern Pinball, Inc. All Rights Reserved." and "755-51A5-12-Y English". The Spanish back of the card (printed upside down on the page) is not transcribed.

## Donkey Motor Test and Ball Trough Test (PDF page 41, printed Section 3, Chapter 2, page 17)

- "Donkey Motor (Shrek) Test: To initiate, from the DIAGNOSTICS MENU, select the " 'S' " Icon. Ensure the Power Interlock Switch is pulled out when testing with the Coin Door open. This Menu is provided to allow the technician a simple method of properly testing the Donkey Stepper Motor & Controller PCB Drive (Coil #20) which will not appear in the normal SINGLE COIL TEST MENU or CYCLING COIL TEST MENU (as described on Page 15)."
- Display screens: "DONKEY MOTOR TEST / PRESS 'SELECT' TO ACTIVATE / PRESS 'BACK' TO EXIT" and "DONKEY MOTOR TEST / PRESS 'SELECT' TO CANCEL / PRESS 'BACK' TO EXIT".
- "If the Donkey character came out of alignment (doesn't turn towards the Donkey Mini-Pinball Machine when this feature is activated), this test will align the Donkey in the correct position. First ensure the character is not loose and the Set Screw is correctly in place to secure the Character Platform onto the motor shaft adaptor. The Set Screw should tighten up against the " flat " of the Adaptor on the Motor Shaft (see Section 4, Chapter 2, Item 4, Donkey & Motor Assembly, on Page 87)."
- "To activate the Stepper Motor Controller PCB (Coil #20), from the DONKEY MOTOR TEST MENU, press the BLACK [ SELECT ] Button and let it run a few times. It will pulse the Stepper Motor enough to adjust even the most extreme out-of-alignment scenario; so no matter where the Set Screw is at, it will stop against the raised portion of the Motor Mounting Bracket. Then the Stepper Motor Controller PCB will pulse the Stepper Motor in the opposite direction to align the donkey properly."
- "View the Coils Detailed Chart Table on Page DR. ❸ (Find-It-In-Front) or Section 5, Pages 96-97 & 142, for more technical information on the Coil Drive (wire colors) & the Stepper Controller PCB (520-5261-00)."
- Drawing labels: "Set Screw", "Character Platform", "'raised portion' (stop)", "Motor Mounting Bracket".
- "Ball Trough Test: To initiate, from the DIAGNOSTICS MENU, select the "CLR" Icon. Ensure the Power Interlock Switch is pulled out if testing with the Coin Door open. ... Upon entering Ball Trough Test, you will notice that four switches are already indicated as closed. In the example, the 4-Ball Trough Switches #18, #19, #20 & #21 are shown closed (pinballs at rest in the ball trough). To return to the DIAGNOSTICS MENU, press the Green [ BACK ] Button."
- "Press the Black [ SELECT ] Button to eject the ball in the first position Switch #21 (VUK OPTO Trough #1 (R)). Simultaneously, the Dot Matrix Display and the playfield will eject the ball to the Trough Up-Kicker, eject from the Trough Up-Kicker into the Shooter Lane, momentarily closing Switch #23 (Shooter Lane), and is ejected onto the playfield where the technician can easily retrieve the pinball or allow the ball(s) to re-enter the trough to continue Ball Trough Test. The Dot Matrix Display indicates Switch #18 (4-Ball Trough #4 (L)) as open as the remaining three (3) pinballs shift over one (1) position to the right. If the technician allows the ejected pinball to reenter the ball trough, the Dot Matrix Display will indicate Switch #18 as closed. REMINDER: Switch #22 is the stacking OPTO switch; If more than five (5) pinballs are used, the additional switches will be noted. In this game, four (4) pinballs are used and required for proper operation."
- Trough Test screen drawing labels: "TROUGH TEST", boxes 18, 19, 20, 21 in the trough row, 22 above the right end, 23 in the shooter lane. "CAUTION! Continuous use off the above test may overheat the Trough Up-Kicker Coil."

## Ticket Dispenser Test (PDF page 44, printed Section 3, Chapter 2, page 20)

The upper half of the page is the Dot Matrix Test (not transcribed). The Ticket Dispenser Test text, in full:

- "To initiate, from the DIAGNOSTICS MENU, select the "TIX" Icon. This Menu (Icon) will only appear if Standard Adjustment 56, Ticket Dispenser, is set to YES (Default = NO*). *Note: Some games shipped from the factory with a unique Dip Switch Setting will default to YES). To view and/or change your setting, see Section 3, Chapter 4, GO TO ADJUSTMENTS MENU. Please remember, if you install an optional Ticket Dispenser, and your default setting is "NO," you will have to reset it back to "YES" if a Factory Reset is performed."
- "After selecting this Icon, the Ticket Dispenser Test will start. With the Ticket Dispenser properly installed, manually feed your tickets into the dispenser. The dispenser will activate and pull in the first ticket. Press the Black [ SELECT ] Button (which energizes Coil #35, Aux 3: Switched Ground) to advance a ticket. Feeding your Tickets into the dispenser works because Coil #33, Aux 1: Ticket Advance (Enable) is always 'energized'. With a Ticket Meter installed, as one Ticket Passes through the Ticket Dispenser, one 'click' is fired to the Meter (Coil #34, Aux 2: Ticket Meter) for each ticket passing through. Dedicated Switch D-19, Ticket Notch, will also be indicated on-screen (in combination with a audible sound) as "closing" as the notch between the tickets passes through. In this test you can clear ticket jams and check and/or clear tickets in Escrow, if necessary. To return to the DIAGNOSTICS MENU, press the Green [ BACK ] Button."
- Icon label: "TIX". Footer: "Section 3, Chapter 2 / Page 20".

## Cabinet, playfield and backbox parts (PDF pages 67-75, printed Section 4, Chapter 1, pages 43-51)

Backbox parts (PDF page 68, printed page 44): "I/O Power Driver PCB [S.A.M. Sys.]" 520-5249-00 (item 6); "CPU/Sound PCB [S.A.M. System]" 520-5246-00 (item 7); "Display Power Supply PCB" 520-5138-00 (item 3). PDF page 69 (printed page 45): "128 X 32 Dot Matrix Display PCB" 520-5052-00 (item 34). Other backbox rows (fluorescent light, speaker panel, ribbon cables, USB memory stick, clamps) carry no switch, coil or lamp device of the game and are not transcribed.

Cabinet parts and switches (PDF page 70, printed page 46):
- Item 3S "Start Button (Green Round) with Sw. + Lamp" 500-6388-44-TL; item 4T "Tournament Button (Yellow Sq.), w/Sw. + Lmp." 500-6587-06-TL. "Item 3S & 4T includes the Switch & Lamp (No Wiring; desolder old wiring when required). Switch or Bulb replacement: ↻ TWIST ↻ LOCK (-TL) >> not snap-in <<  Assembly Parts Included: Microswitch (180-5174-00); #555 Wedge Base Clear Bulb (165-5002-00); If 4T is not desired, use optional Button Plug Black (500-6566-00). Requires 3-Lug Terminal Strip (055-5204-03) and Diodes, 1N4004 (112-5003-00) inside cabinet under button(s) for Lamp Operation (Diode for Switch, located on Switch.)"
- Item 5 "Flipper Button (Yellow) Assembly (No Switch)" quantity 2, 500-5026-36; "Pal Nut inside cabinet secured by".
- Item 6S "Flipper Switch Single Assembly" quantity printed "0" (red), 500-6889-01; "Assembly Parts Included: Flipper Switch Stack Single (Paliney Contact) (180-5160-01) and Capacitor - Ceramic .05 Mfd 25 volt (130-5001-00)". Item 6D "Flipper Switch Double Assembly" quantity printed "2" (blue), 500-6890-01; "Flipper Switch Stack Double (Paliney Contact) (180-5164-01) and Capacitor - Ceramic .05 Mfd 25 volt (130-5001-00)".
- Item 16 "Ball Shooter (Plunger) Assembly" 500-6146-00-04. Item 10 "Front Molding (Green) < NO BUTTON HOLE >" 500-6882-02-03.

Cabinet continued (PDF page 71, printed page 47):
- Item 19 "Coin Door Switch (USA) (Happ)" quantity 2, 180-5024-01 (ALT. SW.: 19C "Coin Door Switch (USA) (Coin Control) (180-5024-00)"; 19J "Coin Door Switch ( ¥ Japan) (180-5091-00)").
- Item 20 "4-Button Bracket (for Service Menu Buttons)" 535-6860-04: "20B: Push-Button Service Switch (Black) (180-5192-00); 20R: Push-Button Service Switch (Red) (Qty. 2) (180-5192-02); 20G: Push-Button Service Switch (Green) (180-5192-04)".
- Item 21 "Power Interlock-Memory Protect Switch Asm." 500-5808-05: "Mounting Bracket (535-9794-00), Power Interlock (Playfield) Switch (180-5136-00)".
- Item 25 "Plumb Bob Tilt Switch Indivual Parts Only": 25B bracket 535-5221-00; 25C contact wire form 535-7563-01; 25H hanger wire 535-5319-02; 25W plumb bob weight 535-5029-00.
- Item 27 "Transformer 5.7VAC (with Ballast Winding)" 010-5012-01. Item 29 "Speaker 8" ø Round 8010 4Ω" 031-5007-01.
- Item 30 "Power Input Box Assembly" 515-5360-07, containing 30E On/Off Rocker Switch + Bracket Assembly 515-7085-00 and fuses 30K "Fuse 8 Amp 250V Slo-Blo (Domestic)" 200-5000-05, 30K Int'l. "Fuse 5 Amp 250V Slo-Blo (International)" 200-5003-00.

Playfield top, miscellaneous parts (PDF page 72, printed page 48): table "Figurines (Modified)" printed beside the playfield drawing, with ordering note "Figurine Euro / RoHS compliance replace -01 with -03": "S Shrek 880-5099-00-01; D Donkey 880-5099-01-01; F Fiona 880-5099-02-01; G Gingy 880-5099-03-01; P P.I.Boots 880-5099-04-01; M Mirror 880-5099-05". "For how (S), (G), (P), (F), (D) & (M) are secured, see the Blue Pages, Section 4, Chapter 2, Pages 85-88." Item 4 "Bumper [Pop] Cap (Multi-Colors)" quantity 2, 550-5057-XX ("-04 Green; -06 Yellow"; the playfield drawing shows one green and one yellow cap; a third bumper position is not drawn on this page). Item 5 "Light Cover w/ tabs (Multi-Colors)" quantity 5, 550-5031-XX ("-01 (Clear); -06 (Yellow); -11 (Fluor. Green)"). Item 6 "Light Reflector (Silver)" 545-5409-01, quantity "4/2", with "#555 Wedge Base Bulb (165-5002-00) (Qty. 1/per); Wedge Base Socket (Laydown) (077-5026-01) (Qty. 1/per)". Item 8 "Pinball (Steel) 1-1/16" ø" quantity 8, 260-5000-00; drawing text: "2 Movable Captive Balls and 2 Stationary Captive Balls", "Qty. 4". Item 11 "Bracket, Plate (Newton Ball)" 535-9523-00 and "Wire Form (Newton Ball Retention)" 535-9522-00, quantity 2 each. Item 12 "Bracket, Gate with Spring Flap Asm." 515-7436-00 and "Wire Form (for above Gate Bracket)" 535-9683-00. Item 13 "Bracket, Ramp Mounting" 515-6508-00. Item 18 "Bracket, Support (for Mini-Pinball)" 535-9975-00, "See Page 89". Note: "For Mini-Playfield (500-7018-00-A5) Parts/Assemblies, see the end of the Blue Pages (Sec. 4, Chp. 2)."

Playfield bottom, miscellaneous parts (PDF page 73, printed page 49): item 2 "Diode Terminal Strip 2-Lug (810) Isolated" quantity 3, 055-5203-00; item 3 "Diode Terminal Strip 3-Lug (813) Isolated" quantity 1, 055-5204-03; item 4 "Diode Terminal Strip 5-Lug (813) Isolated" quantity 0, 055-5204-05; "Note: 1N4004 Diodes (112-5003-00) are used in all Diode applications. 1N4001 Diodes can be used for Switches and/or Lamps." Item 5 "PCB, Stepper Motor Controller" 511-5045-00: "For more details on Item 4, see Sec. 5, Chapter 4, Printed Circuit Boards, Pages 144." Item 6 "3A 250v Slo-Blo Fuse" quantity 3, 200-5000-08, and "Fuse Clip Holder (Socket)" quantity 3, 205-5000-01. Item 7 "Terminal Strip/Fuse Decals A-D" 820-6221-A5, "For Decal Descriptions & Locations, see Playfield Terminal Strips, Fuses & Misc. Wiring Descriptions & Locations, Section 5, Chapter 2, Playfield Wiring." Item 12 "Tie Post (White Nylon)" quantity 7, 545-5253-01. "Deluxe Kit ... THIS GAME KIT INCLUDES (3) FLIPPER REBUILD KITS."

Playfield top switches (PDF page 74, printed page 50; item letters with switch matrix numbers):

| Item | Printed description | Qty | SPI part | Printed note |
| --- | --- | ---: | --- | --- |
| A-33 | Exit Gate Assembly | 1 | Ind. Parts Only | "Individual Parts Only: Switch (180-5087-00), Switch Gate Bracket (535-6303-03), Wire Form on Bracket (535-6304-03), Switch Body Protect Plate (535-6539-00), Diode 1N4004 (112-5003-00) and #2-56 X 1/2" Uns. Serr. HWH #4 Head TR3 Black (Qty. 2) (237-5937-02)"; "Also see Section 4, Chapter 2, (Blue Pages): Left Ramp Assembly, see T.O.C., Page 65." |
| (A-33) | Switch (for Playfield Wire Gates) | 1 | 180-5087-00 | — (printed blank) |
| B-39 | Spinner & Switch Assembly | 1 | Ind. Parts Only | "Individual Parts Only: Switch (1-1/4" Actuator Blade) (180-5010-04), Spinner Mounting Bracket (535-8684-01), Spinner Target Sub-Assembly (515-7088-00) and Lexan Decals (reference only) (Kit: 802-5001-A5)" |
| (B-39) | Switch (1-1/4" Actuator Blade) | 1 | 180-5010-04 | — (printed blank) |
| C-35 | Switch (Roller Actuator, Lite-Force) | 1 | 180-5119-02 | "Associated Parts Not Included: Switch Body Protect Plate (535-6539-00) and Diode 1N4004 (Qty. 1/per) (112-5003-00)"; "Also see Section 4, Chapter 2, (Blue Pages): Latch Gate Assembly, see T.O.C., Page 65." |
| D-48 | Switch (Happ #95-1128-00) | 1 | 180-5183-00 | "Requires: Switch Body Protect Plate (535-6539-00), Diode 1N4004 (112-5003-00) and #2-56 X 1/2" Uns. Serr. HWH #4 Head TR3 Black Oxide (Qty. 2) (237-5937-02) and #2-56 Hex Nut (240-5301-00)"; "Also see Sec. 4, Chp. 2, (Blue Pages): Flat Ramp Asm. (Sneak Lanes), see T.O.C., Page 65." |

Playfield bottom switches (PDF page 75, printed page 51; "Switch Matrix Numbers" quoted as printed):

| Item | Printed description | Qty | SPI part | Printed matrix / other notes |
| --- | --- | ---: | --- | --- |
| E-# | Sw., Roll-Over Standard Force (Left Mnt. Style) | 3 | 500-6227-01 | "Switch Matrix Numbers 6 & 28 & 29." |
| F-# | Sw., Roll-Over Std. Force (Right Mount Style) | 5 | 500-6227-02 | "Switch Matrix Numbers 7, 24, 25, 40 & 57." |
| G-# | Switch & Target Riveted Asm. 1"² (White) | 7 | 515-5162-08 | "Asm. Parts Included: Stack Switch (180-5133-00) and 1" Sq. Target White (545-5470-08)"; "Switch Matrix Numbers 3, 4, 5, 10, 41, 42 & 43." |
| H-8 | Switch & Target Riveted Asm. 1/2" (Green) | 1 | 515-5967-04 | "Stack Sw. (180-5132-00) and 1/2" Narr.Target Green (545-5210-04)" |
| i-23 | Switch (for Shooter Lane) | 1 | 180-5157-00 | "Also see Section 4, Chapter 2, (Blue Pages): Shooter Lane Switch Assembly, Page 66." |
| J-# | Switch Asm., Stack (Blade) (for Pops) | 3 | 515-6459-09 | "Switch (180-5015-04), Sw. Mounting Bracket (535-7342-00), Spoon Actuator (545-5610-02), Switch Body Protect Plate (535-7344-00), Diode 1N4004 (Qty. 1/per) (112-5003-00)"; "Switch Matrix Numbers 30, 31 & 32" |
| K-# | Switch (Roller Actuator, Lite-Force) | 3 | 180-5119-02 | "Also see Section 4, Chapter 2, (Blue Pages): 4-Ball Trough Assembly, Page 67."; "Switch Matrix Numbers 18, 19 & 20" |
| L-# | Switch (End-of-Stroke), Stack (Blade) | 2 | 180-5149-00 | "Also see Section 4, Chapter 2, (Blue Pages): ... Flipper Assemblies, Pages 68-69. Dedicated Switch Numbers D10 & D12" |
| M-# | Switch, Stack (Blade) | 4 | 180-5054-00 | "Diode 1N4004 (Qty. 1 for every 2 connected together) (112-5003-00)"; "Slingshot Assemblies (Qty. 2/per), Page 72."; "Switch Matrix Numbers 26 & 27 (Dual Switches = Slingshots)" |
| N-64 | Switch (Sim. Roller Actuator) VUKs | 1 | 180-5209-00 | "Vertical Up-Kicker Assembly, Page 75." |
| O-13 | Switch (Happ #95-1128-00) | 1 | 180-5189-00 | "TV Eject (Scoop) Assembly, Page 74." |
| P-49 | Switch | 1 | 180-5189-00 | "Brian Beer Can Assembly, Page 86." |
| Q-# | Switch (1-1/4" Actuator Blade) | 2 | 180-5010-04 | "Up/Down Post Assembly, Page 73."; "Switch Matrix Number 1 & 2" |
| R-21 | Dual OPTO TRANS PC Board Asm. | 1 | 515-0173-00 | "Dual OPTO Trans. PCB (Qty. 1) (520-5173-00), OPTO PCB Tube Spacer (Brass) (Qty. 3) (530-5308-02) and Rubber Grommet (Qty. 3) (545-5518-00)" |
| S-22 | Dual OPTO REC PCB Assembly | 1 | 515-0174-00 | "Dual OPTO Rec. PCB (Qty. 1) (520-5174-00)"; "Items R-#–S-# are secured by: #6-32 X 5/8" HWH Sw. (Ser.) Zc. (Qty. 3/per)"; "4-Ball Trough Assembly, Page 67, or see Section 5, Chapter 4, (Yellow Pages): Trough Up-Kicker Dual OPTO PCBs, Pages 109-111."; "Switch Matrix Numbers 21 & 22  Switch Note: Both R & S PCBs required per switch." |
| T-9 | PCB, OPTO Interrupter Asm. (1-Bank) | 1 | 520-5252-01 | "Switch Matrix Number 9" |
| U-# | PCB, OPTO Interrupter Asm. (4-Bank) | 1 | 520-5252-04 | "1- & 4-Bank Drop Target Asm., see T.O.C., Page 65, or see Section 5, Chapter 4, (Yellow Pages): OPTO Interrupter PCBs, Pages 138-139."; "Switch Matrix Numbers 44, 45, 46 & 47" |

Rows O-13 and P-49 are transcribed as printed: their assembly references ("TV Eject (Scoop) Assembly", "Brian Beer Can Assembly") name another Stern game's assemblies. This manual's own pages for those switches are the Scoop & VUK Assembly (printed page 74) and the Magic Mirror [ Prince Charming ] Assembly (printed page 86).

The legend printed on both pages: "A-#" means item number A with the switch's "Switch Matrix Number" (for example A-33). The pictured item-letter tags on the playfield drawing of PDF page 75 include K-18, K-19, K-20, J-30, J-31, J-32, G-3, G-4, G-5, G-10, G-41, G-42, G-43, T-9, U-44, U-45, U-46, U-47, S-22, R-21, i-23, L-D10, L-D12, M-26, M-27, E-6, E-28, E-29, F-7, F-24, F-25, F-40, F-57, H-8, N-64, O-13, P-49, D-48, Q-1, Q-2 (reproduced as printed; this is a transcription of the tags, not a location decision).

## Major assemblies, Blue Pages (PDF pages 90-118, printed Section 4, Chapter 2, pages 66-94)

PDF page = printed page + 24 throughout this chapter. Item tables are transcribed only where a row names an electrical device (coil, switch, opto, lamp/socket, motor, PCB) or the mechanism's function; fastener, bracket, spring, rubber and decal rows are left out unless noted.

### Ball Shooter, Autoplunger and Shooter Lane Switch (PDF page 90, printed page 66)

- Titles: "Ball Shooter (Plunger) Assembly, 500-6146-00-04 (Items 1-6)"; "Autoplunger Arm Weld Asm., 500-6091-00 (Items 1-5), Autoplunger Coil Assembly, 500-6092-02-ND (Items 6-9) and Shooter Lane Switch Assembly, 500-6096-00 (Items 10-12)".
- Ball shooter rows: item 1 "Housing (Shooter Assembly)" 535-5067-02; item 2 "Rod Assembly (with Black Knob)" 515-6557-00; item 5 "Comp. Spring (Long) [GREEN, .035" ø]" 266-5001-04; item 6 "Rubber [Plunger] Tip (Black 50 Duro)" 545-5276-00. Ordering note: "Identical to 500-6146-00-07 has Comp. Spring [Orange, .038" ø] (266-5001-07) or 500-6146-00-05 has Comp. Spring [Blue, .031" ø] (266-5001-05)."
- Autoplunger arm rows: "Arm Weld Assembly" 515-6526-00; "Autoplunger Fulcrum" 535-7697-00; "Plunger & Link Assembly" 511-5183-00; "Compression (Return) Spring" 266-5020-00.
- Autoplunger coil rows: "Autoplunger Coil Bracket Assembly" 515-6527-00; "Coil Retainer Bracket" 535-5203-03; item 8 "Coil, 24-940 [ NO DIODE ]" 090-5036-ND with "COIL DOES NOT REQUIRE A DIODE. SEE ↻ COIL NOTE BELOW FOR DETAILS."; "Coil Sleeve" 545-5031-00. The coil drawing is labelled "24-940 Q2 NO DIODE".
- Switch rows: item 10 "Switch (for Shooter Lane)" 180-5157-00 ("Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); "Switch Mounting Bracket" 535-6173-00; "Switch Body Protect Plate" 535-6539-00. The switch drawing is labelled "SW. 23".
- "Coil Note: ↻ NO DIODE ON LUGS. If replacing with a coil of the same gauge and turn & it has a diode on it, remove it before using."

### 4-Ball Trough Assembly (PDF page 91, printed page 67)

- Title: "4-Ball Trough Assembly, 500-6318-14-ND (Items 1-13) and Associated Parts: See Parts Table Below." "Ordering Note: Identical to 500-6318-24 with exceptions, see note below Item 13 (Parts Table)."
- Rows: item 1 "Ball Trough Outhole Mounting Bracket" 515-6580-01; item 4 "Coil, 26-1200 [ NO DIODE ]" 090-5044-ND ("COIL DOES NOT REQUIRE A DIODE. SEE ↻ COIL NOTE BELOW FOR DETAILS."); item 5 "Coil Sleeve (Short) (Formost #10-7077)" 545-5076-01; item 6 "Steel & Nylon Plunger Assembly" 515-7309-01; item 7 "Compression (Return) Spring" 266-5020-00; item 8 "Rubber Bumper (Grommet)" 545-5105-00; item 9 "Micro Switch (Roller Actuator, Lite-Force)" quantity 3, 180-5119-02 ("Item 9 requires: Heat Shrink Tubing 1/8" ø PUI-24 (Qty. 1"/per) (605-5006-00)"; "Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); item 10 "Switch Body Protect Plate" quantity 3 (printed red), 535-6539-00; item 11 "Trough Ball Guide Plate" quantity 0, 535-7801-00; item 12 "Dual OPTO TRANS Board Assembly" 515-0173-00; item 13 "Dual OPTO REC Board Assembly" 515-0174-00 ("Items 12 & 13 are secured by: #6-32 X 1/2" HWH Swg (Ser) Zc (Qty. 3/per)"; "For Individual Items use: Dual OPTO Transmitter Board (Qty. 1) (520-5173-00), Dual OPTO Receiver Board (Qty. 1) (520-5174-00), OPTO PCB Tube Spacer (Brass) (Qty. 3/per) (530-5308-02) and OPTO PCB Rubber Grommet (Qty. 3/per) (545-5518-00)").
- Ordering note under item 13: "If 500-6318-14-ND is unavailable, order the individual part(s) actually required. This assembly is identical to 500-6318-24-ND, -15 or -25 except for the quantity of Items 9 & 10 (Qty. 4/per on 5-Ball Trough) and Item 11, required when a Magnet Mech. is used in the game (this game not required). -ND means no diode on Item 4, Coil, 26-1200."
- Associated parts (not included with the assembly): "Ball Trough Enter / Exit Scoop" 535-7329-01; "* Steel Balls (1-1/16" ø)" quantity 4, 260-5000-00.
- Drawing labels: coil "26-1200 Q1 NO DIODE"; switches "SW. 18", "SW. 19", "SW. 20" on the three micro switches; the OPTO boards are labelled "SW. 22" and "SW. 21" (receiver board silkscreen "520-5174-00 REC", transmitter "520-5173-00 XMIT" partly legible). "Item 12, Dual OPTO TRANS (Transmitter) Board, 515-0173-00, is mounted on the other side of the Trough Assembly, in line with Item 13, Dual OPTO REC (Receiver) Board, 515-0174-00, using same hardware." "For a break-down of parts of Items 12 & 13, Dual OPTO TRANS & REC Boards (515-0173-00 and 515-0174-00), see Section 5, WPT, Page 13." Cable wiring harness "036-5508-04", "3-Pin Connector 045-5007-03", "12-Pin Connector 045-5007-12".

### Bumper Top, Bumper Bottom & Bumper Switch Individual Parts Only (PDF page 95, printed page 71)

- Title: "Bumper Top, Bumper Bottom & Bumper Switch Individual Parts Only (Items 1-18) and Associated Part: See Parts Table Below." Part references: "ASM. REF. 515-6459-01L (Qty. 2), Items 1-7; 515-6459-00 (Qty. 1), Items 3-7"; "ASM. REF. 515-6459-04-ND (Qty. 3), Items 8-15"; "ASM. REF. 515-6459-09 (Qty. 3), Items 16-18".
- Bumper top rows: item 1 "LED Module (WHT) (6.3v) Wedge Base" quantity 2 (printed red), 112-5024-08; item 2 "Wedge Base Socket" quantity 2 (printed red), 077-5206-00; item 3 "Bumper Body" 545-5197-00; item 4 "Ring Assembly" 515-5085-00; item 5 "Bumper Skirt (Switch Actuator)" 545-5607-00; item 6 "Bumper Skirt Compression Spring" 266-5048-00; item 7 "Bumper Base" 545-5195-00.
- Drawing label at the lamp: "LAMPS 61 (BOT.)". Note: "DOTS: The Lamp Diode, 1N4004, is not located on the socket (nor included); it's located on a Terminal Strip under the playfield. See Section 5, Chapter 2, Playfield Terminal Strips.., Page 102, for more details."
- Bumper bottom rows: item 8 "Plunger" 530-5348-00; item 9 "Compression (Return) Spring" 266-5047-00; item 10 "Coil, 26-1200 [ NO DIODE ]" 090-5044-ND ("COIL DOES NOT REQUIRE A DIODE. SEE ↻ COIL NOTE ABOVE FOR DETAILS."); item 11 "Coil Sleeve" 545-5031-00; item 12 "Fiber Yoke" 545-5609-00; item 13 "Metal Yoke" 535-7346-00; item 14 "Metal Yoke Stop" 535-7347-00; item 15 "Coil Bracket Welded Assembly" 515-5939-00 ("Note: This Game Only  Bottom Tab use #6-32 X 7/8" Fin Shank Screw (237-5921-04) (see Item [B / D], Pg. 55 for location)").
- Coil drawing label "26-1200 Q9-Q11 NO DIODE".
- Bumper switch rows: item 16 "Switch Bracket" 535-7342-00; item 17 "Bumper Stack (Blade) Switch Assy." 180-5015-04 ("Included with Item 17: Spoon Switch Actuator (545-5610-02). Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); item 18 "Switch Body Protect Plate" 535-7344-00. Switch drawing labels: "TOP RIGHT BOT." beside "SW. 30 SW. 31 SW. 32".
- Associated part AP-A "Bumper [Pop] Cap (Multi-Colors)" quantity 2, 550-5057-XX ("Replace -XX in the part number with -04 (Green); -06 (Yellow) Location: Page 48").

### Slingshot (Left & Right) Assemblies, 500-5849-02-ND (Qty. 2) (Items 1-9) (PDF page 96, printed page 72)

- Rows: item 3 "Coil, 27-1500 [ NO DIODE ]" 090-5004-ND ("COIL DOES NOT REQUIRE A DIODE. SEE ↻ COIL NOTE BELOW FOR DETAILS."); item 4 "Coil Sleeve" 545-5031-00; item 5 "Plunger & Link Assembly" 515-5338-00; item 7 "Slingshot Stack (Blade) Switch" quantity "2/per", 180-5054-00 ("Only 1 of the 2 Switches has a Diode (1N4004) (112-5003-00). See Note Below on Drawing."); item 8 "Switch Body Protect Plate" quantity "2/per", 535-5045-00; item 9® "Riveted Arm & Tip Assembly" 515-5340-01.
- Ordering note: "If 500-5849-02-ND is unavailable, order the individual part(s) actually required. This assembly is identical to 500-5849-00-ND with the exception of Item 3, which uses a Coil, 23-800 [NO DIODE] (090-5001-ND) instead."
- Drawing labels: coil "27-1500 Left, Q7 Right, Q8 NO DIODE"; "LEFT SW. 26 (Qty. 2)"; "RIGHT SW. 27 (Qty. 2)"; "Diode 1N4004 / Diode on 1 Switch Only". "Switch Diode Wiring Note" (left slingshot): "Cathode Side to Lug of Short Blade (WHT Jumper to 2nd Switch)"; "Anode Side to Middle Lug (TAN-RED)"; "Lug of Long Blade (GRN-RED & WHT Jumper to 2nd Switch)". (Right slingshot): same, with "Anode Side to Middle Lug (TAN-ORG)" and "Lug of Long Blade (GRN-RED & WHT Jumper to 2nd Switch)".

### Up/Down Post (Center Drain) Assembly, 500-7022-00 (Items 1-14) (PDF page 97, printed page 73)

- Heading sentence: "When energized, the Up/Down Post prevents the ball from draining between the lower flippers."
- Rows: item 3 "Coil, 26-1200 [ NO DIODE ]" 090-5044-ND ("COIL DOES NOT REQUIRE A DIODE. SEE ↻ COIL NOTE ABOVE FOR DETAILS."); item 4 "Coil Sleeve (Formost #10-7077)" 545-5076-01; item 5 "Up/Down Post Shaft + Bumper Asm." 511-5001-00 ("For Individual Items use: Up/Down Post Shaft Sub-Asm. (515-7597-00), Retaining Ring, 1/4" ø (270-5002-00) and Bumper (Red Plastic) (550-5029-02)"); item 6 "Plunger Head" 530-5511-00; item 7 "Mini-Coil, Latch & Frame Assembly" 515-7595-00-ND ("For Individual Items use: Coil, 32-1800 [ No Diode ] (090-5031-00-ND), Spring Ramp Lock Up SPR29-12 (265-5024-00), Latch–Armature Assembly (515-7596-00) and Trip Coil Frame (535-6198-00)"); item 10 "Switch, 1-1/4" Actuator" quantity 2, 180-5010-04 ("Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); item 11 "Bracket (Flag), Switch Mounting" 535-9885-00; item 13 "Compression (Relay) Spring" 266-5020-00; item 14 "#10-32 Adj. Spindle Stop w/Rubber Tip" 280-5014-00.
- Drawing labels: coil "26-1200 Q12" (item 3); mini-coil "32-1800 Q4" (item 7); "SW. 1 Actuator Blade Pointing Up"; "SW. 2"; wire labels at the switches "SW. 1 WHT-BRN GRN-BRN" and "SW. 2 WHT-RED GRN-BRN".
- Ordering note: "If 500-7022-00 is unavailable, order the individual part(s) actually required (for cable wiring (036-5523-14-93) to be included with 500-7022-00 Asm., add -93 to Part #)."

### Scoop & Vertical Up-Kicker (VUK) Assembly, 500-7028-00 (Items 1-10) (PDF page 98, printed page 74)

- Heading sentence: "When the ball enters the scoop, the VUK is energized and ejects the ball out."
- Rows: item 1 "Bracket, Scoop Weldment" 515-7599-00; item 3 "Coil, 23-800 [ NO DIODE ]" 090-5001-ND; item 4 "Coil Sleeve (Formost #10-7077)" 545-5076-01; item 5 "Plunger Assembly" 515-5000-02; item 7 "Switch (Scoop), [ Happ #95-1128-00 ]" 180-5183-00 ("Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); item 8 "Switch Body Protect Plate" 535-6539-00; item 9 "Compression (Relay) Spring" 266-5020-00; item 10 "Rubber Bumper (Grommet)" 545-5105-00.
- Drawing labels: coil "23-800 Q13"; switch "SW. 13". "DOTS: The Switch Diode, 1N4004, is not located on either VUK Assembly (nor included); it's located on a Terminal Strip under the playfield near this assembly. See Section 5, Chapter 2, Playfield Terminal Strips.., Page 102, for more details."
- Ordering note: "If 500-7028-00 is unavailable, order the individual part(s) actually required (cable wiring (036-5523-13-93 & 036-5523-12-93) is included with 500-7028-00 Assembly)."

### Eject / Vertical Up-Kicker (VUK) Assembly, 500-6846-01 (Items 1-10) (PDF page 99, printed page 75)

- Heading sentence: "When the ball enters the eject hole, the VUK is energized and ejects the ball out."
- Rows: item 1 "Bracket, Eject VUK Housing" 535-9637-01; item 3 "Coil, 27-1500 [ NO DIODE ]" 090-5004-ND; item 4 "Coil Sleeve (Formost #10-7077)" 545-5076-01; item 5 "Steel & Nylon Plunger Assembly" 515-5941-01; item 7 "Switch, Actuator Simulated Roller" 180-5209-00 ("Switch [Omron 100MA SS01GL1373FT] has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); item 8 "Switch Body Protect Plate" 535-6539-00; item 9 "Compression (Relay) Spring" 266-5020-00; item 10 "Rubber Bumper (Grommet)" 545-5105-00.
- Drawing labels: coil "27-1500 Q5"; switch "SW. 64". "DOTS: The Switch Diode, 1N4004, is not located on either VUK Assembly (nor included); it's located on a Terminal Strip under the playfield near this assembly. See Section 5, Chapter 2, Playfield Terminal Strips.., Page 102, for more details."
- Ordering note: "If 500-6846-01 is unavailable, order the individual part(s) actually required (for cable wiring (036-5523-09-93) to be included with 500-6846-01 Asm., add -93 to Part #)."

### 1-Bank Drop Target Assembly, 500-7029-01 (Items 1-14), exploded views (PDF page 100, printed page 76)

- "Different Views & Parts Table on the next page." Drawing labels: coil "24-940 Q6 NO DIODE"; "SW. 9" on the target/PCB side board (item 6). "Drop Target Note: Item 3, Drop Target (Black Plastic) Rollover with a .468" Depth, 545-6305-00 can be substituted with the previous version with a .318" Depth, 545-6162-00. The latter is depicted in the assembly drawings." Coil note "NO DIODE ON LUGS. If replacing with a coil of the same gauge and turn and it has a diode on it, remove it before using." "Target Height Adjustment Screw: Hold in position using Loctite 243."

### 1-Bank Drop Target Assembly, 500-7029-01 (Items 1-14) Continued (PDF page 101, printed page 77)

- Rows: item 1 "Frame & Pem Weldment, 1-Bank D/T" 515-7604-01; item 3 "Drop Target (Black Plastic) Rollover" 545-6305-00; item 4 "Compression (Short) Spring" 266-5089-00 (hardware order note, printed red: "FRAME PEM —> WASHER —> SPRING —> WASHER —> RETAINING RING —> OPTO PCB —> SCREW"); item 5 "Reset (Long) Spring (Red Dipped)" 265-5003-02; item 6 "PCB, Slotted OPTO X1" 520-5252-01; item 7 "Compression (Return) Spring" 266-5020-00; item 8 "Steel Plunger with End Cap" 530-5757-00; item 9 "Bracket, Target Lift (1-Bank)" 535-9760-01A ("TARGET HEIGHT ADJUSTMENT" printed red); item 10 "Coil Mounting Bracket [1-Bank Style]" 535-9777-01; item 12 "Coil, 24-940 [ NO DIODE ]" 090-5036-ND ("COIL DOES NOT REQUIRE A DIODE. SEE ↻ COIL NOTE ABOVE FOR DETAILS."); item 13 "Coil Sleeve (Formost #10-7077)" 545-5076-01; item 14 "Bracket, Plunger Stop" 535-9959-00.
- Associated part AP-A "Kit: Decals (incl. -26 Drop Target)" 802-5000-A5 ("Individual Decals (820-6412-XX) are not available individually, ordering of kit is required."). Drawing note: "AP-A Decals correspond to Lamp Matrix." Drawing labels: coil "24-940 Q6 NO DIODE"; "SW. 9". "ADD PTFE GREASE TO ALL CONTACT AREAS AROUND SLOT P/N 000-0646-00 MAGNALUBE-G OR EQUIVALENT".
- Ordering note: "If 500-7029-01 is unavailable, order the individual part(s) actually required (for cable wiring, use Part Number 036-5523-15-93)."

### 4-Bank Drop Target Assembly, 500-7029-04 (Items 1-14), exploded views (PDF page 102, printed page 78)

- "Different Views & Parts Table on the next page." Drawing labels: coil "24-940 Q3 NO DIODE"; target-side PCB switches "SW. 47", "SW. 46", "SW. 45", "SW. 44" (from the top of the drawing to the bottom); "Qty. 4 Targets Only 1 Target and it's associated hardware is Shown For Clarity."; "AP-A Decals correspond to Lamp Matrix."; coil note "NO DIODE ON LUGS."

### 4-Bank Drop Target Assembly, 500-7029-04 (Items 1-14) Continued (PDF page 103, printed page 79)

- Rows: item 1 "Frame & Pem Weldment, 4-Bank D/T" 515-7604-04; item 2 "Target Rest Ledge (Blk.), 4-Bank D/T" 545-6163-04; item 3 "Drop Target (Black Plastic) Rollover" quantity 4, 545-6305-00; item 4 "Compression (Short) Spring" quantity 4, 266-5089-00; item 5 "Reset (Long) Spring (Red Dipped)" quantity 4, 265-5003-02; item 6 "PCB, Slotted OPTO X4" 520-5252-04; item 7 "Compression (Return) Spring" 266-5020-00; item 8 "Steel Plunger with End Cap" 530-5757-00; item 9 "Bracket, Target Lift (4-Bank)" 535-9996-04; item 10 "Coil Mounting Bracket [2+ Bank Style]" 535-9995-01; item 12 "Coil, 24-940 [ NO DIODE ]" 090-5036-ND; item 13 "Coil Sleeve (Formost #10-7077)" 545-5076-01; item 14 "Bracket, Plunger Stop" 535-9959-00.
- Associated part AP-A "Kit: Decals (incl. -22– -25 Drop Trgt.)" 802-5000-A5. Drawing labels: coil "24-940 Q3 NO DIODE"; "SW. 47", "SW. 46", "SW. 45", "SW. 44" along the PCB; "AP-A Decals correspond to Lamp Matrix." Ordering note: "If 500-7029-04 is unavailable, order the individual part(s) actually required (for cable wiring, use Part Number 036-5523-16-93)."

### 1- or 4-Bank Drop Target, Coil Side Disassembly Procedure (PDF page 104, printed page 80)

Service procedure text only (remove nylon stop nuts, remove coil, re-assembly order). Device content: "Coil, 24-940 No Diode"; "Note: Assembly need not be removed from the playfield to perform this procedure."; "The Coil Mounting Bracket differs between the 1 and 4 Bank. Do not swap."; "Only remove this screw if the plunger needs to be replaced." No switch, coil number or opto reference beyond those already transcribed on pages 100-103.

### 1- or 4-Bank Drop Target, Target & PCB Side Disassembly Procedure (PDF page 105, printed page 81)

Title as printed: "1- or 4-Bank Drop Target (500-6946-01 or 500-7029-04) Target & PCB Side Disassembly Procedure (4-Bank Drop Target Shown)" (the 1-bank number printed here is 500-6946-01; the 1-bank assembly pages 76-77 and the page 80 procedure title print 500-7029-01). Procedure text only. Device content: "PCB, Slotted OPTO X4" item 6, "#6-32 X 3/8" PPH MS (Zinc) (Qty. 8, X4 OPTO or Qty. 2, X1 OPTO)"; "Compression (Short) Spring (Qty. 1/per Target)"; "Reset (Long) Spring (Red Dipped) (Qty. 1/per Target)"; step 1 "Remove the #6-32 x 3/8" PPH MS Screws securing the PCB, Slotted OPTO [ 6 ] from the Frame & Pem Weldment [ 1 ]."

### Plastic Left Ramp Assembly, Individual Parts Only (Items 1-14) (PDF page 106, printed page 82)

- "[ Different Views on the next page. ]" Rows: item 1® "Left Plastic Ramp & Flap Riv'd. Asm." 510-5004-01 (individual: "[A] Left Plastic Ramp (No Parts) (545-6197-01), [B] Ramp Flap (535-9895-00) and [C] Wire Ramp Mounting Bracket (535-9922-00)"); item 2® "Latch Gate Housing & Trip Coil Asm." 500-6590-01-ND ("For individual items use: [D] Latch Gate Housing Bracket (535-9167-00), [E] Latch Gate Mounting Bracket (535-9168-00), [F] Latch Gate (Flap) (535-9169-00), [G] Wire Form (Hinge) (Qty. 2) (535-9170-00), [H] Trip Coil (32-1250) Assembly (515-6916-01-ND), [ I ] Switch (Roller Actuator) (180-5119-02), [J] Switch Body Protect Plate (535-6539-00), [K] Diode (1N4004) (112-5003-00) and [L] Mylar Insulator (820-6315-21)."); item 3 "Exit Gate Mounting Bracket" 535-6303-03; item 4 "Exit Gate Wire Form" 535-6304-03; item 5 "Switch, Exit Gate" 180-5087-00 ("Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); item 6 "Switch Body Protect Plate" 535-6539-00; item 7 "Wedge Base Socket (Laydown)" 077-5026-01; item 8 "#555 Wedge Base Bulb (Clear)" 165-5002-00; item 9 "Light Reflector (Silver Plastic)" 545-5409-01; item 10 "Ramp Guard, Left Side" 535-9981-00; item 11 "Kit: Decal (incl. -27 Castle Guard)" 802-5000-A5; item 12® "Kit: Plastics (incl. -14, -15 & -52, -62)" 803-5000-A5.
- Drawing labels: exit-gate switch "SW. 33"; latch gate switch "SW. 35". Item 7 "ASM. REF. 511-5053-03".

### Plastic Left Ramp Assembly, Individual Parts Only (Items 1-14) Continued (PDF page 107, printed page 83)

- Rows: item 13 "Puss In Boots Figurine (Modified)" 880-5099-04-01 and "Puss In Boots Fig. (RoHS/Modified)" 880-5099-04-03; item 14 "Bracket, Support (for Puss In Boots)" 535-0125-00 ("ASM. REF. 511-5093-04, Items 13-14 ONLY"). Cyan note: "-52 Not Shown (Clear Perpendicular) Secured by Bracket, Mounting (Short) (Qty. 2) (535-8941-04) ... FOR VIEW OF BRACKET, SEE ITEM 3®, PAGE 94. FOR VIEW OF CLEAR PLASTIC -52, SEE PINK PAGE 53."
- Drawing labels: trip coil "32-1250 Q19" (printed at two locations, with "515-6916-01-ND", "090-5060-01", "530-5550-01", "535-8597-00" beside the coil assembly in the lower right view); "SW. 35" printed three times: in both latch gate housing views (lower left, and lower right beside "180-5119-02"), and at the top right beside the exit-gate items 3, 5 and 6 under "See previous page for individual part locations."; wire forms "535-9170-00". The top-right label sits where PDF page 106 prints the exit-gate switch "SW. 33" (item 5 "Switch, Exit Gate" 180-5087-00); page 106's labels and the ROM's switch test (LEFT RAMP MADE 33, CASTLE GUARD 35) identify the exit-gate switch as 33, so that "SW. 35" is transcribed as printed and not followed.

### Flat Rail #21 (Riveted) Assembly and Flat Ramp & Flap (Riveted) Asm. (PDF page 108, printed page 84)

- "Flat Rail #21 (Riveted) Assembly, 515-7607-21 (Item FR21, Page 52)": drawing only (rivet "249-5001-00 Rivet, 1/8"ø X 3/16" (Qty. 4)", "REF. ONLY 535-9923-21A", "REF. ONLY 535-9923-21B").
- "Flat Ramp & Flap (Riveted) Asm., Individual Parts Only (Item FR23, Page 52)": rows item 1® "Metal Ramp & Flap Riveted Assembly" 510-5006-00 ("ASM. REF. 511-5002-00"; "For individual items use: [A] Metal Ramp (No Parts) (535-9900-00) and [B] Ramp Flap (535-9901-00)"); item 2 "Switch (Happ #95-1128-00)" 180-5183-00 ("Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); item 3 "Switch Body Protect Plate" 535-6539-00. Drawing label "SW. 48".

### Yellow Wire Ramp (PDF page 109, printed page 85)

"Yellow Wire Ramp, 535-9920-01 (Item WR1, Page 52)": drawing only; no electrical device.

### Magic Mirror [ Prince Charming ] Assembly, Individual Parts Only (Items 1-13) (PDF page 110, printed page 86)

- Rows: item 1 "Bracket Weldment, Can Mount." 535-9896-00 ("ASM. REF. 500-7025-01, Items 1-11 ONLY"); item 2 "Nyliner 1/4"ø (4L1-FF Thomson)" 545-5423-00; item 3 "Shaft (Can Pivot)" 530-5745-00; item 5 "Can" 535-9899-00; item 6 "Figurine Mounting (Spider) Bracket" 535-9898-01; item 7 "Bracket, Spring & Can Mounting" 535-8941-04; item 8 "Compression (Return) Spring" 265-5035-00; item 9 "Switch (Omron SS-01-FT)" 180-5190-28 ("Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); item 10 "Kit: Plastic (incl. -SP)" 803-5000-A5; item 11 "Switch Body Protect Plate" 535-6539-00; item 12 "Magic Mirror (Rotomold)" 880-5099-05 ("ASM. REF. 511-5121-00, Items 12-13"); item 13 "Kit: Decal (includes 820-6426-00)" 802-5000-A5.
- Drawing label at the switch: "SW. 49". The page has no coil, motor or opto.

### Donkey & Motor Assembly, Individual Parts Only (Items 1-7) (PDF page 111, printed page 87)

- Rows: item 1 "Bracket, Support (for Donkey)" 535-0126-00; item 2 "Donkey Figurine (Modified)" 880-5099-01-01 and "Donkey Figurine (RoHS/Modified)" 880-5099-01-03 ("ASM. REF. 511-5093-01, Items 1-2 ONLY"); item 3 "Donkey Platform & Motor Mount" 515-7605-00 ("ASM. REF. 500-7030-01, Items 3-6 ONLY"); item 4 "Yellow (Donkey) Platform & Mtr. Mount" 530-5747-01; item 5 "Adaptor (for Motor Shaft)" 530-5748-00 ("Note: Press Item 5 Adaptor onto the Motor Shaft. Ensure that it's flush with top."); item 6 "Stepper Motor & Connector" 511-5043-00 ("For Individual Items use: Stepper Motor NPM PF35T-48D4STD 5V RVB (041-5102-00), 6-Pin Connector (045-5157-06) and 4" Cable Tie (040-5001-01). (ASM. REF. 511-5007-00, Items 5-6 ONLY)"; "Item 6 works with the Stepper Motor Controller PCB Asm. (511-5045-00). For more information and wiring colors, schematics and parts of this PCB, see Section 5, Chapter 4, Printed Circuit Boards (PCBs), Page 142."); item 7 "Kit: Decal (incl. -28 Donkey)" 802-5000-A5.
- Drawing label on the motor: "Motor Q20". Callout: "After securing Item 4, Donkey Platform, to Item 5, Adaptor, correctly (set screw onto the "flat" of the Adaptor) YOU MUST PERFORM the Donkey Motor Test in DIAGNOSTICS. See Section 3, Chapter 2, Page 17, Donkey Motor Test, for details." "Set Screw: Hold in position using Loctite 243."

### Shrek, Fiona & Gingy Figurines and Mounting Brackets (Items 1-5) (PDF page 112, printed page 88)

"(For Puss In Boots, see Plastic Left Ramp Assembly, Pages 82-83; for Donkey, see Donkey & Motory Assembly, Page 87)". Rows: item 1 "Shrek Figurine (Modified)" 880-5099-00-01 and "(RoHS/Modified)" 880-5099-00-03 ("Item 1 is secured to Plastic -06 by: #6 X 1/2" PTH A (Zinc) (Qty. 1) (237-5809-00)"); item 2 "Fiona Figurine (Modified)" 880-5099-02-01 and "(RoHS/Modified)" 880-5099-02-03; item 3* "Bracket, Support (for Fiona)" 535-0132-00; item 4 "Gingy Figurine (Modified)" 880-5099-03-01 and "(RoHS/Modified)" 880-5099-03-03; item 5* "Bracket, Support (for Gingy)" 535-0124-00. No coil, switch or motor is printed on this page.

### Back Panel Assembly, Individual Parts Only (Items 1-10) (PDF page 113, printed page 89)

- Parts rows: item 1 "Back Panel (No Parts) Black Wood" 525-5683-00 ("ASM. REF. 500-7032-00-A5, Items 1-8 ONLY"); item 2 "Socket, 2-Lug Staple Down" quantity 10, 077-5000-00; item 3 "#44 Bulb (Yellow) Heavy Filament" quantity 10, 165-5053-06-HF; item 4 "Socket, 2-Lug Stand-Up Short" quantity 3, 077-5101-00; item 5 "#89 Bulb (Clear) Heavy Filament" quantity 10, 165-5000-89-HF; item 6G "Light Cover with tabs (Fluor. Green)" 550-5031-11; item 6Y "Light Cover with tabs (Yellow)" 550-5031-06; item 6C "Light Cover with tabs (Clear)" 550-5031-01 ("Items 6B, 6R & 6C are secured by: #8 X 1/2" SHWH AB (Zinc) (Qty. 2/per)"); item 7 "Donkey Mini-Pin. Rear Mnt. Bracket" 535-9975-00; item 8 "Clamp, 1/4" (Single)" quantity 2, 040-5000-03; item 9* "Bracket, Back Panel Mounting" quantity 2, 535-8964-00 ("For playfield location, see Page 49, Item 11."); item 10 "Kit: Decal (incl. -10 Back Panel)" 802-5000-A5.
- Drawing labels (rear view of the panel, top row): ten sockets each labelled "G.I." (items 2 and 3, "Qty. 10"); three flash sockets labelled "Flash Q27", "Flash Q26", "Flash Q25" (items 4 and 5, each with an arrow to its socket), in that order from left to right in the rear view. Perspective drawing (front): "Q25" with a green cover marked "6G", "Q26" with a yellow cover marked "6Y", "Q27" with a clear/white cover marked "6C".

### Donkey Mini-Pinball Assembly Overview, Reference 500-7018-00-A5 (PDF page 114, printed page 90)

Overview drawing with callouts only: "Mini-Playfield Screened with Inserts (No Parts) 830-51A5-01"; "Plastic Enclosure Page 84"; "Plastic Ramp, Page 94"; "Kit: (Plastics) Page 53"; "Shooter Ramp, Page 93"; "OPTO Bracket, Page 93"; "Shooter Assembly, Page 93"; flat rails #1-#7 (535-9923-01 to -07); "Mini Stand-Up Switch Target 511-5081-00"; "Mini-Pinball 5/8" (260-5002-00)"; "Slingshot (Female) 545-6192-00 (Qty. 2), Slingshot (Male) 545-6192-01 (Qty. 2), Rubber Rings 545-6276-00 (Qty. 2)"; "Light Reflector (Silver) (Qty. 2) (545-5409-01), see Item 4®, Page 94 Bottom."; "Mini-Post Short MS // #10-32 .875" Thread ... (530-5749-00)"; "1-1/6" 1-Groove Post (Clear) (550-5059-01)"; "Support Post 1.75" (254-5055-02)"; spacers "3/8" (254-5000-12)", "3/4" (254-5000-07)", "3/16" (254-5000-18)". Note: "Remove this plastic to access the screw to remove the mini-pinball from the playfield. See next page."

### Donkey Mini-Pinball Assembly, Overview Continued, Reference 500-7018-00-A5 (PDF page 115, printed page 91)

Overview drawing with callouts only: "OPTO Transmitter / Receiver PCB, see Page 136." (two callouts); "Mini OPTO Trans. Mounting Plate (Qty. 2) (535-9918-00) Mini OPTO Trans. (Qty. 4) (500-6775-00) Ref. 511-5009-00"; "Mini Stand-Up Switch Target 511-5081-00" (two callouts); "Mini-Playfield Lamp PCB, see Page 143."; "Mini-Flippers Page 92"; "Socket, 3-Lug Stand-Up Long Shell (077-5035-00)"; "#44 Bulb (Clear) (165-5000-44-HF)"; "Slingshot (Female) 545-6192-00 (Qty. 2), Slingshot (Male) 545-6192-01 (Qty. 2), Rubber Rings 545-6276-00"; "Flipper Bats, see Page 92."; "Plastic Enclosure Page 84 / see Page 94."; "Kit: (Plastics) Page 53"; decal callouts "Super Jackpot Decal (820-6402-00) in DECAL KIT 802-5000-93, see Page 53.", "Donkey Mini-Pinball Decal (820-6401-00) in DECAL KIT 802-5000-93,", "Plastic Protector Decal (820-6394-29) in DECAL KIT 802-5000-93, see Page 53."; "Cotter Pin (251-5006-00), see Page 94."; "Plastic shield not shown for clarity."
- "Mini-Pinball Removal: Remove the 2 screws in the rear on the Back Panel Mounting Bracket. Remove the 2 front screws (over the thick support hex posts). The 2 front plastics need to be removed to access the screws."
- Printed note carried into the 2008+ production run note on the following pages is quoted below where printed.

### Mini-Playfield Flipper (Left) Assembly, 500-7019-00 and (Right) Assembly, 500-7019-01 (Items 1-9) (PDF page 116, printed page 92)

- Titles: "Mini-Playfield Flipper (Left) Assembly, 500-7019-00 (Items 1-9) and Associated Parts: Yellow Mini-Flipper Bat & Shaft Assembly, 515-7591-06 (Items AP-A/-B)" and "Mini-Playfield Flipper (Right) Assembly, 500-7019-01 (Items 1-9) and Associated Parts: Yellow Mini-Flipper Bat & Shaft Assembly, 515-7591-06 (Items AP-A/-B)".
- Rows common to both: item 1 "Bracket, Flipper Base Plate (LEFT)" 515-7590-00 / "(RIGHT)" 515-7590-01; item 2 "Mini-Flipper Bat Bushing (Plastic)" 545-6186-00; item 3 "Bracket, Mini-Coil Retainer" 535-9871-00; item 4 "Mini-Coil, 27-950 [ NO DIODE ]" 090-5046-01-ND ("COIL DOES NOT REQUIRE A DIODE. SEE ↻ COIL NOTE ABOVE FOR DETAILS."); item 5 "Mini-Coil Sleeve" 545-5442-00; item 6 "Mini-Plunger Assembly" 511-5000-00 ("For Individual Items use: [A] Mini-Plunger (530-5734-00), [B] Mini-Flipper Link (545-6185-00), [C] Crank Bushing (530-5737-00) and [D] Mini-Crank Bar (530-5738-00)."); item 7 "Set Screw: #8-32 X 3/8" SHCS (Zinc)" 237-5897-00; item 8 "Mini-Compression (Relay) Spring" 266-5091-00; item 9 "Rubber Bumper (Grommet)" 545-5105-00; AP-A "YEL. Mini-Flipper Bat & Shaft Asm." 515-7591-06; AP-B "Mini-Flipper BLACK Rubber Ring" 545-6187-00.
- Drawing labels: left assembly coil "27-950 Q17"; right assembly coil "27-950 Q18". No EOS or other switch is printed on either mini-flipper assembly.

### Mini-Playfield Shooter Assembly, 500-7023-00 (Items 1-7), and Steel Shooter Ramp & Flap / OPTO Assembly (Items 1-6) (PDF page 117, printed page 93)

- Mini-shooter rows: item 1 "Bracket, Shooter / Mini-Kicker" 515-7598-00; item 2 "Bracket, Mini-Coil Retainer" 535-9886-00; item 3 "Mini-Coil, 27-950 [ NO DIODE ]" 090-5046-01-ND ("COIL DOES NOT REQUIRE A DIODE. SEE ↻ COIL NOTE ABOVE FOR DETAILS."); item 4 "Mini-Coil Sleeve (diff. from mini-flips)" 545-5500-00; item 5 "Mini-Plunger Assembly" 515-7594-01 ("Individual Items Reference Only: [A] Mini-Plunger Tip 1.36" (530-5740-01) and [B] Mini-Plunger Bottom (530-5741-00)"); item 6 "Mini-Compression (Relay) Spring" 266-5091-00; item 7 "Rubber Bumper (Grommet)" 545-5105-00. Drawing label on both views: "27-950 Q21".
- Steel shooter ramp rows: item 1 "Mini-Shooter Ramp" 535-9921-00 ("ASM. REF. 511-5056-00, Items 1-3 ONLY"); item 2 "Mini-Ramp Flap" 535-9924-01; item 3 "Tape, Double-Side (Die-Cut)" 000-0667-00; item 4 "Bracket, OPTO Mounting (Shooter)" 535-9976-00; item 5 "Mini OPTO Transceiver PCB Asm." quantity 2, 500-6775-01 ("ASM. REF. 511-5012-00, Items 4-5 ONLY"); item 6 "Steel Mini-Pinball (5/8" ø)" 260-5002-00.
- Drawing label on the item 5 pair: "SW. 55" (a red beam is drawn between the two transceivers). Printed note: "These Mini-OPTO Transceivers includes 15" Leads (Not Shown). The standard length is 12". The dash -01 must be used to get 15" vs. 12". For more information, see Section 5, Chapter 4, Pages 135–137." Note beside the ramp: "The Plastic Gray Spacer 1/2" should be mounted above the tab."

### Mini-Playfield Plastic Ramp Assembly (Items 1-4) and Mini-Pinball Plastic Enclosure Assembly, 510-5011-00-A5 (Items 1-4) (PDF page 118, printed page 94)

- Plastic ramp rows: item 1 "Plastic Ramp, Mini-Pinball (No Parts)" 545-6193-00 ("ASM. REF. 511-5011-00-A5, Items 1–3 ONLY"); item 2 "Mini OPTO Transceiver PCB Asm." quantity 2, 500-6775-01 ("Item 2 is secured to Item 1 by: #6 X 5/8" PPH (Zinc) Type-25 (Qty. 2/per) (237-5880-00)"); item 3 "Ramp Flap" 535-9929-00; item 4 "Kit: Plastic (incl. -22 Ramp Cover)" 803-5000-A5. Drawing labels: "SW. 54" at both transceivers.
- Enclosure rows: item 1® "Kit: Plastic (incl. -01– -06 + -13)" 803-5001-A5 ("To order it assembled use part number 510-5011-00-A5."); item 2® "Bracket, Mounting (Long)" quantity 4, 535-9750-00; item 3® "Bracket, Mounting (Short)" quantity 14, 535-8941-04; item 4® "Double-Socket, Bulb & Wiring Asm." 511-5052-00 ("For Individual Items use: [A] Wedge Base Socket (Offset) (Qty. 2) (077-5029-00), [B] #555 Wedge Base Bulb (Clear) (Qty. 2) (165-5002-00), [C] Light Reflector (Silver) (Qty. 2) (545-5409-01) For Actual Size views, see Section 4, Chapter 1, Page 64."). Note: "The 3 Decals located on the plastics (-01 & -02) must be ordered separately. Order the Kit (Decals) 802-5000-A5. See Section 4, Chapter 1, Page 53."

## Playfield terminal strips, fuses and D.O.T.S. (PDF page 126, printed Section 5, Chapter 2, page 102)

Title: "Playfield Terminal Strips, Fuses & Misc. Wiring Descriptions & Locations". Printed text, verbatim: "Please Note: Terminal Strip(s), Diode Board(s) and/or Fuse Holder(s) locations shown, represent the general location (your game may differ slightly)." "Bottom of Playfield shown as if leaning up against the Backbox." "All fuses are rated: 3A 250v Slo-Blo  Do Not Over-Fuse". "Explanation: All Switches, Lamps & Coils require diodes. Coil diodes are located on the I/O Power Driver PCB (in Backbox). Some diodes from switches or lamps are moved onto Terminal Strips (located under the playfield). This is done where space constraints or excessive vibrations are present. The Switch & Lamp Matrix Grids also note which Switch or Lamp has a diode on a Terminal Strip, noted by DOTS (Diode On Terminal Strip)." "See Sec. 4, Chp. 1 (Pink Pages), Playfield Bottom – Misc. Parts and Brackets for Terminal Strips, Diodes, Fuses and Fuse Holders Part #s." Diode drawing: "CATHODE SIDE 1N4004 ANODE SIDE 112-5003-00 TERMINAL STRIP".

Fuse decals drawn on the playfield: "LOWER LEFT FLIPPER FUSE Rated 3A 250V S.B." (820-6221-LL; wires "RED–YEL" and "GRAY–YEL"); "LOWER RIGHT FLIPPER FUSE Rated 3A 250V S.B." (820-6221-LR; "RED–YEL" and "BLUE–YEL"); "UPPER FLIPPER FUSE Rated 3A 250V S.B." (820-6221-UP; "RED–YEL" and "BLUE–YEL"). Fuse drawings captioned "3A FUSE".

The four terminal strips, each headed "READ GAME MANUAL FOR MORE INFO! LOOK FOR INFO OR WARNING DECALS!" and labelled "SHREK® PINBALL":

| Strip | Printed title and decal | Playfield-device side | Terminal-strip diode wires | Board side |
| --- | --- | --- | --- | --- |
| A | "LAMP 61 — BOT. & TOP BUMPERS", 820-6221-A5A | two bulb symbols with arrows, wire "BLACK" (top) and "BLACK" (bottom) | "RED-GRY" to J12-9; "YELLOW-GREEN (YEL-GRN)" to J13-5 | "I/O PCB": J12-9, J13-5 |
| B | "LAMP 70 — DONKEY SPOT LIGHT", 820-6221-A5B | bulb, "CONN.", wires "ORG-WHT" (top) and "YEL-BLU" (bottom) | "ORG-WHT" / "RED-WHT" (diode wires, top, to J12-10); "YELLOW-BLUE (YEL-BLU)" to J13-4 | "I/O PCB": J12-10, J13-4 |
| C | "SWITCH 13 — SCOOP / SWAMP EJECT", 820-6221-A5C | switch contact, "CONN.", wires "ORG-GRN" (top) and "GRN-BRN" (bottom) | "ORG-GRN" / "TAN-GRN" (diode wires, top, to J12-4); "GREEN-BROWN (GRN-BRN)" to J1-1 | "CPU PCB": J12-4, J1-1 |
| D | "SWITCH 64 — MERLIN EJECT", 820-6221-A5D | switch contact, "CONN.", wires "ORG-WHT" (top) and "GRN-YEL" (bottom) | "ORG-WHT" / "TAN-WHT" (diode wires, top, to J12-1); "GREEN-YELLOW (GRN-YEL)" to J1-5 | "CPU PCB": J12-1, J1-5 |

The playfield drawing marks each strip with a letter A-D and small labels: A "DTS LP61" (wires "YEL-GRN", "BLACK +", "BLACK", "RED-GRY"), B "DTS LP70" (wires "ORG-WHT", "RED-WHT"), C "DTS SW13" (wires "ORG-GRN", "TAN-GRN"), D "DTS SW64" (wires "ORG-WHT", "TAN-WHT").

## Backbox I/O Power Driver Board, flash-lamp and coil labels (PDF page 121, printed Section 5, Chapter 1, page 97)

Title: "Backbox I/O Power Driver Board (Coils Q1-Q32) Detailed Wiring Diagram", "Partial View I/O Power Driver PCB (520-5249-00)". The complete coil chart is transcribed in `manual-coil-chart.md`; this table repeats only the labels needed to read the assembly pages above (connector, pin and wire as printed on the diagram, coil part number as printed on the coil symbol, label as printed). Every coil symbol on the page is drawn with the note "Coil Diodes (1N4004) are integrated on the I/O Power Driver PC Board."

| Connector pin | Wire | Printed coil / lamp | Printed label |
| --- | --- | --- | --- |
| J6-1 | BLK-BRN | "#89 (Clear) X1" | "#25 Flash: Backpanel Left" |
| J6-2 | BLK-RED | "#89 (Clear) X1" | "#26 Flash: Backpanel Center" |
| J6-3 | BLK-ORG | "#89 (Clear) X1" | "#27 Flash: Backpanel Right" |
| J6-4 | BLK-YEL | "#89 (Clear) X1" | "#28 Flash: Magic Mirror" |
| J6-5 | BLK-GRN | "#89 (Clear) X1" | "#29 Flash: Fiona" |
| J6-6 | BLK-BLU | "#89 (Clear) X1" | "#30 Flash: Right Orbit (Spinner)" |
| J6-7 | BLK-VIO | "#89 (Clear) X1" | "#31 Flash: Pops (Bumpers)" |
| J6-8 | BLK-GRY | "#89 (Clear) X1" | "#32 Flash: Lower Right" |
| J6-10 | ORG | "ORG 20VDC LOW POWER" | (supply) |
| J7-1 | BRN | "BRN 20VDC LOW POWER" | (supply) |
| J7-2 | VIO-BRN | 27-950 | "#17 (Upper P/F) Left Mini-Flipper" |
| J7-3 | VIO-RED | 27-950 | "#18 (Upper P/F) Right Mini-Flipper" |
| J7-4 | VIO-ORG | 32-1250 | "#19 (Latch Gate) Castle Guard" |
| J7-6 | VIO-WHT | (no coil drawn; wire runs to the stepper motor controller board) | "#20 Donkey Motor Drive" |
| J7-7 | VIO-GRN | 27-950 | "#21 (Upper P/F) Mini-Trough" |
| J7-8 | VIO-BLU | coil drawn greyed out | "#22 Not Used" |
| J7-9 | VIO-VIO | "#89 (Clear) X1" | "#23 Flash: Lower Left" |
| J7-10 | VIO-GRY | "OPTIONAL" | "#24 Optional Coil (e.g. Meter)" |
| J8-1 | BRN-BLK | 26-1200 | "#1 Trough Up-Kicker (4-Ball)" |
| J8-3 | BRN-RED | 24-940 | "#2 Auto Launch (Shooter)" |
| J8-4 | BRN-ORG | 24-940 | "#3 4-Bank Drop Target" |
| J8-5 | BRN-YEL | 32-1800 | "#4 Ball Saver Down (Pinocchio)" |
| J8-6 | BRN-GRN | 27-1500 | "#5 Merlin Eject (VUK)" |
| J8-7 | BRN-BLU | 24-940 | "#6 1-Bank Drop Target" |
| J8-8 | BRN-VIO | 27-1500 | "#7 Left Slingshot" |
| J8-9 | BRN-GRY | 27-1500 | "#8 Right Slingshot" |
| J9-1 | BLU-BRN | 26-1200 | "#9 Bottom Bumper" |
| J9-2 | BLU-RED | 26-1200 | "#10 Right Bumper" |
| J9-4 | BLU-ORG | 26-1200 | "#11 Top Bumper" |
| J9-5 | BLU-YEL | 26-1200 | "#12 Ball Saver Up (Pinoc. Post)" |
| J9-6 | BLU-GRN | 23-800 | "#13 Swamp Eject (Scoop)" |
| J9-7 | BLU-BLK | 23-1500 | "#14 Upper Left Flipper" |
| J9-8 | ORG-GRY | 23-1100 | "#15 (Lower) Left Flipper" |
| J9-9 | ORG-VIO | 23-1100 | "#16 (Lower) Right Flipper" |

(J7 pin 5 and J8 pin 2 are keys, J9 pin 3 is the key; the pin numbers above are those printed beside each wire. The page prints the J6 wire labels "BLK-BRN, BLK-RED, BLK-ORG, BLK-YEL, BLK-GRN, BLK-BLU, BLK-VIO, BLK-GRY" for pins 1-8.) Beside the J7 rows the page also prints "STEPPER MOTOR (041-5102-00) and Connector Asm. 511-5043-00 Nippon Pulse (NPM) PF35T-48D4STD 5V RVB 35mm Tin-Can" with motor wires "RED ORG YEL RED BLK BRN" going to the controller board connector J1 (wires "YEL, RED, ORG, BLK, RED, BRN"), controller board connector J2 with "RED" and "BLK", supply "J16-P4>8 I/O PCB + 5VDC RED POWER OUT", and "For more information on the Stepper Motor Controller PCB, see Section 5, Chapter 4, Printed Circuit Boards (PCBs), Page 144." Q14-Q16 flipper coil fuses: "#14 ... BLU-YEL 3A SLO-BLO", "#15 ... GRY-YEL 3A SLO-BLO", "#16 ... BLU-YEL 3A SLO-BLO", "Q14-Q16: These Coil Fuses are located under the playfield NEAR the assembly, see Section 5, Chapter 2, Playfield Wiring." The fuse-bridge area prints "F5 7A SLO-BLO (50VDC COILS / FLIPPERS)", "F6 3A SLO-BLO (24VAC MOTOR or SPECIAL APP.)", "F7 4A SLO-BLO (50VDC MAGNET(S) or SPECIAL APPLICATION)", "F8 3A SLO-BLO (50VDC COILS)", "F9 8A SLO-BLO", "F10 5A SLO-BLO".

Cross-reference to the assembly pages above (labels as printed on the assembly drawings): trough "26-1200 Q1"; autoplunger "24-940 Q2"; 4-bank drop target "24-940 Q3"; Up/Down post mini-coil "32-1800 Q4"; eject VUK "27-1500 Q5"; 1-bank drop target "24-940 Q6"; slingshots "27-1500 Left, Q7 Right, Q8"; bumpers "26-1200 Q9-Q11"; Up/Down post "26-1200 Q12"; scoop VUK "23-800 Q13"; flippers "23-1500 Upper Left, Q14", "23-1100 Left, Q15", "23-1100 Right, Q16"; mini-flippers "27-950 Q17", "27-950 Q18"; latch gate "32-1250 Q19"; Donkey motor "Motor Q20"; mini-shooter "27-950 Q21"; back-panel flash sockets "Flash Q25", "Flash Q26", "Flash Q27".

## Trough up-kicker dual OPTO PCBs: theory of operation, parts and troubleshooting (PDF pages 133-135, printed Section 5, Chapter 4, pages 109-111)

### Theory of operation and schematic (PDF page 133, printed page 109)

Title: "Trough Up-Kicker Dual OPTO PCBs (515-0173-00 & 515-0174-00) Theory of Op. & Schematic". Printed text, verbatim: "As light from the Transmitter LED1 falls on the Receiver LED1, it generates a Positive Bias Voltage (0.7v to 1.5v) which is applied to the Gate (G) of Q1 (Fet 2N5460) turning Q1 off. When Q1 is held off, no current flows through Q2's (2N3906) Base (B). With no base current, Q2 is off and acts as an OPEN SWITCH. When the light is interrupted (BLOCKED) R1 (Rec. Bd.) bleeds the gate voltage off of Q1 allowing it to conduct, switching Q2 on, which acts as a CLOSED SWITCH. The LED2 (Trans/Rec) Circuit operates identical as the LED1 Circuit."

Schematic labels: transmitter board "520-5173-00 Transmitter" with connector CN1 pin 2 "RED" (+5v) and pin 1 "BLK" (GND), R1 180 Ω, LED 1 TLRH180P, R2 180 Ω, LED 2 TLRH180P; receiver board "520-5174-00 Receiver" with LED 1 / LED 2 (TLRH180P), R1 and R4 10M Ω, R2 and R5 4.7K Ω, R3 and R6 10K Ω, Q1 and Q3 "2N5460", Q2 and Q4 "2N3906", test points "A" and "B"; receiver connector CN1 pin 1 "WHT/XXX (Switch Row/Return +)", pin 3 "WHT/XXX (Switch Row/Return +)", pin 2 "GRN/XXX (Switch Col/Drive -)". Legend "G=Gate D=Drain S=Source B=Base E=Emitter C=Collector".

Component layout and parts: "520-5173-00 (TRANS)" front side "(LEDs & 2-Pin Connector)", "520-5174-00 (REC)" front side "(LEDs & 3-Pin Connector)", "Boards Actual Size". Parts list as printed:

| Item | Qty | Part number | Ref. designator | Description |
| --- | --- | --- | --- | --- |
| A+C & D | 1 | 515-0173-00 | — (printed blank) | Dual-OPTO Transmitter PCB Assembly (Item A PCB + Items C & D) |
| A | 1 | 520-5173-00 | — (printed blank) | Dual-OPTO Transmitter PCB (includes Items A-1 – A-3) |
| A-1 | 1 | 045-5111-02 | CN1 | 2X, .156" Rt. Angle (26-60-5020) Conn. |
| A-2 | 2 | 165-5052-00 | LED1, LED2 | LED TLRH180P (Ultra Bright Red) |
| A-3 | 2 | 121-5067-00 | R1, R2 | 180 Ω Resistor SMT, 1/8W (CRCW) |
| B+C & D | 1 | 515-0174-00 | — (printed blank) | Dual-OPTO Receiver PCB Assembly (Item B PCB + Items C & D) |
| B | 1 | 520-5174-00 | — (printed blank) | Dual-OPTO Receiver PCB (includes Items B-1 – B-7) |
| B-1 | 1 | 045-5111-03 | CN1 | 3X, .156" Right Angle (26-60-5030) Conn. |
| B-2 | 2 | 165-5052-00 | LED1, LED2 | LED TLRH180P (Ultra Bright Red) |
| B-3 | 2 | 110-5006-00 | Q1, Q3 | 2N5460, Transistor (P-FET SOT-23) |
| B-4 | 2 | 110-0086-00 | Q2, Q4 | 2N3906, Transistor |
| B-5 | 2 | 121-5082-00 | R1, R4 | 10M Ω Resistor SMT, 1/8W (CRCW) |
| B-6 | 2 | 121-5083-00 | R2, R5 | 4.7K Ω Resistor SMT, 1/8W (CRCW) |
| B-7 | 2 | 121-5011-00 | R3, R6 | 10K Ω Resistor SMT, 1/8W (CRCW) |
| C | 3/per | 530-5308-02 | — (printed blank) | OPTO PCB Brass Tube Spacer |
| D | 3/per | 545-5518-00 | — (printed blank) | OPTO PCB Rubber Grommet |

Printed box: "Replacement Part: LED TLRH180P (T1-3/4 GaAlAs) SPI Part No: 165-5052-00".

### OPTO troubleshooting (PDF page 134, printed page 110)

Printed text, verbatim extracts: "1. Volt Meter Test (indicates normal operating condition): A. OPEN OPTO (Light Falling on LED) = SWITCH OPEN. Place meter leads across points A and B on the LED1 Circuit (Refer to Schematic Drawing on previous page, 520-5174-00 Receiver Side). It should read approximately 0.8 - 1.2v DC. The LED2 Circuit operates the same. B. CLOSED OPTO (Light Blocked) = SWITCH CLOSED. ... It should read approximately 0.0 - 0.1v DC." "2. Oscilloscope Test: A. OPEN OPTO (Light Falling on LED) = SWITCH OPEN. Place Scope lead at Pin-1 of OPTO Rec. Board with Scope Grounded (see Schematic). The Scope should display a STEADY +5v as shown in Fig. A, Wave Form Diagram. B. CLOSED OPTO (Light Blocked) = SWITCH CLOSED. ... The Scope should display a PULSE STREAM indicating Q2 has switched "On" as shown in Fig. B, Wave Form Diagram. This is your Switch Drive Pulse." "3. Bench Test (See Fig. C): ... The output will be approx. +5v DC when the BEAM IS NOT BLOCKED and approx. 0v when the BEAM IS BLOCKED." (pull-up resistor "560Ω Pull-Up Resistor, SPI Nº: 121-5047-00"; Fig. C labels "OPEN +5v", "BLOCKED 0v".) "Trough Dual OPTO Boards Alignment / Test for LED1: ... With the game in Switch Test Mode, lifting the Trough Plunger with a fingertip should block the BEAM and cause the Switch Position to trigger (see Fig. 2)." Fig. 2 label "Plunger blocks BEAM"; Fig. 1 labels "Receiver Board", "BRIGHT RED RING", "Plunger".

Further printed text on PDF page 135 (printed page 111), "Sectional view from right (Fig. 2a & 2b)" and "Trough Dual OPTO Boards Alignment / Test for LED2": "TO PERFORM THIS TEST, A PINBALL MUST BE IN THE BALL TROUGH. With the game in Switch Test Mode, lifting the Trough Plunger with a finger tip should block the BEAM on LED2 and cause the Switch Position to trigger (see Fig. 3). View Fig. 3a & 3b for a sectional view of the Light Path (note alignment) and what happens as a "double-stacked" ball scenario breaks the light beam." Drawing labels: "LED 1" (lower) and "LED 2" (upper) on each side, "Rec. Side", "Trans. Side", "Light Path (Note alignment)", "Pinball"; "IMPORTANT If replacement of LED is required, insure that is mounted correctly before and after soldering (See Fig. 4a / 4b)." The page states no switch numbers.

## Playfield switches OPTO transceiver PCBs 500-6775-00 and -01 (PDF page 159, printed Section 5, Chapter 4, page 135)

- Title: "Playfield Switches OPTO Transceiver PCBs (500-6775-00 & -01) Schematic". Schematic: "Pin-2 A", "Pin-1 K", one LED ("White Stripe"); photo caption "Mini PCB OPTO 12"/15" Lead (Black Bracket) 500-6775-00/-01", "Front", "Back".
- Component layout and parts: "A, B & D 3 pair 500-6775-00 Mini OPTO Transceiver PCB Assembly (Items A PCB + B + C)"; "A, C & D 1 pair 500-6775-01 Mini OPTO Transceiver PCB Assembly (Items A PCB + B + C)" ("1 pair" and "-01" printed red); "A 1 520-5237-00 Mini OPTO Transceiver PCB (includes Items A-1 – A-3)"; "A-1 1 545-6092-00 Black Bracket (Plastic) Holder"; "A-2 1 237-5909-00 #4-40 X 1/4 PPH Screw"; "A-3 1 165-5052-00 LED (Ultra Bright Red)"; "B 1 601-5023-12 K, A 12" Speaker Wire (1-Side White Stripe)"; "C 1 601-5023-15 K, A 15" Speaker Wire (1-Side White Stripe)"; "D 1 045-5020-02 Note White Strip to Pin-1, 2-Pin Cn., .100 KK Cmp Trm Molex 08-50-0113".
- "Playfield OPTO Transmitter / Receiver Amplifier PCB (520-5239-01) Schematic": connectors J1-1/J1-2 (2PK100) via R5 180 and J3-1/J3-2 via R6 180 (the LED-drive side); receiver inputs J2-1/J2-2 and J4-1/J4-2 (2PK100) each with a 1M resistor to ground (R11, R10); comparators U1-A, U1-B, U1-C, U1-D "LM339M"; indicator LEDs L1 and L2 "RED" with R2 and R4 470; outputs through R13 1K and R12 1K to Q1 and Q2 "2N3904" with D1 and D2 "1N4148"; output connector J5-1 through J5-5 (5PKK156); bias parts R9 180K, R7 150K, R8 6.8K, C1 0.1, C2 0.1, C3 0.1, R1 1K, R3 1K.

## Playfield OPTO transmitter/receiver amplifier PCB 520-5239-01 (PDF pages 160-161, printed Section 5, Chapter 4, pages 136-137)

### Component layout, parts and general wiring (PDF page 160, printed page 136)

- Title: "Playfield OPTO Transmitter/Receiver Amplifier PCB (520-5239-01) Component Layout & Parts (for OPTO Switches 52 – 55)". Parts list as printed: "— 2 520-5239-01 OPTO Transmitter/Receiver Amplifier PCB (incl. Items 1–14 + Item 15 spacers)"; item 1 R7 SMT 150K Ω 1/10W Resistor 805, 5%; item 2 (2) R5, R6 SMT 180 Ω; item 3 R9 SMT 180K Ω; item 4 (4) R1, R3, R12, R13 SMT 1K Ω; item 5 (2) R10, R11 SMT 1M Ω; item 6 (2) R2, R4 SMT 470 Ω; item 7 R8 SMT 6.8K Ω; item 8 (3) C1, C2, C3 "SMT Cer. .1uF 50v Cap., 10% X7R"; item 9 (2) D1, D2 "1N4148W, Diode, 100v, 350MW"; item 10 (2) Q1, Q2 "MMST3904, NPN, 40v, .02A"; item 11 U1 "LM339M, Low Power Offset QUA"; item 12 (4) J1, J2, J3, J4 "Mfg. 22-23-2021 2-Pin, 0.1 Header (1 Row, VT, Tin)"; item 13 J5 "Mfg. 640445-5 5-Pin, .156 Header (1 Row, VT, Tin)"; item 14 (2) L1, L2 "Mfg. APT3216SURC LEDD-SMT, Red 1206"; item 15 (4) "n/a Spacer (Nylon), .153" ID X 9/32" OD X 3/8"". Board silkscreen "237-0301-00 REV.-D", connector labels "XMTR1", "RCVR1", "XMTR2", "RCVR2", J5 pin labels "SW RTN1 SW RTN2 COM SW GND VDC".
- "Playfield OPTO Transmitter/Receiver Amplifier PCB (520-5239-01) Wiring (General) (for PCB 1: OPTO Switches 52 & 53 /// PCB 2: OPTO Switches 54 & 55)": each transceiver pair is drawn as two "TRANSCEIVER" PCBs (500-6775-00, "Qty. 2 per Switch") on 2-conductor cables ("SILVER Anode", "COPPER Cathode"); connectors "J1 TRANSMITTER 1", "J2 RECEIVER 1", "J3 TRANSMITTER 2", "J4 RECEIVER 2"; "J5 Part of Playfield Cable" pins 1-5: "WHT-XXX / TAN-XXX Return (to CPU PCB J6-PX or J12-PX)", "WHT-XXX / TAN-XXX Return (to CPU PCB J6-PX or J12-PX)", "GRN-XXX Drive (to CPU PCB J1-Pin X)", "BLK Ground", "RED +5V DC (to I/O PCB J16-Pin 8)". Printed note: "J5-P1 = Switch Drive for OPTO Pair 1 (J1 / J2)" "J5-P2 = Switch Drive for OPTO Pair 2 (J3 / J4)" "J5-P3 = Switch Return for OPTO Pairs 1 & 2 (Common)" (these three lines are printed exactly so, although the drawn pin-1 and pin-2 wires are returns and pin 3 is the drive).

### Game-specific wiring (PDF page 161, printed page 137)

| PCB | OPTO switch | Printed name | Printed J5 wires (pin order as drawn, top to bottom) |
| --- | --- | --- | --- |
| PCB 1 | SWITCH 52 | "Mini-Playfield Right Orbit" | 1 "WHT-YEL Return to CPU PCB J6-P6"; 2 "WHT-GRN Return to CPU PCB J6-P5"; 3 "GRN-YEL Drive to CPU PCB J1-Pin 5"; 4 "BLK Ground"; 5 "RED +5V DC to I/O PCB J16-Pin 8" |
| PCB 1 | SWITCH 53 | "Mini-Playfield Left Orbit" | (same J5 cable as switch 52) |
| PCB 2 | SWITCH 54 | "Mini-Playfield Mini-Ramp" | 1 "WHT-BLU Return to CPU PCB J6-P3"; 2 "WHT-VIO Return to CPU PCB J6-P2"; 3 "GRN-YEL Drive to CPU PCB J1-Pin 5"; 4 "BLK Ground"; 5 "RED +5V DC to I/O PCB J16-Pin 8" |
| PCB 2 | SWITCH 55 | "Mini-Playfield Mini-Shooter" | (same J5 cable as switch 54) |

Page titles: "Playfield OPTO Transmitter/Receiver Amplifier PCB (520-5239-01) Wiring (Game Specific) PCB 1: OPTO Switches 52 [Mini-Playfield Right Orbit] & 53 [Mini-Playfield Left Orbit]" and "... PCB 2: OPTO Switches 54 [Mini-Playfield Mini-Ramp] & 55 [Mini-Playfield Mini-Shooter]". On the PCB 1 drawing the upper transceiver pair is labelled SWITCH 52 and the lower SWITCH 53; on the PCB 2 drawing the upper is SWITCH 54 and the lower SWITCH 55. Each switch is drawn as a transmitter-receiver pair of "TRANSCEIVER" boards ("Transceiver PCBs (Qty. 2 per Switch) 500-6775-00"; the SWITCH 55 label reads "500-6775-01", with the "-01" underlined red).

## OPTO interrupter PCBs, 4-bank and 1-bank drop targets (PDF pages 162-163, printed Section 5, Chapter 4, pages 138-139)

### 4-Bank (PDF page 162, printed page 138)

- Title: "OPTO Interrupter PCB (520-5252-04) Schematic (4-Bank Drop Target) (for OPTO Switches 44 – 47)"; "U-Shaped X4 OPTO Located on the 4-Bank Assembly". Four identical channels: OPTO1-OPTO4 "H21A1" (330 ohm LED resistors R1, R4, R7, R10; 39 K pull-ups R2, R5, R8, R11), "BSS123" transistors Q1-Q4, "SMT4148" diodes D1-D4, 33 ohm resistors R3, R6, R9, R12, and "R13 1 Meg" to +5v on the STB line of the fourth channel. Board connector "J1 9 PIN KK156": 1 "+5v", 2 "GND", 3 "GND", 4 "KEY", 5 "SW1", 6 "SW2", 7 "SW3", 8 "SW4", 9 "STB".
- "PLAYFIELD HARNESS 4-BANK DROP TARGET" table (pin, wire, destination, as drawn): 1 "RED +5 Vdc" "I/O J16-P4/8"; 2 "BLK GND"; 3 "I/O J16-9/13"; 4 "KEY"; 5 "TAN-YEL SW 44" "CPU/SND J12-P6"; 6 "TAN-GRN SW 45" "J12-P4"; 7 "TAN-BLU SW 46" "J12-P3"; 8 "TAN-VIO SW 47" "J12-P2"; 9 "GRN-ORG (DRV)" "J1-P4".

### Component layout and parts (PDF page 163, printed page 139)

- "OPTO Interrupter PCB (520-5252-04) Component Layout & Parts (4-Bank Drop Target)": board silkscreen "237-0325", "STERN PINBALL, INC. 520-5252-04 REV. C", pin labels "+5V GND GND SW1 SW2 SW3 SW4 STB"; parts "— 1 520-5252-04 4-Bank OPTO Interrupter PCB (includes Items 1–6)"; item 1 (4) D1, D2, D3, D4 "1N4148W, Diode, 100v, 350mW SMT"; item 2 (4) OPTO1, OPTO2, OPTO3, OPTO4 "H21A1 Slotted Optical Switch (OPTO)"; item 3 (4) Q1, Q2, Q3, Q4 "BSS123 MOSFET Transistor 100v 6Ω"; item 4 (3) R1, R4, R7 "(note diff. between 520-5252-01 & 520-5252-04) 330 Ω Resistor SMT"; item 5 (3) R2, R5, R8 "39K Ω Resistor SMT"; item 6 (3) R3, R6, R9 "33 Ω Resistor SMT" (the parts column for items 1-6 is partly overprinted by the grey note "If a part is required where a part number is not provided, call Technical Support (see back of cover)." and the part numbers are not legible; the "Note: For the securing hardware of this PCB, see the 4-Bank Drop Target Assembly Drawing in Section 4, Chapter 2 (Blue Pages)." is printed under it). Items 4-6 list three resistors although the schematic on page 138 draws four channels (R10, R11, R12 are not listed).
- "OPTO Interrupter (520-5252-01) Schematic, Component Layout & Parts (1-Bank Drop Target) (for OPTO Switch 9)": one channel with OPTO1 "H21A1", R1 "150", R2 "39 K", Q1 "BSS123", R3 "33", R4 "1Meg", D1 "SMT4148"; connector "J1 5 PIN KK100": 1 (STB, drive), 2 "SW1", 3 "GND" (printed "I/O J16-9/13, BLK GND"), 4 "KEY", 5 "+5v" (printed "I/O J16-P4/8, RED +5 Vdc"); harness table "TAN-BLK SW 9 CPU/SND J12-P9" and "GRN-BRN (DRV) J1-P1". Parts: "— 1 520-5252-01 1-Bank OPTO Interrupter PCB (includes Items 1–6)"; item 1 D1 "1N4148W, Diode, 100v, 350mW SMT"; item 2 OPTO1 "H21A1 Slotted Optical Switch (OPTO)"; item 3 Q1 "BSS123 MOSFET Transistor 100v 6Ω"; item 4 R1 "(note difference between 520-5252-01 & 520-5252-04) 150 Ω Resistor SMT"; item 5 R2 "39K Ω Resistor SMT"; item 6 R3 "33 Ω Resistor SMT". Board silkscreen "STERN PINBALL, INC. 520-5252-01 REV. A".
- This page prints no sentence stating which beam state (blocked or unblocked) closes the 44-47 or 9 switch.

## Stepper motor controller PCB (PDF page 166, printed Section 5, Chapter 4, page 142)

- Title: "Stepper Motor Controller PCB (520-5261-00) Schematic" and "Stepper Motor Controller PCB Assembly (511-5045-00) Component Layout & Parts".
- Schematic: microcontroller "U1 Z8F021ASH020SC" (20 pins, port pins labelled PB0/ANA0 ... PA5/TXD0); "ULN2003AD" driver "IC1" (inputs I1-I7, outputs O1-O7 on pins 16-10 with "CD+" on pin 9; outputs 16 to 11 are drawn to the J1 motor connector, whose six pins are listed below); series resistors R2, R4, R5, R6 "1K"; R1 and R3 "47"; R7 and R14 "10K"; "D1" zener; capacitors C1 ".1uF", C2 "10uF", C3 ".1uF", C4 ".01", C5 ".1uF"; "J2" 3-pin input connector; "SV1 ZiLOG Debug Interface: 1 3.3V, 2 No Connection, 3 Ground, 4 Debug, 5 Ground, 6 No Connection".
- Motor connector "J1" (6 pins, "TO MOTOR") wire labels as drawn from pin 6 to pin 1: "Brn", "Red", "Blk", "Org", "Red", "Yel". Printed note: "Note: Pin-5 Wire (RED) can be (GRN). Wires may differ from manufacturer. Both are 'tied' together to +5V on the PCB."
- "J1 Motor Drive Wiring: 1 Motor Yellow; 2 Motor Red (+5V); 3 Motor Orange; 4 Motor Black; 5 Motor Red (+5V); 6 Motor Brown". "J2 Input Wiring: 1 Ground BLK; 2 Coil Drive Q20 VIO-WHT: I/O J7-P6; 3 +5V RED: I/O J16-P4>8".
- Parts list as printed:

| Item | Qty | Ref. designators | Description |
| --- | ---: | --- | --- |
| A–B 511-5045-00 | 1 | — (printed blank) | Stepper Motor Controller PCB Assembly (Item A PCB + Item B Spacers) |
| A 520-5261-00 | 1 | — (printed blank) | Stepper Motor Controller PCB (includes Items A-1 – A-12) |
| A-1 | 1 | SV1 | 929838-04-36, 3M Strip Conn. |
| A-2 | 1 | C4 | .01, Capacitor C-USC0603 |
| A-3 | 3 | C1, C3, C5 | .1uF, Capacitor C-USC0603 |
| A-4 | 4 | R2, R4, R5, R6 | 1K Ω Resistor SMT, R-US_R1206 |
| A-5 | 2 | R7, R14 (not screened on PCB, see above for location) | 10K Ω Resistor SMT, R-US_R1206 |
| A-6 | 1 | C2 | 10uF 16V, Capacitor CPOL-USE2.5-5 |
| A-7 | 2 | R1, R3 (not screened on PCB, see above for location) | 47 Ω Resistor SMT, R-US_R1206 |
| A-8 | 1 | J1 | 6-Pin Conn., 640456-6, MTA06-100 |
| A-9 | 1 | J2 | 3-Pin Conn., 644752-3, MTA03-156 |
| A-10 | 1 | D1 | Zener Diode, SOT-23 BZX84CV3CT |
| A-11 | 1 | IC1 | ULN2003AD Transistor |
| A-12 | 1 | U1 | Z8F021ASH020SC, ZiLOG XP (2KB Z8 Encore! XP® Flash MCU, 20 SOIC) |
| B 254-5007-02 | 4 | — (printed blank) | Spacer, Slf. Rtn. 1/4" White |

("Items A+ B secured to playfield bu #6 X 3/4" SHWH AB (Zinc) (Qty. 1/per) (234-5003-00 )".) The part-number column is printed blank for items A-1 to A-12.

## Auxiliary (3X transistor) driver PCB, coin/ticket meter and ticket dispenser (PDF pages 167-168, printed Section 5, Chapter 4, pages 143-144)

### Wiring diagram (PDF page 167, printed page 143)

- Title: "Auxiliary (3X Transistor) Driver PCB (in Backbox) with the Coin/Ticket Meter and Ticket Dispenser Wiring Diagram". Top of page: "BETA brite® Electronic Color Message Display" with "BETA brite® Power Cable" and "Data Cable" to a "Power Supply" in the "Cabinet Bottom" ("Plugs into Service Outlet provided in the bottom of all domestic SPI Pinball Games"); "TO CPU/SOUND PCB IN BACKBOX (RIGHT SIDE)" "J14".
- "I/O POWER DRIVER & AUX. DRIVER PCBs IN BACKBOX (LEFT SIDE)". "Conn. to I/O Power Driver PCB J2" pins 10 to 1 with wires: 10 "ORG-WHT", 9 "ORG-GRY", 8 "ORG-VIO", 7 "ORG-BLU", 6 "ORG-GRN", 5 "ORG-YEL", 4 "KEY", 3 "ORG-BLK", 2 "ORG-RED", 1 "ORG-BRN" (the same ten labels are repeated on the far connector). The ten wires are drawn joined into one cable captioned (yellow box) "TO MINI-PLAYFIELD LAMP PC BOARD UNDER THE SHREK MINI-PINBALL SEE PAGES 140-141 FOR SCHEMATIC AND COMPONENT LAYOUT."
- "Conn. to I/O Power Driver PCB J3" pin 12 "PNK-WHT". A "6-PIN CONN." carries "J16 I/O PCB +5VDC" ("RED") and the wires "ORG-RED", "ORG-BRN", "ORG-BLK", "PNK-WHT" (pins printed 1, 6, 3, 2, 4, 5 on the connector).
- "Auxiliary Driver PC Board 520-5068-01": connector J1, pins 1-9 as printed: 1 "NC", 2 "NC", 3 "KEY", 4 "RED", 5 "NC", 6 "ORG-RED", 7 "ORG-BRN", 8 "ORG-BLK", 9 "PNK-WHT"; connector J2, pins 1-7 as printed: 1 "NC", 2 "KEY", 3 "WHT", 4 "BRN", 5 "NC", 6 "BLK", 7 "BLK-WHT".
- "IN CABINET (LEFT SIDE BY COIN DOOR)": "12-PIN CONN." with "LT. GRN-ORG" wires and "J13-P4 CPU/SND DED. SW." captioned "TICKET NOTCH DEDICATED SWITCH 19 TO BACKBOX".
- "Ticket Meter" (counter "02008"): wires "RED", "BLK" through a 2-pin connector to "RED", "BRN".
- "Coin Meter" (counter "02008"): 3-pin connector wires "RED", "NC", "BLK" to "RED", "NC", "VIO-GRY"; labels "J16 I/O PCB +5VDC" and "Q24 J7-P10 I/O PCB"; "J16-P3 I/O PCB +12VDC", "J16 I/O PCB +5VDC", "J16 I/O PCB GND" with wires "BLK", "RED", "GRY-RED" / "BLK", "RED", "GRY" on a 3-pin connector.
- "Terminal Strip 500-6640-00 IN CABINET (RIGHT SIDE)" (5 lugs) with "1K 5V PULL-UP (TIX. ENABLE)" and wires "WHT", "LT. GRN-ORG".
- "Deltronics DL-1275 Circuit Board or compatible" / "Ticket Dispenser": 4-pin connector pins 1-4 "BLU", "BLK", "WHT", "RED" to cable wires "LT. GRN-ORG" ("Notch Return Signal"), "BLK-WHT" ("Switched Ground"), "WHT" ("Drive Signal (Tix. Enable)"), "GRY" ("+12V DC").

### Schematic and layout (PDF page 168, printed page 144)

- Title: "Auxiliary (3X Transistor) Driver PCB Schematic". J1 ("9PKK156C"): J1-1 NC, J1-2 NC, J1-3 KEY, J1-4 RED, J1-5 NC, J1-6 ORG-RED, J1-7 ORG-BRN, J1-8 ORG-BLK, J1-9 PNK-WHT. J2 ("7PKK156B"): J2-1 NC, J2-2 KEY, J2-3 WHT, J2-4 RED, J2-5 BLK, J2-6 BLK, J2-7 ORG. Components: U1 "74HCT273" (CLR, CLK, D0-D7, Q0-Q7), R1-R5 "100" (input resistors), R6-R10 "100K", R14 "10K", D4 "1N4148", C3 "22uF 25V", R11, R12, R13 "39K", Q1, Q2, Q3 "20N10L", D1, D2, D3 "1N4934" (one across each transistor from its drain line to the J2 supply line), C1 "0.1uF", C2 "10uF 16V". Each of the three transistors has its gate from U1 through a 39K resistor (R11 to Q1, R12 to Q2, R13 to Q3). Drawn nets at J2: the drains (pin 2) of Q1, Q2 and Q3 run to J2-3, J2-4 and J2-7 respectively; the cathodes of D1-D3 join on J2-1; the transistor sources (pin 3) and J2-5/J2-6 go to ground. Which U1 output feeds which transistor was not traced and is not transcribed.
- "Auxiliary (3X Transistor) Driver PCB Component Layout": board silkscreen "520-5068-01 REV.-D" (partly legible). Parts table as printed: "— 1 520-5068-01 Aux. / Solenoid Expander PCB (x3 Transistor) Complete PCB Assembly" (only this row is printed).

## Printed values that differ between pages

- Auxiliary driver J2 wires: PDF page 167 (wiring diagram) prints J2 pins "1 NC, 2 KEY, 3 WHT, 4 BRN, 5 NC, 6 BLK, 7 BLK-WHT"; PDF page 168 (schematic) prints "J2–1 NC, J2–2 KEY, J2–3 WHT, J2–4 RED, J2–5 BLK, J2–6 BLK, J2–7 ORG".
- Page cross-references to the mini-playfield lamp PCB: PDF page 115 (printed page 91) prints "Mini-Playfield Lamp PCB, see Page 143."; PDF page 167 prints "SEE PAGES 140-141 FOR SCHEMATIC AND COMPONENT LAYOUT."; the lamp PCB schematic is printed page 140 and its layout page 141 (PDF pages 164-165), and printed page 143 is the auxiliary driver wiring page.
- Page cross-references to the stepper motor controller PCB: PDF page 121 (printed page 97) prints "Stepper Motor Controller PCB, see Section 5, Chapter 4, Printed Circuit Boards (PCBs), Page 144."; PDF pages 111 and 41 print "Page 142" / "Pages 96-97 & 142"; the stepper controller is printed page 142 (PDF page 166).
- 4-bank OPTO parts list lists three of each of R1/R4/R7, R2/R5/R8 and R3/R6/R9 while the schematic draws a fourth channel (R10, R11, R12): see the OPTO interrupter section.
