# Stern Indiana Jones (2008) — assemblies, mechanisms and circuits (manual transcription)

Status: transcribed from the rendered factory pages; not independently reviewed.

## Source and transcription envelope

| Field | Value |
| --- | --- |
| Source | Stern Pinball Indiana Jones service manual (Internet Archive item `Stern_Pinball_Indiana_Jones_Manual`, file `Stern_Indiana_Jones_Manual.pdf`, 203 PDF pages) |
| PDF SHA-256 | `47608a85e89140fd19fe183dab16d13591e879379296265840f8e1a0f926051e` |
| Locator | PDF pages 3, 7, 9, 11, 34, 35, 37, 53, 66, 70, 71, 77, 79, 80, 81, 82, 83, 84, 85, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 107, 111, 112, 113, 116, 117, 118, 120, 123, 149, 150, 151, 152, 153, 154, 155, 156, 157 (printed page numbers are given in each heading; within Section 4 Chapter 2 and Section 5 the printed page = PDF page minus 20) |
| Method | Visual reading of 150 dpi renders (selected regions re-rendered at 250-300 dpi); the partly garbled text layer was used only as a lead. Candidate transcription: not checked cell by cell against the rendered pages, except the General Illumination drawing marks, the page 11 flash-lamp marks, the page 80 and 81 bulb and socket tables, the page 107 switch callouts, and pages 117 and 155. Bracketed text is a transcriber note. Not transcribed (not in the provided page set): Section 4 Chapter 2 pages 86 and 104-106 (Main Plastic Ramp, Back Panel, Shaker Motor Kit), and the Section 5 pages not listed above |

## Set-up text and fuse chart (PDF page 3, printed "DR. 1")

Page heading, literal:

> For Proper Operation of this Pinball Game,
> < 8 > Pinballs must be installed in the front 4-Ball Trough.
> < 4 of 8 > Pinballs will automatically feed into the Ark Assembly.

Cut-away drawing of the trough (upper part of the page), labels as printed: `[ NO BALL ] Ark Auto Load`, `Trough #4 Left`, `Trough #3`, `Trough #2`, `Trough JAM (OPTO)`, `Trough #1 Right (OPTO)`, `Switch 22`, `Switch 21`, `Switch 17`, `Switch 18`, `Switch 19`, `Switch 20`, and a board marking `820-5174-00 REC` [partly legible].

Printed Operation Note (italic), literal:

> Operation Note: Switch 17 (Ark Auto Load) is used to determine if MORE than four ( 4 ) pinballs are present in the trough (extra pinballs will automatically feed into the Ark Assembly, upper right Playfield).

Quick Reference Fuse Chart heading strip: `3/4A S.B. 200-5000-17 | 3A S.B. 200-5000-08 | 4A S.B. 200-5000-06 | 5A S.B. 200-5000-01 | 7A S.B. 200-5000-03 | 8A S.B. 200-5000-05`.

BACKBOX FUSES, I/O POWER DRIVER BOARD (printed: "with RED LED STATUS INDICATORS (if any RED LED is OFF, check the fuse)"):

| Fuse | Rating | Load | Bracketed note |
| --- | --- | --- | --- |
| F1 | 5A S.B. | 5.7VAC~ G.I. Lamps | [BROWN-WHITE⇆WHT-BRN] |
| F2 | 5A S.B. | 5.7VAC~ G.I. Lamps | [YELLOW⇆WHITE-YEL Circuit] |
| F3 | 5A S.B. | 5.7VAC~ G.I. Lamps | [GREEN⇆WHITE-GRN Circuit] |
| F4 | 5A S.B. | 5.7VAC~ G.I. Lamps | [VIOLET⇆WHITE-VIO Circuit] |
| F5 | 7A S.B. | 50VDC Coils / Flippers | [ 48VAC feed to BRDG 1 ] |
| F6 | 3A S.B. | 24VAC~ Motor or Special Application | |
| F7 | 4A S.B. | 50VDC Magnet(s) or Special Application | |
| F8 | 3A S.B. | 50VDC Coils | |
| F9 | 8A S.B. | 18VDC Control Lamps | [ 13VAC feed to BRDG 4 ] |
| F10 | 5A S.B. | 20VDC Coils / Flashers | [ 16VAC feed to BRDG 2 ] |
| F11 | 4A S.B. | 5VDC Logic Power | [ 8VAC feed to BRDG 5 ] |
| F12 | 5A S.B. | 12VDC Audio | [ 19VAC feed to BRDG 3 ] |
| F13 | 5A S.B. | 12VDC Audio | [ 19VAC feed to BRDG 3 ] |

DISPLAY POWER SUPPLY BOARD: F1, 3/4A S.B., 90VDC High Voltage Dot Display Board.

CABINET FUSES, POWER (SERVICE OUTLET) BOX ("Access through Coin Door inside cabinet, front bottom."): 8A S.B. 110-120V Main Line US / Canada / Japan; 5A S.B. 220-240V Main Line International.

PLAYFIELD FUSES, FLIPPER OR SPECIAL APPLICATION ("Coil Fuses are located under the playfield near assembly."): 3A S.B. 50VDC R. Flipper [BLU-YEL⇆RED-YEL]; 3A S.B. 50VDC L. Flipper [GRY-YEL⇆RED-YEL]; 3A S.B. 50VDC Additional Flipper Coil, if used.; 3A S.B. 50VDC Spcl. Application Coil, if used. Footnote: "For location & more details on fuses, see Sec. 5, Chp. 2."

Printed note: "*Note: The CPU/Sound PCB does not have fuses." Footer: "Stern Pinball®, Inc. ©2008 820-6384-00 Rev. C".

Photo callouts (no part numbers): Inside Coin Door; Playfield Power Interlock Switch; 4-Button Switch Set; Service Outlet (on Power Box), if equiped.; On/Off Switch (Under Cabinet); US / Canada / Japan : 8 Amp 250v Slo-Blo Fuse; International : 8 Amp 250v Slo-Blo Fuse; Transformer on Cabinet Bottom.

## Indiana Jones Tests and Ball Trough Test (PDF page 37, printed Section 3, Chapter 2, Page 17)

Indiana Jones Tests (literal): "To initiate, from the DIAGNOSTICS MENU, select the "INDY" Icon. Ensure the Power Interlock Switch is pulled out when testing with the Coin Door open. This Menu is provided to allow the technician a simple method of testing game specific coils and/or switches, if required.:" Followed by a screen image reading `GAME TEST` (rest of the screen image blank).

Ball Trough Test (literal): "To initiate, from the DIAGNOSTICS MENU, select the "CLR" Icon. Ensure the Power Interlock Switch is pulled out if testing with the Coin Door open. This Menu is provided to allow the technician a simple method of removing the balls from the trough and also, to test functionality of the trough, ensuring proper trough operation. Upon entering Ball Trough Test, you will notice that four switches are already indicated as closed. In the example, the 4-Ball Trough Switches #18, #19, #20 & #21 are shown closed (pinballs at rest in the ball trough). To return to the DIAGNOSTICS MENU, press the Green [ BACK ] Button."

"Press the Black [ SELECT ] Button to eject the ball in the first position Switch #21 (VUK OPTO Trough #1 (R)). Simultaneously, the Dot Matrix Display and the playfield will eject the ball to the Trough Up-Kicker, eject from the Trough Up-Kicker into the Shooter Lane, momentarily closing Switch #23 (Shooter Lane), and is ejected onto the playfield where the technician can easily retrieve the pinball or allow the ball(s) to re-enter the trough to continue Ball Trough Test. The Dot Matrix Display indicates Switch #18 (4-Ball Trough #4 (L)) as open as the remaining three (3) pinballs shift over one (1) position to the right. If the technician allows the ejected pinball to reenter the ball trough, the Dot Matrix Display will indicate Switch #18 as closed. REMINDER: Switch #22 is the stacking OPTO switch; If more than five (5) pinballs are used, the additional switches will be noted. In this game, four (8) pinballs are used and required for proper operation. ***THIS GAME ONLY*** Four (4) of the eight (8) pinballs are automatically fed into the Ark Mech."

(The words "four (8)" are printed exactly so, "four" in red type with "(8)".)

Screen image `TROUGH TEST` shows boxes numbered 17, 18, 19, 20, 21, 22, 23 (17 drawn as an outlined box, 22 outlined and raised, 23 on a ball-trough icon at the right; 18, 19, 20, 21 drawn filled/closed).

"CAUTION! Continuous use off the above test may overheat the Trough Up-Kicker Coil." [sic "off"]

## Switch, coil and flash-lamp test text (PDF pages 34, 35, printed Section 3, Chapter 2, Pages 14-15)

Page 34 (Go To Switch Menu), selected literal text: "Switches are configured in an 4 X 16 Matrix of Rows [ Switch Drives ] and Columns [ Sw. Returns ] with up to 64 possible switches. Dedicated Switches are configured in a 2 X 16 Matrix of Rows [ Dedicated Sw. Drives / Ground ] and Column [ Ded. Switch Returns ] with up to 32 possible dedicated switches (includes the 8 dip switch positions)." "Pressinng the Green [ BACK ] Button (Dedicated Switch D-21), Light Green-Black / Black (GND), will exit Switch Test or Active Switch Test." [sic "Pressinng"]. Switch Test: "In the examples, the 4-Ball Trough Switches #18, #19, #20 & #21 are shown closed (pinballs at rest in the ball trough), along with the Flipper E.O.S. Dedicated Switches D-10 & D-12 (End-of-Stroke Switches are 'normally closed'). If the game has more flippers with E.O.S. Dedicated Switches, CPU Dip Switch Setting other than 1-8 OFF or switches stuck closed, more dots will be indicated". Example screens: `SWITCH TEST NONE`; `SWITCH TEST SELECT LAST SW. D-24 LGN-GRY BLK`. Typical Switch Wiring & Schematic: "Column: Switch Drive Wire J1" `GRN-XXX`; "Blocking Diode ( 1N4004 )"; "Row: Switch Return Wire J6 or J12" `WHT-XXX or TAN-XXX`; terminals N.O. Normally Open Switch Terminal, COM. Common Switch Terminal, N.C. Normally Closed Switch Terminal; "-XXX = Varying Wire Color. See Matrix Grid for color."; Dedicated Switch Schematic: `PNK-XXX, GRY-XXX or LGN-XXX` "Dedicated Switch Input Wire J2, J3 or J13", N.O., COM., `BLACK` "Ground Wire J2-P1/11, J3-P10 or J13-P10".

Page 35 (Go To Coil Menu), selected literal text: "Coils #01 - #16 are typically High Current Coils (although Low Current Coils may be used in these positions & will be noted). Coils #17 - #32 are typically Low Current Coils. Flash Lamps are typically used in positions #25 - #32 (although Flash Lamps may be used in any position and will be noted). Auxiliary Coils may be used in positions #33 - #35." Example screen: `COIL TEST TROUGH UP-KICKER #1 YEL-VIO BRN-BLK`. Typical Coil Wiring & Schematic drawing labels: "I/O PCB Drive Transistor", `Q1`, `J8`, `1`, "I/O Power Driver PCB", `COIL`, "1N4004 DIODE LOCATED ON I/O PWR. DRV. PCB", `BRN-BLK`, `YEL-VIO`, "#1 Trough Up-Kicker 26-1200 Gauge - Turn", "J10-P9/10 I/O PCB +50VDC YEL-VIO HIGH POWER", "Power Voltage Supply 50VDC". Flash Lamps Menu text: "Flash Lamps are typically used in positions #25 - #32 (although Flash Lamps may be used in any position and will be noted)." Example screen `FLASH LAMP TEST FLASH: NAME OF FLASHER #25 ORG BLK-BRN`. Bulb Types used for Flash Lamps: `#906 Bulb (Wedge Base) 165-5004-00`; `#89 Bulb (Bayonet) 165-5000-89-HF`.

## Feature Adjustments continued (PDF page 53, printed Section 3, Chapter 4, Page 33)

Literal entries relevant to mechanisms:

- "#6 MAP SPELL OUT DIFFICULTY : Set to EXTRA EASY, EASY, MEDIUM, HARD or EXTRA HARD. Factory Default = EXTRA EASY."
- "#7 SWORDSMAN DIFFICULTY : ... Factory Default = EXTRA EASY."
- "#8 SWORDSMAN EXTRA BALL AT : Set between 0 - 5. Factory Default = 3. Determines when Extra Ball is lit after completing Cairo Swordsman Hurry-Up Mode X number of times."
- "#9 LIGHT MYSTERY DIFFICULTY : ... Factory Default = MEDIUM."
- "#10 X MARKS THE SPOT DIFFICULTY : ... Factory Default = EXTRA EASY."
- "#11 EXTRA BALL MEMORY : Set to NO or YES. Factory Default = YES."
- "#12 DISABLE TEMPLE OF DOOM MOTOR : Set to YES or NO. Factory Default = NO. Set to YES if the Name coil (Q6) and/or switches (Sw. 52, 53 & 59) are awaiting repair or replacement."
- "#13 DISABLE CAIRO SWORDSMAN MOTOR : Set to YES or NO. Factory Default = NO. Set to YES if the Name coil (Q30) and/or switches (Sw. 63 & 64) are awaiting repair or replacement."
- "#14 DISABLE ARK MOTOR : Set to YES or NO. Factory Default = NO. Set to YES if the Name coil (Q27) and/or switches (Sw. 39, 50 or 51) are awaiting repair or replacement."
- "#15 DISABLE ARK DIVERTER : Set to YES or NO. Factory Default = NO. Set to YES if the Name coil (Q7) and/or switches (Sw. 39, 50 or 51) are awaiting repair or replacement."
- "#16 SHAKER MOTOR (OPTIONAL) : Set to NONE, MINIMAL USE, MODERATE USE or MAXIMAL USE. Factory Default = MODERATE USE. Set to any of the varying "... USES" if an Optional Shaker Motor Kit (SPI Part Number 502-5027-00) was installed correctly in this pinball machine. See the assembly (kit) on the last page of Section 4, Chapter 2 (Blue Pages). Also see Shaker Motor Coil (Q8) in the Coils Detailed Chart Table at the begining of Section 5, Chapter 1 (Yellow Pages)."

## Switch location page (PDF page 7, printed "DR. 5")

Headings: "SWITCH LOCATIONS {Switch Matrix Grid : previous page}". Printed line (blue): "THERE ARE NO SWITCHES LOCATED ON THE BACK PANEL."

Legend, literal: white box = "Switches above Playfield."; black box = "Switches below Playfield."; green box = "OPTO Switch Pairs above."

Drawing annotations (literal): "SW. 50/51 (3D views on pages 80-81)" (red); "SW. 50 furthest away from playfield" (blue); "SW. 52 closest to trough (3D view on Page 77)" (blue); "UNDER P/F" (blue, beside switches 11 and 12 and a second "UNDER P/F" below 12). Dedicated switches drawn as black boxes `D-9`, `D-10`, `D-11`, `D-12`. Numbers 21 and 22 are drawn twice (a green-outlined pair near the right-hand trough/shooter area and a green-outlined pair at the trough). Numbers 39 and 40 are each drawn twice with green fill (OPTO pairs). 50/51 and 52/53 are drawn with yellow outlines. [Per-number box colour (white/black) was not exhaustively read from the drawing; only the legend is transcribed.]

Switch Part Notes (literal): "¥ Yen Coin Switch is 180-5091-00. Part Numbers which start with 515- or 500- include the bracket, target, and/or housing."

"Sw. D-17 Part Note: The Switch is comprised of a Hanger Bracket (535-5319-00) and Contact Wire (535-7563-01) located in the Cabinet."

Also printed on the page: "Typical Switch Wiring & Schematic" (Column Switch Drive Wire J1 `GRN-XXX`; Row Switch Return Wire J6 or J12 `WHT-XXX or TAN-XXX`; Blocking Diode ( 1N4004 )), "Dedicated Switch Schematic" (`PNK-XXX, GRY-XXX or LGN-XXX`, `BLACK` ground wire J2-P1/11, J3-P10 or J13-P10) and "Typical Switch Wiring & Schematic ... with Switch Diode on a Terminal Strip (DOTS)" with "For more about Diode on Terminal Strips (DOTS), see Section 5, Chapter 2, Pages 96-97." and wire labels `ORG-XXX`, `WHT-XXX or TAN-XXX`, `GRN-XXX`, "Jumper ORG-XXX to Row: Switch Return".

## Lamp location page (PDF page 9, printed "DR. 7")

Headings: "LAMP LOCATIONS {Lamp Matrix Grid : previous page}". Printed (blue): "THERE ARE NO CONTROLLED LAMPS LOCATED ON THE BACK PANEL." Legend: white box "Lamps above Playfield."; black box "Lamps below Playfield."

Lamp Part Notes (literal): "#555 Wedge Base (W.B.) Bulb Clear = 165-5002-00. #44 Bayonet Bulb (Heavy Filament) Clear = 165-5000-44-HF." "See Section 4, Chapter 1, Parts Identification & Location, Pages 60-62 for more details on bulbs and corresponding sockets."

Typical Lamp Wiring & Schematic labels: "Row: Lamp Return Wire J12 (Ground) RED-XXX"; "Column: Lamp Drive Wire J13 (18VDC) YEL-XXX"; "#44 Bayonet Base"; "COMMON"; "-XXX = Varying Wire Color. See Matrix Grid for color." Variants "... with Lamp Diode on a Terminal Strip (DOTS)": "Usually when an LED Module is used as a Controlled Lamp for a Pop Bumper." (LED Wedge Base, BLACK, `RED-XXX` to J12-#, `YEL-XXX` to J13-#, I/O PCB) and "Usually when a #555 Bulb is used as a Controlled Lamp for a Spot Light." (#555 Wedge Base, `ORG-XXX`, `YEL-XXX`, CONN.). "For more about Diode on Terminal Strips (DOTS), see Section 5, Chapter 2, Pages 96-97."

Controlled-lamp numbers visible in the drawing (white box = above, black box = below; colour of each box not exhaustively read): 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 41, 42, 43, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 77, 79, 80.

## Coil and flash lamp locations (PDF page 11, printed "DR. 9")

Headings: "COIL & FLASH LAMP LOCATIONS {Coils Detailed ... Table : previous page}". Two drawings: left = underside view, right = top view.

Legend, literal: white box "Coils / Flash Lamps above Playfield."; black box "Coils / Flash Lamps below Playfield."; grey box "Coils / Flash Lamps on Back Panel."; a starburst symbol `#` "Flash"; box "Color" = "Color of Mini-Mars or Flash Lamp Bulb."

Printed (blue): "THERE IS ONE FLASH LAMP LOCATED ON THE BACK PANEL."

Printed note (bottom right): "Coil Q24 is Optional. If either a Coin Meter, Token Dispenser or Knocker (all optional equipment) is required, call Technical Support for more informa- tion, 1-800-542-5377 or 1-708-345-7700."

Starburst (flash lamp) labels read from the top-view drawing (box colour and printed colour tag):

| Flash # | Box colour | Printed tag / note | Count drawn |
| --- | --- | --- | --- |
| 25 | white | Orange | 2 |
| 36 | white | LED | 2 |
| 37 | white | LED | 1 |
| 38 | white | LED | 1 |
| 22 | white | none | 1 |
| 21 | white | Red | 2 (one beside each lower slingshot area) |
| 29 | black | none | 2 |
| 20 | black | none | 1 |
| 19 | black | none | 1 |
| 32 | black | none | 1 |
| 31 | black | none | 3 |
| 23 | black | none | 1 |
| 28 | grey | Yellow | 1 (back panel) |

Non-flash coil numbers drawn as plain boxes (not starbursts): 1, 2, 3, 4, 5 (white box, left side), 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 26, 27. Magenta-outlined boxes: 6 (drawn twice in the underside view, joined by a magenta bar) and 30 (drawn twice in the underside view, joined by a magenta bar; once in the top view). [The meaning of the magenta outline is not stated in the legend; flash numbers 33-35 are not drawn as starbursts.]

Typical Coil Wiring & Schematic repeated (see page 35): `#1 Trough Up-Kicker 26-1200`, `BRN-BLK`, `YEL-VIO`, "J10-P9/10 I/O PCB +50VDC".

## Parts location pages for the playfield (PDF pages 66, 70, 71, 77, 79; printed Section 4, Chapter 1 pages 46, 50, 51, 57, 59)

### PDF page 66 (printed page 46) "Main Playfield Top - Miscellaneous Parts and Brackets"

THE PLAYFIELD: `Main P/F` "P/F Screened w/ Inserts & NO Parts" qty 1, 830-5100-A4; "P/F Complete w/ Inserts & ALL Parts" qty 1, 505-6004-A4-A4.

Selected Misc. Parts, literal: 1 Arch (Black Metal) [ no Forks ] 1, 535-8392-01; 4 Light Cover w/ tabs (Multi-Colors) qty 5, 550-5031-XX ("Replace -XX in the part number with -02 (Red); -06 (Yellow); -10 (Fluor. Orange)"; "Item 4 (over slingshots) is secured by: #6-32 X 1/2" PPH Sems (Zinc) (Qty. 2) (232-5202-00), #6-32 NS Nut (240-5005-00) and #6 Washer (Qty. 3) (242-5001-00)"; "Items also are sec'd by: See Main Ramp Asm. or Back Panel Asm., Pages 84 - 86."); 5A Bmpr. Cap (Orange + Bracket Holes) 1, 550-5057-07-A4; 5B Bumper [Pop] Cap (Multi-Colors) 3, 550-5057-XX ("Replace -XX ... -04 (Green); -05 (Blue); -06 (Yellow)"); 6 Light Reflector (Silver Plst.) REF540N qty 4, 545-5409-01 ("Ordering Note: #555 Wedge Base Bulb (165-5002-00) (Qty. 1/per); Wedge Base Socket (Laydown) (077-5026-01) (Qty. 1/per) (views on Page 62)"); 8 Pinball (Steel) 1-1/16" ø qty 13 (printed in red), 260-5000-00; 12 Bracket, Sakara Stone Support 1, 535-0210-00 ("Item 12 is secured to Item 5A by: #8 X 3/8" PPH MS Ext. Sems (Zc) (Qty. 2) (232-5301-00)"); 13 Bracket, Ark Front Protect 1, 535-0200-00 and Bumper BLUE Pad (3.5" X .75") 1, 626-5083-00; 14 Bracket, Plate (Newton Ball) 1, 535-0197-00 and Wire Form (Newton Ball Retention) 1, 535-0196-00 ("Item 14 is secured under the P/F by: #6-32 T-Nut (Qty. 1) (240-5002-00), #8 Washer (Qty. 1/per pem) (242-5005-00) and #8-32 Nylon Stop Nut (240-5102-00) and is secured above the Playfield by: #6-32 X 1/2" PFH MS (Zinc) (Qty. 1) (237-5918-00)"); 15 Sakara Stone 1, 880-5102-01 ("Item 15 is secured to Item 12 by: #6-32 X 5/8" PPH (Qty. 2) (232-5203-00) and #6 Washer (Qty. 2) (242-5001-00)"); 16 Grail Cup 1, 880-5101-00 ("Item 16 is secured to plastic by: #6-32 X 3/8" PPH MS Ext. Sems (Zinc) (Qty. 1) (232-5201-00) and #6 Washer (Qty. 2) (242-5001-00)").

Playfield drawing page cross-references printed on the layout: "Page 86", "Pages 84-85", "Page 79", "Page 83", "Pages 74-75", "Pages 70-71", "Pages 76-77", "Sakara Stone (Not Shown) secured over Item 12", light-cover colour tags YEL, F. ORG, F. ORG, RED, RED.

### PDF page 70 (printed page 50) "Playfield Top - Flat Rails & Ramp, Wood Rails, Ball Guides and Wire Forms"

FR1 Flat Rail (Full Orbit) 1, 535-0064-00; FR2 (Flat Rail) Bracket, Hole Edge Protect 535-0191-00; FR3 (Flat Rail) Bracket, Ark Front Protect 1, 535-0200-00 + Bumper BLUE Pad 626-5083-00 ("For larger 3D view of above Flat Rail 3, see Page 79, Items A-B."); FR4 Flat Rail (Bottom Arch) 535-8393-00; WR1 Wood Rail 14.563" (Left Top & Bot.) 2, 525-5007-71; WR2 Wood Rail (Right), with notches 1, 525-5679-00; WR3 Wood Rail (Left of Shooter Lane) 1, 525-5682-00; BG1 535-0084-00 Ball Guide (Wire Form, Orbit Left); BG2 535-0085-00 (Orbit Top Rt.); BG3 535-0086-00 (Orbit Bot. Rt.); BG4 535-5356-18 qty 4; BG5 535-5356-22 qty 2; BG6 535-5356-24 qty 5; BG7 535-5356-27 qty 1; BG8 Ball Guide (Return Lane) Plastic 550-5037-01 qty 2; WF1 Wire Form (Newton Ball Retention) 535-0196-00 + Bracket, Plate (Newton Ball) 535-0197-00; WF2 Wire Form (on Item BG8 above) 2, 535-5642-00; WF3 Wire Form on Roll-Under Gate 1, 535-6304-03; WF4 Wire Form on Roll-Under Gate 2, 535-7755-02. Printed note: "Note: Roll-Under Gates on Ramps. For larger 3D views, see page references under WF-4 in the parts table." and "Note: Enter / Exit Scoop (535-7329-01) above Item FR4 is shown for location reference. For a 3D view, see Page 65, Item AP-A."

### PDF page 71 (printed page 51) "Playfield Top - Plastics (Screened & Clear)* Kit, Decals & Mylar** Kits"

Printed: "803-5000-A4 Kit #1 (Plastics*) includes: Plastic Sets (830-6073-XX & 830-6087-00)"; "802-5001-A4 Kit (Mylar) includes: Bumper Area (820-6419-00), Shooter Ramp Exit (820-6429-00), Scoop Exit (820-6430-00); Main Ramp Exit (820-5815-00) and Magnet Area (820-6433-00)"; "803-5001-A4 Kit #2 (Plastics*) includes: Plastic (around Ark) Pieces (545-6328-00 & 545-6328-01)"; "802-5000-A4 Kit (Decals) includes: Decal Set (820-6410-XX)". Mylar labels: "Shooter Ramp Exit", "Bumper Area", "Scoop Exit", "Main Ramp Exit", "*** OPTIONAL *** Magnet Area". Plastic piece tags -00 to -43 and "-KF" key fob (no part-number detail transcribed).

### PDF page 77 (printed page 57) "Playfield Top - Plastic Posts & Spacers & Metal Spacers Continued"

Selected literal item notes: "Item 5 Note: Qty. 2/per on the LED Flash on the Swordsman, in the Skull and Ark, see Section 5, Chapter 4, PCBs, Pages 136-137; Qty. 4 on CPU/Sound PCB."; "Item 8 Note: Qty. 4 on the OPTIONAL Shaker Motor PCB (in Cabinet);"; "Item 13 Note: Qty. 2 on the Swordsman (Bottom) Assembly, see Item 7 on Pages 74-75 to support (offset) the OPTO PCB on the cover bracket."; "Item 11 Note: Qty. 5 on the Lamp X20 PCB under the playfield, see Section 5, Chapter 4, PCBs, Pages 132-135."; "Item 14 Note: Qty. 4 on the Dot Matrix Display (in Backbox);"; "Item 18 Note: Qty. 1 in the Cabinet (Ball Shooter)."; "Item 27 Note: Qty. 1 on the 4-Ball Trough Guide Plate, see Item 11 on Page 65."; Drawing tag: "13 on Swordsman Gate, see Page 75." (Qty. 2, 1/8").

### PDF page 79 (printed page 59) "Playfield Top & Bottom - Rubber Parts Black & Blue Continued"

Printed: "Item A Note: Located below ~ on three (3) assemblies: Left Flipper (Page 66), Right Flipper (Page 67) and Ramp Diverter (Page 73)"; "Item B Note: Located below ~ on four (4) assemblies: 5-Ball Trough (Page 67), Eject (30°) (Page 72), Cairo Swordsman (Page 74) and Scoop (Page 78)" [sic as printed; the 5-Ball Trough assembly is printed on Page 65 in the table of contents]. Drawing shows the four coloured pop-bumper-like domes (green, yellow, orange, blue) and Sakara/ball positions; no further part numbers transcribed.

## Small and large bayonet sockets and bulbs (PDF pages 80 and 81, printed Section 4, Chapter 1, Pages 60-61)

Page 80, "Playfield Top & Bottom - Small Bayonet Sockets & Bulbs (Actual Size)": A #44 Bulb (Clear) Heavy Filament qty 52, 165-5000-44-HF; A #44 Bulb (Amber) Heavy Filament qty 1, 165-5053-03-HF; B LED Module (WHT) (12.8v 20-25mA) Bynt. [no qty], 112-5023-08; C #455 Twinkle Bulb [no qty], 165-5003-00. Sockets with a quantity: 1 2-Lug Staple Down Socket 14, 077-5000-00; 4 2-Lug Stand-Up Socket (Short Brkt.) 39, 077-5223-00; 15 3-Lug Laydown Socket (2 Lugs Bent) 4, 077-5032-00. The other rows (2, 3, 5-14) print no quantity.

Page 81, "Playfield Bottom - Large Bayonet Sockets & Bulbs (Actual Size)": D #89 Bulb Heavy Filament qty 15, 165-5000-89-HF.

| Nr. | LARGE BAYONET SOCKETS | Qty | SPI part |
| --- | --- | --- | --- |
| 1 | 2-Lug Laydown Standard Socket | 2 | 077-5100-00 |
| 2 | 2-Lug Stand-Up Short Socket | 6 | 077-5101-00 |
| 3 | 2-Lug Stand-Up Long Socket | 7 | 077-5102-00 |
| 4 | 2-Lug Stand-Up Rev. Mount Socket | [blank] | 077-5103-00 |
| 5 | 2-Lug Stand-Up Rv. Mnt. Short Socket | [blank] | 077-5106-00 |
| 6 | 2-Lug Straight Leg Socket | [blank] | 077-5107-00 |

Both pages print: "The item type (size / description), the quantity and/or location used, are subject to change without notice. Service Bulletins will anounce any changes, if warranted." [sic]

## Wedge-base sockets and bulbs (PDF page 82, printed Section 4, Chapter 1, Page 62)

Bulbs (#555): E1 #555 Wedge Base Bulb (Clear) qty "58*" 165-5002-00; E2-E5 #555 Wedge Base Bulb (Amber) qty 1, 165-5054-03. "Item E2-E5 Bulb Note: Different Colors available (not used in this game) ~ Red (165-5054-02); Green (165-5054-04); Blue (165-5054-05); Yellow (165-5054-06); * Qty. 20 Item E located on the LAMP X20 PCB, see Sec. 5, Chp. 4, Pages 132-134." E6 LED Module (WHT) (5v - 6.3v) Wedge Base, qty 4, 112-5024-08 ("Item E6 Bulb Note: Typically used with Item 4 Socket in Pop Bumpers."). F #906 Wedge Base Bulb (Clear) 165-5004-00 ("Item F Note: Different Colors available (not used in this game) ~ Red (165-5004-02); Amber (165-5004-03); Blue (165-5004-05); Yellow (165-5004-06)"). Sockets: 1 Wedge Base Socket (Laydown) qty 4, 077-5026-01; 2 Wedge Base Socket (Offset) 077-5029-00; 3 Wedge Base Socket (Laydown GI) 077-5030-00; 4 W.B. Socket (Bumpers/Special App.) qty 5, 077-5206-00; 5a IDC Snap-On Socket (Biege) qty 34, 077-5216-00; 5b IDC Snap-On Socket No Diode (Yel.) 077-5216-01; 5c 5/16" Ht. Bracket (White) qty 34, 545-5760-18; 6 Light Reflector (Silver Plst.) REF540N qty 4, 545-5409-01. Printed: "Item 5a or 5b sockets are secured to the playfield or assembly by Item 5c Plastic Bracket ... Item 5a is a solderless IDC (Insulation Displacement Connection) Socket with a built-in Diode, 1N4003 (112-5003-00) (can be replaced with 1N4001 Diode, 112-5001-00). Item 5b Socket (Yellow) is identical to 5a (Socket) except it does NOT REQUIRE a diode (Flash Lamp usage)." Footer note: "Always replace with same type bulb in original application."

## Major assemblies: table of contents (PDF page 83, printed Section 4, Chapter 2, Page 63)

Literal list (assembly title, assembly number where printed, page):

- Ball Shooter (Plunger) Assembly, 500-6146-00-04 (Top) 64
- Autoplunger Arm Weld Assembly, 500-6091-00; Autoplunger Coil Assembly, 500-6092-03-ND and Shooter Lane Switch Assembly, 500-6096-00 (Bot) 64
- 5-Ball Trough Assembly, 500-6318-25-ND 65 (Associated Parts: Ball Trough Enter/Exit Scoop, 535-7329-01; Steel Balls (1-1/16" ø), 260-5000-00)
- Flipper (Left) Assembly, 500-6543-12-ND 66 (Associated Parts: WHITE Flipper Bat & Shaft Asm., 515-5133-08-06; Large Flipper BLACK Rubber Ring, 545-5277-00)
- Flipper (Right) Assembly, 500-6543-02-ND 67 (same associated parts)
- Slingshot (Left & Right) Assemblies, 500-5849-00-ND (Qty. 2) 68
- Slingshot (Upper Left) Assembly (Coil Rotation), 500-5849-00R-ND and Slingshot (Upper Right) Assembly (Modified Bracket), 500-5849-ND-A4 69
- Right Bumper Top, Bottom & Switch, Individual Parts Only 70
- Left, Top & Bottom Bumper Top, Bottom & Switch, Individual Parts Only 71
- Eject (30°) Assembly, 500-6511-01-ND & Switch Assembly, Individual Parts Only 72
- Ramp Diverter Assembly, Individual Parts Only and Ball Diverter Flag Asm., I.P.O. 73
- Swordsman Motor (Bottom) Assembly, Individual Parts Only 74-75
- Swordsman Gate (Top) Assembly, Individual Parts Only (Bot) 75
- Temple Newton Captive Ball Assembly, 500-7119-NP 76
- Lower Trough & Motor Assembly, Individual Parts Only 77
- Scoop (under Grail) Assembly, Individual Parts Only 78
- Ark (Top) Assembly, Individual Parts Only & Ark Protect, Individual Parts Only 79
- Ark (Bottom) Assembly, Individual Parts Only 80-81
- Magnet Assembly, Individual Parts Only 82
- Shooter Skill Plastic Ramp Assembly, Individual Parts Only 83
- Main Plastic Ramp Assembly, Individual Parts Only 84-85
- Back Panel Assembly, Individual Parts Only 86
- Holy Grail (Cup) Sockets & Bulbs, Individual Parts Only (Top) 87
- Double Switch (Inline & Offset) Bracket Assembly, Individual Parts Only (Bot) 87
- **Optional** Shaker Motor Kit, 502-5027-00 88

(The printed page numbers in this list are the "Section 4, Chapter 2, Page" numbers; PDF page = printed page + 20 within this chapter, as checked for the pages below.)

## Ball Shooter (Plunger), Autoplunger and Shooter Lane Switch (PDF page 84, printed Section 4, Chapter 2, Page 64)

Ball Shooter (Plunger) Assembly, 500-6146-00-04 (Items 1-6): 1 Housing Asm. + Bushings (Item 4) qty 1, 535-5067-02; 2 Rod Assembly (with Black Knob) 1, 515-6557-00; 3 Comp. Spring (Short) (Knob Side) 1, 266-5010-00; 4 Bushing, 3/8" I.D. (Oilite) qty 2, 280-5010-00; 5 Comp. Spring (Long) [GREEN, .035" ø] 1, 266-5001-04; 6 Rubber [Plunger] Tip (Black 50 Duro) 1, 545-5276-00. Ordering Note (literal): "If 500-6146-00-04 is unavailable, order the individual part(s) actually required. ... Identical to 500-6146-00-07 has Comp. Spring [Orange, .038" ø] (266-5001-07) or 500-6146-00-05 has Comp. Spring [Blue, .031" ø] (266-5001-05)."

Autoplunger Arm Weld Asm., 500-6091-00 (Items 1-5): 1 Arm Weld Assembly 1, 515-6526-00; 2 Autoplunger Fulcrum 1, 535-7697-00; 3 Nyliner, 1/4" (Thomson #4I1-FF) qty 2, 545-5423-00; 4 Plunger & Link Assembly 1, 511-5183-00; 5 Compression (Return) Spring 1, 266-5020-00. (ASM. REF. 500-6091-00, Items 1-5)

Autoplunger Coil Assembly, 500-6092-03-ND (Items 6-9): 6 Autoplunger Coil Bracket Assembly 1, 515-6527-00; 7 Coil Retainer Bracket 1, 535-5203-03; 8 Coil, 23-800 [ NO DIODE ] 1, 090-5001-ND ("COIL DOES NOT REQUIRE A DIODE. SEE ⟲ COIL NOTE BELOW FOR DETAILS."); 9 Coil Sleeve 1, 545-5031-00. (ASM. REF. 500-6092-03-ND, Items 6-9). Drawing label on the coil: `23-800 Q2 NO DIODE`; playfield thumbnail label `Q2`.

Shooter Lane Switch Assembly, 500-6096-00 (Items 10-12): 10 Switch (for Shooter Lane) 1, 180-5157-00 ("Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); 11 Switch Mounting Bracket 1, 535-6173-00; 12 Switch Body Protect Plate 1, 535-6539-00. Drawing label on the switch: `SW. 23`.

Printed "Take Note: Coil Note: ⟲ NO DIODE ON LUGS. If replacing with a coil of the same gauge and turn & it has a diode on it, remove it before using."

## 5-Ball Trough Assembly (PDF page 85, printed Section 4, Chapter 2, Page 65)

Title (literal): "5-Ball ‡ Trough Assembly, 500-6318-25-ND (Items 1-13) and Associated Parts: See Parts Table Below." Ordering note (red): "Identical to 500-6318-15 with exceptions, see note below Item 13 (Parts Table)."

| Nr. | Part | Qty | SPI part |
| --- | --- | --- | --- |
| 1 | Ball Trough Outhole Mounting Bracket | 1 | 515-6580-01 |
| 2 | Coil Mounting Bracket | 1 | 535-7330-01 |
| 3 | Coil Retaining Bracket | 1 | 535-5203-03 |
| 4 | Coil, 26-1200 [ NO DIODE ] | 1 | 090-5044-ND |
| 5 | Coil Sleeve (Short) (Formost #10-7077) | 1 | 545-5076-01 |
| 6 | Steel & Nylon Plunger Assembly | 1 | 515-7309-01 |
| 7 | Compression (Return) Spring | 1 | 266-5020-00 |
| 8 | Rubber Bumper (Grommet) | 1 | 545-5105-00 |
| 9 | Micro Switch (Roller Actuator, Lite-Force) | 4 (printed red) | 180-5119-02 |
| 10 | Switch Body Protect Plate | 4 (printed red) | 535-6539-00 |
| 11 | Ball Trough Ball Guide Plate | 1 (printed red) | 535-7801-00 |
| 12 | Dual OPTO TRANS Board Assembly | 1 | 515-0173-00 |
| 13 | Dual OPTO REC Board Assembly | 1 | 515-0174-00 |

Printed notes: Item 9 "requires: Heat Shrink Tubing 1/8" ø PUI-24 (Qty. 1"/per) (605-5006-00). Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."; Items 12 & 13: "Items 12 & 13 are secured by: #6-32 X 5/8" HWH Swg (Ser) Zc (Qty. 3/per) (237-5976-04). For Individual Items use: Dual OPTO Transmitter Board (Qty. 1) (520-5173-00), Dual OPTO Receiver Board (Qty. 1) (520-5174-00), OPTO PCB Tube Spacer (Brass) (Qty. 3/per) (530-5308-02) and OPTO PCB Rubber Grommet (Qty. 3/per) (545-5518-00)"; Ordering Note: "If 500-6318-25-ND is unavailable, order the individual part(s) actually required. This assembly is identical to 500-6318-15-ND, -14 or -24 except for the quantity of Items 9 & 10 (Qty. 4/per on 5-Ball Trough) and Item 11, required when a Magnet Mech. is used in the game (this game it is required). -ND means no diode on Item 4, Coil, 26-1200."

Associated parts (not included): AP-A Ball Trough Enter / Exit Scoop Rev C, 1, 535-7329-01 ("secured to the playfield by: #8 X 1/2" SHWH AB (Zinc) (Qty. 4) (234-5101-00)"); AP-B ‡ Steel Balls (1-1/16" ø), qty "4+4", 260-5000-00. Printed (red): "‡ THIS GAME ONLY"; "AP-B Note: Install [ 8 ] Pinballs into the 5-Ball Trough. [ 4 ] Pinballs will autoload into the Ark Assembly."; sticker image "INSTALL 8 BALLS 4 BALLS WILL AUTO FEED TO ARK -05". Special Note: "Item AP-A, Ball Trough Enter / Exit Scoop, 535-7329-01 (not included with the 5-Ball Trough Assembly and Item 11, required when a Magnet Mech. is used), is shown floating above and rotated slightly for clarity." [partly read].

Drawing labels: switches `SW. 17`, `SW. 18`, `SW. 19`, `SW. 20` on the trough rail, in this order from the end away from the up-kicker coil toward it (four roller switches, qty 4 for item 10); optos `SW. 22`, `SW. 21` on the board marked `520-5174-00 REC` and on the other-side board `520-5173-00 TRANS` (`SW. 22`, `SW. 21`, `LED1`, `LED2`); coil label `26-1200 Q1 NO DIODE`; playfield thumbnail label `Q1`. Printed: "Item 12, Dual OPTO TRANS (Transmitter) Board, 515-0173-00, is mounted on the other side of the Trough Assembly, in line with Item 13, Dual OPTO REC (Receiver) Board, 515-0174-00, using same hardware." Cable: "Cable Wiring Harness 036-5508-04; 3-Pin Connector 045-5007-03; 12-Pin Connector 045-5007-12". Coil Note: "NO DIODE ON LUGS. If replacing with a coil of the same gauge and turn and it has a diode on it, remove it before using." and "For a break-down of parts of Items 12 & 13, Dual OPTO TRANS & REC Boards (515-0173-00 and 515-0174-00), see Section 5, Chapter 4, PCBs, Page 103."

## Ark (Top) Assembly (PDF page 99, printed Section 4, Chapter 2, Page 79)

Title (literal): "Ark (Top) Assembly, Individual Parts Only (Items 1-8)". Red line: "The Ark Lid opens and closes by the Ark (Bottom) Assembly on the next pages."

| Nr. | ARK (TOP) PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 1 | Frame (Housing), Ark Frame | 1 | 515-7687-00 |
| 2 | Ark Base (incl. threaded barrel nuts) | 1 | 880-5100-01 |
| 3 | Ark Lid (880-5100-00*) with Hinges | 1 | 511-5108-00 |
| 4 | Hinge | 2 | 390-5044-00 |
| 5 | PCB, LED Flash X2 | 2 | 520-5289-00 |
| 6 | Kit #2: Plastics | 1 | 803-5001-A4 |
| 7 | Bracket, Blue Rubber Pad | 1 | 535-0200-00 |
| 8 | Blue Pad (Rubber Bumper) | 1 | 626-5083-00 |

Printed notes: "Item 1 is secured under the playfield by: #8 Washer (Qty. 4) (242-5005-00) and #8-32 Nylon Stop Nut (Qty. 4) (240-5102-00)"; "Item 2 is secured to Item 1 by: #8-32 X 1/2" PPH MS (Zinc) (Qty. 4) (237-5602-00)"; "Note: The Ark Lid is not available without hinges; however, hinges can be ordered separately."; "Item 4 is sec'd to Item 3 by: #8-32 X 1/4" PPH MS (Zinc) (Qty. 2/per) (232-5300-00); Items 3 & 4 are sec'd to Item 1 by: #8-32 X 1/2" PPH MS (Zc) (Qty. 2/per) (232-5302-00)"; "Item 5 is secured to Item 1 by: #6-32 X 1/2" PPH MS (Zinc) (Qty. 2/per) (237-5502-00) and 1/4" Self Retaining Plastic Spacer (White) (Qty. 2/per) (254-5007-02)"; "Note: For a 3D View, Schematic & Wiring, see Section 5, Chapter 4, PCBs, Pages 136-137."; "Item 6 is secured to Item 1 by: #6-32 X 3/8" PPH MS (Zinc) (Qty. 4) (237-5501-00). Note: Individual Plastics (includes 545-6328-00 Top Plate and 545-6328-01 Front (Not Shown)) are not available individually, ordering of kit is required."; "(ASM. REF. ONLY 500-7117-00, Items 1-6)"; Item 7: "Item 1 is sec'd above the P/F with the Front Plastic (see Item 6 above) by: Post [Hex Base] #6-32 Tap // #10-32 Thread (Qty. 2) (530-5332-01), Bumper BLACK Post Sleeve (Tall) (Qty. 2) (545-5308-00), #10 Washer (Qty. 2) (242-5005-00) and #10-32 Nylon Stop Nut (Qty. 2) (240-5203-00). Front Plastic mounted atop the posts (see Item 13, Page 52) by: #6 X 1/2" PPH T25 (Qty. 2) (237-5880-02) and #6 Washer (Qty. 2) (242-5001-00)"; Item 8: "Item 2 is secured to Item 1 by: #8-32 X 5/16" PPH MS (Zinc) (Qty. 2) (237-5613-00) and #8 Washer (Qty. 2) (242-5005-00)"; "(ASM. REF. ONLY 511-5130-00, Items 7-8)". Drawing labels: two `Q37 Flash` callouts at the LED Flash PCBs (item 5, qty 2/per).

## Ark (Bottom) Assembly (PDF pages 100-101, printed Section 4, Chapter 2, Pages 80-81)

Heading (literal, both pages): "Ark (Bottom) Assembly, Individual Parts Only (Items 1-6)" (page 81 "... Continued"). Red line: "Opens and closes the Ark Lid (previous page / Page 79), emptying the four (4) pinballs into play."

| Nr. | ARK (BOTTOM) PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 1 | Bracket, Motor Mount (Ark Slider) | 1 | 535-0143-00 |
| 2 | Motor & Gear Box without Conn. | 1 | 041-5107-00 |
| 3 | Crank Arm Asm. Weldment | 1 | 515-7678-00 |
| 4 | Connector Arm | 1 | 545-6324-00 |
| 5 | Ark Slider Block (Elevator) Assembly | 1 | 511-5103-00 |
| 5A | Frame Weldment | 1 | 515-7679-00 |
| 5B | Platform | 1 | 535-0146-00 |
| 5C | Glide Plate (White Nylon) | 2 | 545-6325-01 |
| 5D | Lid Lift White Cap | 2 | 545-6327-00 |
| 6 | Micro Switch (1-1/4" Actuator) | 2 | 180-5010-04 |

Printed notes: Item 1 "is secured below the P/F by: #8-32 X 3/4" SHWH Swage Ser. (Zinc) Wax (Qty. 4) (237-5975-02) into #8-32 T-Nut (Qty. 4) (240-5101-00)"; Item 2 "Item 17 is sec'd to Item 16 by: #10-32 X 1" PPH MS Sems (Zinc) (Qty. 4) (232-5406-00) Use Loctite 243 Motor with Connector use 511-5120-00. Motor Specs.: 24VDC Reversible Model #7000D-DCM 12 RPM 35MM (.63" Shaft) RoHS"; Item 3 "is secured onto the Motor Shaft (Item 2) by: #8-32 X 1/4" Socket Set Scr. Cup Pt. (Qty. 1) (237-6130-00) and is secured to the Connector Arm (Item 4) by: Retaining Ring, 1/4" ø (Qty. 1) (270-5002-00)"; Item 4 "is secured to Item 5 (5A bottom) by: Clevis Pin (Qty. 1) (251-5033-00) and Retaining Ring, 1/4" ø (Qty. 1) (270-5002-00). Note: Clevis Pin may include Retaining Ring."; Item 5C "secured to Item 5B by: #8-32 X 3/8" PFH 82° U'cut MS (Qty. 2/per) (237-6030-00)"; Item 5D "secured to Item 5A by: #4-40 X 1/4" PFH MS (Black) (Qty. 1/per) (237-5983-00). Note: Items 5A & 5B may not be available individually, ordering of assembly required."; Item 6 "Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00). Item 6 is secured to Item 1 by: Switch Body Protect Plate (Qty. 1/per) (535-6539-00), #2-56 X 1/2" Uns. Serr. HWH #4 Head TR3 Black (Qty. 2/per) (237-5937-02)"; "(ASM. REF. ONLY 500-7118-00, Items 1-6)". Drawing labels: the motor is labelled `Q27 Motor`; the two micro switches are labelled `SW. 51` (upper) and `SW. 50` (lower); playfield thumbnail label `Q27`.

## Magnet Assembly (PDF page 102, printed Section 4, Chapter 2, Page 82)

Title: "Magnet Assembly, Individual Parts Only". Coil drawing label (literal): `Q3 NO DIODE`, `511-5065-ND (090-5042-00 + Conn. No Diode)`, `22-650`, "6" 18G" (two leads), connector label `045-5004-03 1 X 3 .093" CONNECTOR MALE LUGS 2 EA. 18GA 055-5023-09`. Other parts as labelled: `515-7683-00 THREADED BUSHING / CORE WELD ASSEMBLY`; `530-5320-00 THREADED CORE PLUG`; `240-5315-00 3/4-16 HEX NUT`. Printed instructions: "THREADED CORE PLUG ADJUSTMENT To prevent playfield wear and tear, ensure the threaded core plug is level with the playfield!" (three small diagrams captioned "not over", "not under", "flush & level") and "Once flush & level with the playfield, apply Loctite 243 to the threads and tighten the hex nut up to the bushing." Playfield thumbnail label `Q3`.

## Shooter Skill Plastic Ramp Assembly (PDF page 103, printed Section 4, Chapter 2, Page 83)

Title: "Shooter Skill Plastic Ramp Assembly, Individual Parts Only (Items 1-9)".

| Nr. | SHOOTER RAMP PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 1® | Shooter Plastic Ramp & Flap Riveted Asm. | 1 | 510-5063-00 |
| 2 | Transceiver OPTO PCB Asm. with 15" Leads | 2 | 500-6775-01 |
| 3 | Mini-Jewel Plastic Post (Clear) | 1 | 550-5052-01 |
| 4 | Gate, Switch & Sign Bracket | 1 | 535-6303-02 |
| 4 | Wire Form (for above gate) | 1 | 535-6304-03 |
| 5 | Micro Switch | 1 | 180-5087-00 |
| 6‡ | Kit #1: Plastics (incl. 830-6087-00) | 1 | 803-5000-A4 |
| 7 | #555 Wedge Base Bulb (Clear) | 1 | 165-5002-00 |
| 8 | Wedge Base Socket (Laydown) | 1 | 077-5026-01 |
| 9 | Light Reflector (Silver Plastic) | 1 | 545-5409-01 |

Printed notes: "Application Note: Pairs required per switch and an OPTO Transceiver Amplifier PCB (520-5239-01). See Section 5, Chapter 4, (Yellow Pages) PCBs, Pages 130 - 131."; Item 2 "is secured to Item 1 by: #6 X 3/8" PPH (Zinc) Type-25 (Qty. 2/per) (237-5880-02)"; Item 5 "Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00). Item 5 is secured to Item 4 by: Switch Body Protect Plate (Qty. 1/per) (535-6539-00) and #2-56 X 1/2" Uns. Serr. HWH #4 Head TR3 Black (Qty. 2/per) (237-5937-02)"; Item 4 "is secured to Item 1 by: #6 X 1/2" PPH Sems MS Ext. (Zinc) (Qty. 2) (232-5202-00) and #6-32 Nylon Stop Nut (Qty. 2) (240-5005-00)"; "(ASM. REF. ONLY 511-5148-00, Items 4-5)"; "(ASM. REF. ONLY 500-5110-00, Items 1-5 + 6‡ : ordering of Plastics Kit required)"; "Take Note: "R" indicates Item noted is secured with rivet(s) as listed." Drawing labels: `SW. 39` (three positions: the two OPTO transceivers, item 2, drawn at the ramp and a third `SW. 39` at the exit, item 2) and `SW. 49` (item 5 micro switch on item 4 gate); `G.I.` labels beside items 7-9 (bulb, socket, reflector).

## Holy Grail (Cup) Sockets & Bulbs and Double Switch Bracket (PDF page 107, printed Section 4, Chapter 2, Page 87)

Holy Grail (Cup) Sockets & Bulbs, Individual Parts Only (Items 1-6), table "GRAIL (CUP) PARTS": 1 Holy Grail (Cup) Molded Plastic 1, 880-5101-00; 2 Wedge Base Socket (Special App.) 1, 077-5206-00; 3 #555 Wedge Base Bulb (Amber) 1, 165-5054-03; 4 3-Lug Laydown Socket (2-Lugs Bent) 1, 077-5032-00; 5 #44 Bulb (Amber) Heavy Filament [quantity cell blank], 165-5053-03-HF; 6 Kit #1: Plastics (includes -33) 1, 803-5000-A4. Notes: "Item 1 is secured to Item 6 by: #6-32 X 3/8" PPH Sems (Zinc) (Qty. 3) (232-5201-00) and #6 Washer (Qty. 2) (242-5001-00)"; "Item 4 is secured to Item 6 by: #4-40 X 1/2" PPH MS Sems (Zinc) (Qty. 1) (237-5813-00), Black Rubber Ring O.D. 7/16" (Qty. 1, between socket bracket and plastic) (545-5348-17) and #4-40 Nylon Stop Nut (240-5303-00)"; "Note: Individual Plastics (830-6073-XX & 830-6087-00) are not available individually, ordering of kit is required."; "(ASM. REF. ONLY 511-5125-33, Items 1-6 ‡ : ordering of Plastics Kit required)". Drawing labels: `LAMP 80` (item 3, #555 amber bulb in the cup) and `LAMP 73` (item 5, #44 amber bulb, on the plate under the cup), `LP. 80`. Printed: "Diode on Terminal Strip under the playfield. See Section 5, Chapter 2, Playfield Wiring, Pages 96-97."

Double Switch (Inline & Offset) Bracket Assembly, Individual Parts Only (Items 1-3), table "X2 SWITCH PARTS": 1 Bracket, Double-Switch Inline 1, 535-0178-00; 2 Micro Sw. Inline Wire (DA3 Ch. DA3A-BWDF) 1, 180-5178-00; 3 Micro Switch Offset Wire (HP 951560-00) 1, 180-5179-00. Notes: "Item 1 is secured below by: #8 X 1/2" SHWH AB (Zinc) (Qty. 2) (234-5101-00)"; "Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."; "Items 2 & 3 are sec'd to Item 1 by: Switch Body Protect Plate (Qty. 1/per) (535-6539-00) and #2-56 X 1/2" Uns. Serr. HWH #4 Head TR3 Black (Qty. 2/per) (237-5937-02)"; "(ASM. REF. ONLY 500-5112-00, Items 1-3)". Drawing labels: `SW. 61` (offset wire switch, item 3) and `SW. 62` (inline wire switch, item 2).

## Slingshot (Lower Left & Right) Assemblies (PDF page 88, printed Section 4, Chapter 2, Page 68)

Title (literal): "Slingshot (Lower Left & Right) Assemblies, 500-5849-00-ND (Qty. 2) (Items 1-9)". (The contents page calls this "Slingshot (Left & Right) Assemblies".)

| Nr. | SLINGSHOT PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 1 | Slingshot Bracket Assembly | 1/per | 515-5339-01 |
| 2 | Coil Retaining Bracket | 1/per | 535-5203-03 |
| 3 | Coil, 23-800 [ NO DIODE ] | 1/per | 090-5001-ND |
| 4 | Coil Sleeve | 1/per | 545-5031-00 |
| 5 | Plunger & Link Assembly | 1/per | 515-5338-00 |
| 6 | Compression (Return) Spring | 1/per | 266-5020-00 |
| 7 | Slingshot Stack (Blade) Switch | 2/per | 180-5054-00 |
| 8 | Switch Body Protect Plate | 2/per | 535-5045-00 |
| 9® | Riveted Arm & Tip Assembly | 1/per | 515-5340-01 |

Printed notes: "Item 1 is secured below the playfield by: #8 X 1/2" SHWH AB (Zc.) (Qty. 3) (234-5101-00)"; "Item 2 is secured to Item 1 by: #8-32 X 3/8" PPH MS (Sems) (Qty. 2) (232-5301-00)"; "COIL DOES NOT REQUIRE A DIODE. SEE ⟲ COIL NOTE BELOW FOR DETAILS."; Item 5 "For Individual Items use : Plunger 2" Lg. (530-5025-01), Plunger Link (545-5293-00) and Roll Pin 1/8" ø x 5/8" Lg. (251-5008-00) The Plunger Link is secured to the Riveted Arm by: Retaining Ring, 1/4" ø Shaft (Qty. 1) (270-5002-00)"; Item 7 "Only 1 of the 2 Switches has a Diode (1N4004) (112-5003-00). See Note Below on Drawing. Can be replaced with (1N4001) (112-5001-00)."; "Items 7 & 8 are secured to Item 1 by: #6-32 X 5/8" HWH Swage (Qty. 4) (237-5976-04)"; Item 9 "For Individual Parts use (requires drilling out rivet & rereviting) : Arm (515-5341-01), Kicker Tip (545-5216-01) and Rivet, 1/8" ø x 1/4" Lg. (249-5003-00). The Riv. Arm is secured to Item 1 by: Retaining Ring, 1/4" ø Shaft (Qty. 1) (270-5002-00)". Ordering Note (literal): "If 500-5849-00-ND is unavailable, order the individual part(s) actually required. This assembly is identical to 500-5849-00R-ND with the exception of Item 3, which has the coil rotated as shown in the drawing on the next page. This assembly is identical to 500-5849-ND-A4 with the exception of Item 1, which is modified to fit the space constraints in this game only."

Drawing labels: coil label `23-800 Left, Q17 Rt., Q18 NO DIODE`; "LEFT SW. 26 (Qty. 2)" (two switch callouts) and "RIGHT SW. 27 (Qty. 2)"; "Switch Diode Wiring Note:" left: "Cathode Side to Lug of Short Blade (WHT Jumper to 2nd Switch)"; "Anode Side to Middle Lug (TAN-RED)"; "Lug of Long Blade (GRN-RED & WHT Jumper to 2nd Switch)"; right: "Cathode Side to Lug of Short Blade (WHT Jumper to 2nd Switch)"; "Anode Side to Middle Lug (TAN-ORG)"; "Lug of Long Blade (GRN-RED & WHT Jumper to 2nd Switch)"; "Diode on 1 Switch Only"; "Diode 1N4004"; views "Front View Slingshot (Left)" and "Rear View Slingshot (Right)"; playfield thumbnail labels `Q13`, `Q14`, `Q17`, `Q18` [as printed on the thumbnails; Q13/Q14 are the upper slingshots shown on the next page]. Page 69 (Upper Left / Upper Right slingshot assemblies 500-5849-00R-ND and 500-5849-ND-A4) is not among the pages provided and is not transcribed.

## Upper Slingshot Assemblies (PDF page 89, printed Section 4, Chapter 2, Page 69)

"Slingshot (Upper Left) Assembly (Coil Rotation), 500-5849-00R-ND (Items 1-9)", "Identical to the Slingshot (Lower Left & Right) Assemblies, except for the rotated Coil (Item 3)." Table: 1-2 "See Previous Page (Identical Parts)" 1/per; 3 Coil, 23-800 [ NO DIODE ] ROTATED 1/per, 090-5001-ND; 4-9 "See Previous Page (Identical Parts)" 1/per. "Ordering Note: If 500-5849-0R-ND is unavailable, order the individual part(s) actually required." Drawing labels: "UPR. LT. SW. 46 (Qty. 2)" on item 7 twice, one blade switch at each side of the kicker; coil `23-800 Upr. Lt, Q13 NO DIODE`; "Switch Diode Wiring Note: Cathode Side to Lug of Short Blade (WHT Jumper to 2nd Switch)", "Anode Side to Middle Lug (TAN-BLUE)", "Lug of Long Blade (GRN-ORG & WHT Jumper to 2nd Switch)"; "Diode 1N4004"; "Diode on 1 Switch Only".

"Slingshot (Upper Right) Asm. (Modified Bracket), 500-5849-ND-A4 (Items 1-9)", "Identical to the Slingshot (Lower Left & Right) Assemblies, except for modified Bracket (Item 1)". Table: 1 Slingshot Modified Bracket Asm. 1/per, 515-5339-01-A4; 2-9 "See Previous Page (Identical Parts)" 1/per. Drawing labels: "UPR. RT. SW. 47 (Qty. 2)" on item 7 twice, one at each side of the kicker; coil `23-800 Upr. Rt., Q14 NO DIODE`; the same wiring note with "Anode Side to Middle Lug (TAN-VIOLET)" and "Lug of Long Blade (GRN-ORG & WHT Jumper to 2nd Switch)"; "Diode 1N4004"; "Diode on 1 Switch Only". Playfield thumbnail labels `Q13`, `Q14` (circled), `Q17`, `Q18`.

## Right Bumper Top, Bottom & Switch and Sankara Stone (PDF page 90, printed Section 4, Chapter 2, Page 70)

Title (literal): "Right Bumper Top, Bottom & Switch, Individual Parts Only (Items 1-18) and Sankara Stone Individual Parts Only (Items 19-23)".

BUMPER TOP PARTS: 1-4 "See Next Page (Identical Parts)" 1, "See Next Page"; 5 Bumper Skirt (Switch Actuator) Modified (printed red) 1, 545-5607-02 (the -02 printed red); 6-7 "See Next Page (Identical Parts)". Note: "The Top & Bottom Assemblies are secured together by hardware noted in Item 4."

BUMPER BOTTOM PARTS: 8-9 "See Next Page (Identical Parts)"; 10 Coil, 26-1200 [ND] ROTATED LUGS DOWN (printed red) 1/per, 090-5044-ND ("COIL DOES NOT REQUIRE A DIODE. SEE ⟲ COIL NOTE ABOVE FOR DETAILS."); 11-15 "See Next Page (Identical Parts)". Red note: "Note: Coil shown assembled with coil lugs down (-04A Configuration) which is required in one location. (ASM. REF. 515-6459-04A-ND (Qty. 1), Items 8-15)". Drawing label: "515-6459-04A-ND Coil Configuration Shown (coil lugs down)"; coil label `26-1200 Q12 NO DIODE`; thumbnail: "Q12 configuration shown on this page. Q9, Q10 & Q11 configuration shown on the next page." with `Q9`, `Q10`, `Q11`, `Q12`.

BUMPER SWITCH PARTS: 16-18 "See Next Page (Identical Parts)" 1; "Can substitute Item 17 with 180-5015-05"; "(ASM. REF. 515-6459-09/R (Qty. 1), Items 16-18)". Drawing labels: "SPOON SWITCH ACTUATOR INCLUDED WITH ITEM 17", `RIGHT SW. 33`.

SANKARA STONE PARTS: 19 Bumper Cap (Orange) Modified 1, 550-5057-07-A4 ("Item 19 is secured Item 3 by: #4 X 3/4 Phillip Round 25 (Zinc) (Qty. 2) (237-5873-00)"); 20 Bracket, Mounting Bulb & Stone 1, 535-0210-00 ("Item 20 is secured Item 19 by: #6-32 X 3/8" PPH Sems (Zinc) (Qty. 1) (232-5201-00) and #6 Washer (Qty. 2) (242-5001-00)"); 21 2-Lug Stand-Up Short Socket 1, 077-5101-00 ("Item 21 is secured Item 20 by: #6-32 X 3/8" PPH Sems (Zinc) (Qty. 1) (232-5201-00) and #6 Washer (Qty. 1) (242-5001-00)"); 22 #89 Bulb Heavy Filament 1, 165-5000-89-HF ("(ASM. REF. 511-5117-00 (Qty. 1), Items 19-22)"); 23 Sankara Stone (Molded) 1, 880-5102-01 ("Item 23 is secured by Item 20 by: #6-32 X 5/8" PPH MS Ext Sems (Zc) (Qty. 2) (232-5203-00) and #6 Washer (Qty. 2) (242-5001-00)"). Drawing labels: `FLASH Q22` (item 22 bulb; also "FLASH Q22" on the photograph of the stone), `LAMP 63 (RIGHT)` (item 1), `AP-23`, "12" Wire leads fed through playfield." Printed "DOTS: The Lamp Diode, 1N4004, is not located on the socket (nor included). it's located on a Terminal Strip under the playfield. See Section 5, Chapter 2, Playfield Terminal Strips.., Pgs. 96-97, for more details."

## Left, Top & Bottom Bumper Top, Bottom & Switch (PDF page 91, printed Section 4, Chapter 2, Page 71)

Title (literal): "Left, Top & Bottom Bumper Top, Bottom & Switch Individual Parts Only (Items 1-18) and Associated Part: See Parts Table Below."

BUMPER TOP PARTS: 1 LED Module (WHT) (6.3v) Wedge Base, 1 (printed red), 112-5024-08; 2 Wedge Base Socket 1 (red), 077-5206-00; 3 Bumper Body 1/per, 545-5197-00 ("Item 3 is secured above the P/F by: #5 X 7/8" PRH AB (Zinc) (Qty. 2/per) (237-5826-00)"); 4 Ring Assembly 1/per, 515-5085-00 ("Item 4 is secured by: #6-32 Nylon Stop Nut (Qty. 2/per) (240-5005-00)"); 5 Bumper Skirt (Switch Actuator) 1/per, 545-5607-00; 6 Bumper Skirt Compression Spring 1/per, 266-5048-00; 7 Bumper Base 1/per, 545-5195-00; "(ASM. REF. 515-6459-01L (Qty. 3), Items 1-7; 515-6459-01L-A4 (Qty. 1), Items 5 Diff.)". "The Top & Bottom Assemblies are secured together by hardware noted in Item 4."

BUMPER BOTTOM PARTS: 8 Plunger 1/per, 530-5348-00; 9 Compression (Return) Spring 1/per, 266-5047-00; 10 Coil, 26-1200 [ NO DIODE ] 1/pe[r], 090-5044-ND; 11 Coil Sleeve 1/per, 545-5031-00; 12 Fiber Yoke 1/per, 545-5609-00; 13 Metal Yoke 1/per, 535-7346-00; 14 Metal Yoke Stop 1/per, 535-7347-00 ("Item 14 is secured by: #6-32 X 1/4" HWH Swage (Serr.) Zinc (Qty. 2/per) (237-5976-01)"); 15 Coil Bracket Welded Assembly 1/per, 515-5939-00 ("Item 15 is secured below the playfield by: #6-32 X 1-3/16" Spiral Fin Shank (Qty. 3/per) (237-5957-00) and #6-32 Nylon Stop Nut (Qty. 3/per) (240-5005-00)"); "Note: Coil shown assembled with coil lugs down (-04A Configuration) which is required in one location. (ASM. REF. 515-6459-04-ND (Qty. 3), Items 8-15)".

BUMPER SWITCH PARTS: 16 Switch Bracket 1/per, 535-7342-00 ("Item 16 is secured by: #8 X 1/2" HWH AB (Zinc) (Qty. 2/per) (234-5101-00)"); 17 Bumper Stack (Blade) Switch Assy. 1/per, 180-5015-04 ("Included with Item 17 : Spoon Switch Actuator (545-5610-02). Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."); 18 Switch Body Protect Plate 1/per, 535-7344-00 ("Items 17 & 18 are secured by: #6-32 X 3/4" HWH Swage (Serr) Zc. (Qty. 2) (237-5976-05)"; "Can substitute Item 17 with 180-5015-05"; "(ASM. REF. 515-6459-09/R (Qty. 3), Items 16-18)").

ASSOCIATED PART(S) (not included): AP-A Bumper Cap (Green, Blue & Yellow) 1/per, 550-5057-XX ("Note: Replace -XX with -04 Green; -05 Blue; -06 Yellow (-07 Orange; -07-A4 Org. Modified)"; "Item AP-A is secured Item 3 by: #4 X 3/4 Phillip Rnd. 25 (Zinc) (Qty. 2/per) (237-5873-00)"). Drawing labels: "AP-A YELLOW (TOP) GREEN (LEFT) BLUE (BOTTOM) ORANGE (RIGHT)"; "LAMPS 60 (LEFT) 61 (TOP), 62 (BOT.)"; switch labels "LEFT TOP BOT." = `SW. 30`, `SW. 31`, `SW. 32`; coil label `26-1200 09-Q10` [as printed, "Q9-Q10"]; "12" Wire leads fed through playfield."; DOTS note as on page 70.

## Eject (30°) Assembly (PDF page 92, printed Section 4, Chapter 2, Page 72)

Title (literal): "Eject (30°) Assembly, 500-6511-01-ND (Items 1-8) and Associated Parts: See Parts Table Below". Printed line: "Ball is stopped in the Eject Hole and kicked out into the upper Slingshots in the Map Room."

| Nr. | 30° EJECT PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 1 | Mounting Bracket 30° Eject (Left) | 1 | 535-8932-02 |
| 2 | Coil Retaining Bracket | 1 | 535-5203-03 |
| 3 | Coil, 26-1200 [ NO DIODE ] | 1 | 090-5044-ND |
| 4 | Coil Sleeve (Short) (Formost #10-7077) | 1 | 545-5076-01 |
| 5 | Spring Washer (17/32" ID X 3/4" X 1") | 1 | 269-5002-00 |
| 6 | Plunger (with Nylon Tip) Assembly | 1 | 515-7197-00 |
| 7 | Compression (Return) Spring | 1 | 266-5020-00 |
| 8 | Rubber Bumper (Grommet) | 1 | 545-5105-00 |
| AP-A | Switch (Eject) Assembly (not included) | 1 | 500-6520-01 |

Notes: "Item 1 is secured below the P/F by: #8 X 1/2" SHWH AB (Zinc) (Qty. 2) (234-5101-00)"; "Item 2 is secured to Item 1 by: #8-32 X 1/4" PPH MS (Sems) (Qty. 2) (232-5300-00)"; "Ordering Note: If 500-6511-01-ND is unavailable, order the individual part(s) actually required."; AP-A "For Individual Items use : Switch Bracket (535-6173-00), Micro Switch (180-5186-01), Switch Body Protect Plate (535-6539-00), Diode 1N4004 (112-5003-00), #2-56 X 1/2" Unslt Serr HWH #4 Hd TR3 Black (Qty. 2) and (237-5937-02) #2-56 Hex Nut (Qty. 2) (240-5301-00). Bracket secured to P/F by: #8 X 1/2" SLT HWH AB (Zinc) (Qty. 2) (234-5101-00)". Drawing labels: coil `26-1200 Q26 NO DIODE`; switch `SW. 45`; "Nylon Plunger Tip"; playfield thumbnail `Q26`.

## Ramp Diverter Assembly (PDF page 93, printed Section 4, Chapter 2, Page 73)

Title (literal): "Ramp Diverter Assembly, Individual Parts Only (Items 1-15, A & B)".

| Nr. | RAMP DIVERTER PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 1 | Diverter Base Plate Kit (Left) | 1 | 511-5161-00 |
| 2 | Flipper Bat Bushing (White Plastic) .25" ø I.D. | 1 | 545-5070-00 |
| X | "Item 3 skipped to keep item numbers in-line with flipper parts." | | |
| 4 | Spring Return Brkt. (LEFT) | 1 | 535-7354-01 |
| 5 | Diverter Flag Return Spring | 1 | 265-5035-00 |
| 6 | Coil Stop Bracket Sub-Assembly | 1 | 515-6308-01 |
| 7 | Spring Washer (17/32" ID X 3/4" X 1") | 1 | 269-5002-00 |
| 8 | Coil Support Bracket | 1 | 535-7356-00 |
| 9 | Coil, 23-1500 [ NO DIODE ] YEL-GRN | 1 | 090-5062-ND |
| 10 | Coil Sleeve | 1 | 545-5388-00 |
| 11 | Deflector Pad (Bumper) | 1 | 545-5428-00 |
| 12 | Flipper Plunger & Link Sub-Asm. | 1 | 515-6304-03 |
| 13 | Crank Bar (Pawl) | 1 | 530-5070-02 |
| 14® | Switch Actuator (LEFT) Sub-Assy. | 1 | 515-7257-01 |
| 15 | Set Screw: #10-32 X 3/4" Socket Hd. | 2 | 237-6144-00 |
| 12-15 | order Items 12 through 15 assembled: Plunger, Ling & Crank (Left) Asm. | 1 | 515-7203-01 |
| A | Shaft, Ball Diverter | 1 | 530-6533-00 |
| B | (Bracket) Flag, Diverter | 1 | 535-0140-00 |

Printed notes (literal excerpts): Item 1 "is secured below by: #8 X 1/2" SHWH AB (Zinc) (Qty. 6) (234-5101-00). Ordering Note : Individual Part (535-0138-00) is not prethreaded, ordering of the kit is recommended which will include the Securing Hardware for Items 2, 3, 6 & 8."; Item 9 "COIL DOES NOT REQUIRE A DIODE. SEE ⟲ COIL NOTE BELOW FOR DETAILS."; Item 13 "requires: Bushing, .192" ø ID X .312" ø OD X .195" (Qty. 1) (530-5139-00)"; Item 14 "For Individual Items use : Actuator & Spring Bracket (LEFT) (535-9038-01) and ® Switch Actuator (White Plastic) (545-5612-00) and is secured to the Bracket by: Rivet, 1/8" ø X 1/4" Lg. (249-5003-00) Order Note: White Plastic Piece not required this assembly."; Item 15 "requires: #10-32 Nylon Stop Nut (Qty. 1) (240-5203-00) Flipper Link Side Only and #10 Split Lock Washer (Qty. 1) (244-5003-00) Switch Actuator Side Only Tool required for Item 15: 5/32" or 4mm Allen Wrench"; Item A "secured through Item 2 by: Retaining Ring, 1/4" ø Shaft (Qty. 1) (270-5002-00)"; Item B "secured to Item A by: #6-32 X 1/4" PFH 82° U-Cut (Zinc) (Qty. 2) (237-5871-00)"; "(ASM. REF. 511-5100-00, Items A & B incl. hardware)"; "(ASM. REF. 500-7115-00, Items 1-15)"; red note: "Take Special Note: "R" indicates Item noted is secured with rivet(s) as listed. Items 12-15 are identical to the Flipper Plunger, Ling & Crank (Left Style Asm.), FRP2. This assembly does not require the riveted White Plastic Switch Actuator; however, if you order the replacement assembly, it will be included and will not interfere with its' operation." Drawing labels: coil `23-1500 Q7 NO DIODE`; "Reference Service Bulletin 152 for additional information on Items 12 & 14."; playfield thumbnail `Q7`. (No switch number is printed on this page.)

## Swordsman Motor (Bottom) Assembly, drawings (PDF page 94, printed Section 4, Chapter 2, Page 74)

Title: "Swordsman Motor (Bottom) Assembly, Individual Parts Only (Items 1-16) [ Parts Table on the next page. ]". Drawing labels (literal): motor `Q30 Motor` (two views); "Ref. A: Item 8 (Drive Shaft) secures to Item 17 (Bracket Weldment) on the next page."; "Ref. A: Retaining Ring, 1/4" [11] (Not Shown) used here to secure Swordsman Mounting Weldment [17] on next page."; `SW. 63`; `SW. 64` with `(OPTO)`; "Retaining Ring, 3/16" [14] (secures spring); Retaining Ring, 1/4" [11] (1 on each side of bushing)"; "Apply Lithium Grease to teeth on Cam [15]."; "Set Screw 1/4" Cup Pt. same for the Cam [15] and Ratchet Weldment [3]. Use 5/64" Allen Wrench."; "Qty. 2 1/8" Spacers (Not Shown), offset the OPTO PCB [6]."; "Use Loctite 243 on Motor Mounting Screws."; "Attach Spring end here"; yellow decal text: "MOTOR USED ON THIS ASSEMBLY SPI PART NUMBER 041-5103-02 SYNC. MOTOR 24VAC 50/60HZ 3W CW 10/12RPM (RoHS COMPLIANT) ENSURE SET-SCREW ALIGNS INTO HOLE ON THE FLAT PART OF THE MOTOR SHAFT"; playfield thumbnail `Q30`.

## Swordsman Motor (Bottom) and Gate (Top) parts (PDF page 95, printed Section 4, Chapter 2, Page 75)

"Swordsman Motor (Bottom) Assembly, Individual Parts Only (Items 1-16) Continued [ Drawing Views on the previous page. ]"

| Nr. | SWORDSMAN BOT. PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 1 | Bracket, Motor Mount | 1 | 515-7690-00 |
| 2 | "Flipper" Bushing (White Plastic) .25" ø I.D. | 1 | 545-5070-00 |
| 2M | "Flipper" Bushing (White Plastic) Modified | 1 | 545-5070-03 |
| 3 | Ratchet Weldment, Driven Teeth 360° | 1 | 515-7689-00 |
| 4 | Motor & Connector | 1 | 511-5063-02 |
| 5 | Micro Switch (Roller Actuator, Lite-Force) | 1 | 180-5119-02 |
| 6 | OPTO "U" Interuptor PCB | 1 | 520-5251-00 |
| 7* | Spacer, 1/8" X 3/8" O.D. X .175" I.D. | 2 | 254-5000-19 |
| 8 | Drive Shaft | 1 | 530-6534-00 |
| 9 | Bracket, Cover | 1 | 535-0186-00 |
| 10 | Rubber Bumper (Grommet) | 1 | 545-5105-00 |
| 11 | Retaining Ring, 1/4" ø Shaft | 3 | 270-5002-00 |
| 12 | Washer (White Nylon) .252" I.D. X .472" | 1 | 242-5072-01 |
| 13 | Spring (Extension) | 1 | 265-5035-01 |
| 14 | Retaining Ring, 3/16" Shaft | 1 | 270-5001-00 |
| 15 | Motor Cam Weldment | 1 | 515-7688-00 |
| 16 | Fiche Paper (Insulator) | 1 | 545-6268-00 |
| * | Relay & Connector | 1 | 500-6700-00 |

Printed notes: Item 2 "is secured to Item 1 by: #6 X 3/8" HWH Swage Ser. (Zinc) (Qty. 3) (237-5976-02)"; Item 2M "is secured under the P/F by: #6 X 5/8" SHWH AB (Zinc) (Qty. 3) (234-5002-00)"; Item 3 "is secured by Item 11 and: #8-32 X 1/4" Set Screw Cup Pt. (Qty. 1) (237-6130-00) Tool Required: 5/64" Allen Wrench"; Item 4 "is sec'd to Item 1 by: #6-32 X 1/4" PPH MS Ext. Sems (Zinc) (Qty. 2) (232-5200-00) Use Loctite 243 Motor Only (No Conn.) Ref. Only 041-5103-02, shaft modified with hole. Motor Specifications: 24VAC 50/60Hz 3W 12 RPM CW RoHS"; Item 5 "Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00). Item 5 is secured to Item 1 by: Switch Body Protect Plate (535-6539-00) and #2-56 X 1/2" Uns. Serr. HWH #4 Head TR3 Black (Qty. 2) (237-5937-02)"; Item 6 "Note: For a 3D View, Schematic & Wiring, see Section 5, Chapter 4, PCBs, Page 129."; Items 6 & 7 "are secured by: #4-40 X 3/8" PPH Sems Blk Zinc (Qty. 2) (237-5997-00)"; Item 8 "READ REFERENCE (REF.) A NOTE."; Item 9 "is sec'd to Item 1 by: #6-32 X 1/4" PPH MS Ext. Sems (Zinc) (Qty. 4) (232-5200-00)"; Item 11 "required on Item 8 (Drive Shaft) @ Item 2 (Bushing) on both sides and the shaft top with the Gate Mounting Weldment above the playfield."; Item 15 "is secured by Item 11 and: #8-32 X 1/4" Set Screw Cup Pt. (Qty. 1) (237-6130-00) Tool Required: 5/64" Allen Wrench Ensure Set Screw aligns into hole (see decal)."; "(ASM. REF. ONLY 511-5115-00, Items 1-16)"; Relay & Connector "Note: For Wiring, see Section 5, Chapter 1, Backbox Wiring, Page 91."; "An asterisk (*) indicates item(s) are not noted in the pictorials."

"Swordsman Gate (Top) Assembly, Individual Parts Only (Items 17-20)", red line: "Item 1 (Gate Mounting Weldment) secured to Item 8 (Drive Shaft) above the playfield." [as printed; the item is numbered 17 in the table].

| Nr. | SWORDSMAN TOP PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 17 | Bracket, Mounting Weldment (Gate) | 1 | 515-7686-00 |
| 18 | Swordsman Molded Gate | 1 | 880-5103-00 |
| 19 | Bracket, Mounting (LED Flash PCB) | 1 | 535-0215-00 |
| 20 | PCB, LED Flash X2 | 1 | 520-5289-00 |

Printed notes: Item 17 "is secured: Retaining Ring, 1/4" ø Shaft (Qty. 1) (270-5002-00) and Socket Head Screw #8-32 X 3/8" Zinc (237-5897-00) Tool Required: 9/64" Allen Wrench READ REFERENCE (REF.) A NOTE."; Item 18 "is secured to Item 17 by: #6-32 X 3/8" PPH Sems (Zinc) (Qty. 3) (232-5201-00)"; Item 19 "is secured to Item 18 by: #6-32 X 3/8" PPH Sems (Zinc) (Qty. 2) (232-5201-00) and #6 Washer (Qty. 2) (242-5001-00)"; Item 20 "is secured to Item 18 by: #6-32 X 5/8" PPH Sems (Zinc) (Qty. 2) (232-5203-00) Note: For a 3D View, Schematic & Wiring, see Section 5, Chapter 4, PCBs, Pages 136-137."; "(ASM. REF. ONLY 511-5119-00, Items 17-20)"; "(ASM. REF. ONLY 511-5135-00, Items 19-20 Only)". Drawing labels: `Q27 Flash` beside the LED flash PCB; "Qty. 2" with a yellow 19 beside the screws that secure item 19 (a fastener count, not two brackets) [as printed "Q27 Flash"; recorded literally, not interpreted. Note the Feature Adjustments page (PDF page 53) names Q27 as the Ark motor coil and Q30 as the Cairo Swordsman motor coil]; "Ref. A"; "Retaining Ring, 1/4" (270-5002-00) and Ref. A: Socket Head Screw #8-32 X 3/8" Zinc (237-5897-00) used to secure Item 17 onto Item 8 (Drive Shaft) of the bottom assembly. Use 9/64" Allen Wrench."

## Temple Newton Captive Ball Assembly (PDF page 96, printed Section 4, Chapter 2, Page 76)

Title (literal): "Temple Newton Captive Ball Assembly, 500-7119-NP (Items 1-13) and Associated Part: Kit #1, Plastics (includes -05), 803-5000-A4 (Item AP-A)". Red line: "Ref. B: Item 11 (Linkage) secures to Item 17 (Driver Disc) on the next page."

| Nr. | CAPTIVE BALL PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 1 | Bracket, Hinge Channel | 1 | 535-0190-00 |
| 2 | Platform (for Captive Pinballs) | 1 | 535-0152-00 |
| 3 | Hinge Block (White Nylon) | 1 | 545-6341-00 |
| 4 | Hinge Pin | 1 | 530-6536-00 |
| 5A | Stand-Up 1/2" Target & Sw. (Orange) | 1 | 515-7581-07 |
| 5B | Bracket, Target Mntg. (Unique App.) | 1 | 535-0156-00 |
| 5C | Target Switch Back Plate | 1 | 535-9823-01 |
| 5D | Foam Pad (Adh.) Small // see Apdx. I | 1 | 626-5029-00 |
| 6 | Bracket, Sidewall (Left Side) | 1 | 535-0154-00 |
| 7 | Bracket, Sidewall (Right Side) | 1 | 535-0154-01 |
| 8 | Blue Pad (Rubber Bumper) | 2 | 626-5082-00 |
| 9 | Bracket, Blue Pad Retainer | 2 | 535-0155-00 |
| 10 | Bracket, Pinball Deflector | 1 | 535-0153-00 |
| 11 | Linkage (Clutched) (White Nylon) | 1 | 545-6326-01 |
| 12 | Wireform Weldment | 1 | 515-7680-00 |
| 13 | Steel Ball (1-1/16" ø) | 2 | 260-5000-00 |
| AP-A | Kit #1: Plastics (includes -05) | 1 | 803-5000-A4 |

Printed notes: Item 1 "is secured above the playfield by: #8-32 X 1" PFH MS (Zinc) (Qty. 2), #8 Washer (Qty. 2) (242-5005-00) and #8-32 Nylon Stop Nut (Qty. 2) (240-5102-00)"; Item 3 "is secured to Items 2, 6 & 7 by: #8-32 X 1" PFH MS (Zinc) (Qty. 2) and #8-32 Nylon Stop Nut (Qty. 2) (240-5102-00) and secured with Item 4 into Item 1."; 5A "Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."; "Items 5A-5D are secured to Item 2 by: #6-32 X 3/8" PFH 82° Undercut MS (Zinc) (Qty. 2) (237-6030-00)"; "(ASM. REF. ONLY 500-7120-07, Items 5A-5D + hardware)"; Items 6 & 7 "are secured to Item 1 by: #6-32 X 1/4" PPH Sems MS Ext. (Zinc) (Qty. 1/per side) (232-5200-00)"; "Item AP-A (Plastic) is secured to Items 6 & 7 by: #6-32 X 1/4" PPH Sems MS Ext. (Zinc) (Qty. 2/per side) (232-5200-00)"; Items 8 & 9 "are secured to Items 6 & 7 by: #4-40 X 1/4" PFH MS (Black) (Qty. 3/per side) (237-5983-02)"; Item 10 "is secured to Item 7 (Right Side) by: #8-32 X 1/4" PPH Sems MS Ext. (Zinc) (Qty. 1) (232-5300-00) and secured to Item 2 by: #6-32 X 1/4" PFH 82° Undercut (Zinc) (Qty. 2) (237-5871-00) and secured to Item 6 by: See securing hardware for Item 11."; Item 11 "is secured to Item 6 (Left Side) through the small hole by: #8 Washer (Qty. 2, 1 each side, see graphic) (242-5005-00) and #8-32 X 3/16" X 1/4" Shoulder Screw (Qty. 1) (237-6192-00) READ REFERENCE (REF.) B NOTE."; Item 12 "is secured to Item 2 by: #8-32 X 1/2" PFH 82° MS (Qty. 2) (237-6165-08)"; "(ASM. REF. ONLY 500-7119-NP, Items 1-13 DOES NOT INCLUDE PLASTIC COVER)" and "(ASM. REF. ONLY 500-7119-00, Items 1-13 + AP-A ‡ : ordering of Plastics Kit required)". Red note: "Ref. B: Mount to the Driver Disc [17] on the next page with a #8 Washer (242-5005-00) and Retaining Ring, 3/16" (270-5001-00)". Drawing labels: `SW. 59` (at the target switch, item 5A-5D stack); playfield thumbnail labels `Q6` and `Q4`. No coil/motor spec is printed on this page.

## Lower Trough & Motor Assembly (PDF page 97, printed Section 4, Chapter 2, Page 77)

Title (literal): "Lower Trough & Motor Assembly, Individual Parts Only (Items 14-20)". Red line: "Ref. B: Item 11 (Linkage) on the previous page secures to Item 17 (Driver Disc)."

| Nr. | TROUGH & MOTOR PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 14 | Bracket, Ball Trough Weldment | 1 | 515-7682-00 |
| 15 | Bracket, Motor Mounting | 1 | 535-0158-00 |
| 16 | Motor & Connector | 1 | 511-5063-00 |
| 17 | Driver Disc Weldment | 1 | 515-7681-00 |
| 18 | Micro Switch (Roller Actuator, Lite-Force) | 2 | 180-5119-02 |
| 19 | Micro Switch (HAPP #95-1128-00) | 1 | 180-5183-00 |
| 20 | Switch Insulator (Fiche Paper) | 3 | 545-6141-01 |
| * | Relay & Connector | 1 | 500-6700-00 |

Printed notes: Items 14 & 15 "are secured under the playfield by: #10 X 1/2" HWH A (Zinc) (Qty. 4, 1 per tab) (237-5817-00) Item 14 is secured to Item 15 by: #8 Washer (Qty. 2) (242-5005-00) and #8-32 Nylon Stop Nut (Qty. 2) (240-5102-00)"; Item 16 "is sec'd to Item 15 by: #6-32 X 1/4" PPH MS Ex. Sems (Zc.) (Qty. 2) (232-5200-00) Use Loctite 243 Motor Only (No Connector) Reference Only 041-5103-01. Motor Specifications: 24VAC 50/60HZ 3W 12 RPM CW RoHS"; Item 17 "is secured onto Item 16 Motor Shaft by: Washer, 1/4" X 7/16" X 1/32" (Qty. 1) (242-5012-00) and #8-32 X 1/4" Set Screw Cup Pt. (Qty. 1) (237-6130-00) Tool Required: 5/64" Allen Wrench READ REFERENCE (REF.) B NOTE."; Item 18: "Switch has a Diode (1N4004) (112-5003-00). Can be replaced with (1N4001) (112-5001-00)."; Item 19: "Switch has a Diode (1N4004) on a Terminal Strip. See Sec. 5, Chp. 2, P/F W., Pages 96-97."; "Items 18 & 19 are secured to Items 14 & 15 by: Switch Body Protect Plate (Qty. 1/per) (535-6539-00) and #2-56 X 1/2" Uns. Serr. HWH #4 Head TR3 Black (Qty. 2/per) (237-5937-02)"; "(ASM. REF. ONLY 500-7121-00, Items 14-20)"; Relay & Connector "Note: For Wiring, see Section 5, Chapter 1, Backbox Wiring, Page 91."; "An asterisk (*) indicates item(s) are not noted in the pictorials."

Drawing labels: `SW. 12` (item 19 micro switch at the trough/ramp bracket; "Diode on Terminal Strip under the playfield. See Section 5, Chapter 2, Playfield Wiring, Pages 96-97."); `SW. 52` and `SW. 53` (the two item 18 micro switches beside the driver disc, with item 20 insulators); motor label `Q6 Motor` (two views); "Ref. B: Mount to the Linkage [11] on the previous page with a #8 Washer (242-5005-00) and Retaining Ring, 3/16" (270-5001-00)"; "Qty. 2 per 15"; "Connector Not Shown for clarity."; playfield thumbnail `Q6` and `Q4`.

## Scoop (under Grail) Assembly (PDF page 98, printed Section 4, Chapter 2, Page 78)

Title (literal): "Scoop (under Grail) Assembly, Individual Parts Only (Items 1-10)".

| Nr. | SCOOP PARTS | Qty | SPI part |
| --- | --- | --- | --- |
| 1 | Bracket, Scoop Weldment | 1 | 515-7361-00 |
| 2 | Coil Retaining Bracket | 1 | 535-5203-03 |
| 3 | Coil, 24-940 [ NO DIODE ] | 1 | 090-5036-ND |
| 4 | Coil Sleeve (Short) (Formost #10-7077) | 1 | 545-5076-01 |
| 5 | Spring Washer (17/32" ID X 3/4" X 1") | 1 | 269-5002-00 |
| 6 | Plunger Assembly | 1 | 515-5000-02 |
| 7 | Compression (Return) Spring | 1 | 266-5020-00 |
| 8 | Rubber Bumper (Grommet) | 1 | 545-5105-00 |
| 9 | Micro Switch (HAPP #95-1128-00) | 1 | 180-5183-00 |
| 10 | Bracket, Hole Protect | 1 | 535-0191-00 |

Printed notes: Item 1 "is secured below the P/F by: #8 X 1/2" SHWH AB (Zinc) (Qty. 4) (234-5101-00)"; Item 2 "is secured to Item 1 by: #8-32 X 1/4" PPH MS (Sems) (Qty. 2) (232-5300-00)"; Item 3 "COIL DOES NOT REQUIRE A DIODE. SEE ⟲ COIL NOTE BELOW FOR DETAILS."; Item 9 "Switch has a Diode (1N4004) on a Terminal Strip. See Sec. 5, Chp. 2, P/F W., Pages 96-97." and "Item 9 is secured to Item 1 by: Switch Body Protect Plate (Qty. 1/per) (535-6539-00), #2-56 X 1/2" Uns. Serr. HWH #4 Head TR3 Black (Qty. 2/per) (237-5937-02) and #2-56 Hex Nut (Qty. 2) (240-5301-00)"; "(ASM. REF. ONLY 500-6774-01, Items 1-9)"; Item 10 "is secured to under the playfield by: #6 X 1/2" HWH AB (Zinc) Red (Qty. 3) (234-5001-02)". Drawing labels: coil `24-940 Q4 NO DIODE`; switch `SW. 11`; "Spring Washer Between Items 2 & 3"; "Large end of spring on coil side."; "Diode on Terminal Strip under the playfield. See Section 5, Chapter 2, Playfield Wiring, Pages 96-97."; playfield thumbnail `Q6`, `Q4`. No printed text describes the scoop's motion.

## Backbox I/O Power Driver Board, Coils Q1-Q32 detailed wiring (PDF page 111, printed Section 5, Chapter 1, Page 91)

Heading (literal): "Backbox I/O Power Driver Board (Coils Q1-Q32) Detailed Wiring Diagram. Partial View (520-5249-00)". Side text: "For complete and detailed schematics of the Connectors, Coils, Flash Lamps, Bridges and Fuses noted below, see the I/O Power Driver PCB (Sheets 1 & 2 of 4) in Section 5, Chapter 4, Printed Circuit Boards (PCBs)." Bottom notes: "Note: Coil Diodes (1N4004) are integrated on the I/O Power Driver PC Board."; "ALL FUSES RATED 250V SLO-BLO. I/O FUSE CHART INFO IN BACKBOX & PAGE DR. 1"; "Q15-Q16 & Q27: These Coil Fuses are located under the playfield NEAR the assembly, see Sec. 5, Chp. 2, P/F Wiring." [sic "Q27" as printed]; yellow box: "#33 - #35 Note: If this game is equiped with an optional Ticket Dispenser & Meter, see the end of Sec. 5, Chapter 4 for wiring information. Ensure Std. Adj. 56, Ticket Dispenser = YES."

Connector blocks and transistor groups, as printed: J6 "FLASH LAMPS or LOW CURRENT SOLENOIDS" `J6 Q25-Q32 TIP122 (110-0067-00)` with `J6: P1-8`, `+20VDC`, pins 1-8, key at 9, pin 10 `BRDG2 / F10` (`J6-P10 J7-P1 FUSE F10`); J7 "LOW CURRENT SOLENOIDS or FLASH LAMPS" `J7 Q17-Q24 TIP122 (110-0067-00)` with `J7: P1-9`, pins 1-10 (key at 5), `Q17..Q24`; J8 "HIGH CURRENT SOLENOIDS" `J8 Q1-Q8 STP22NE10L (110-0106-00)` with `J8: P1-9` `+50VDC`, pin 2 keyed; J9 "HIGH CURRENT SOLENOIDS" `J9 Q9-Q16 STP22NE10L (110-0106-00)` with `J9: P1-9` `+50VDC`, pin 3 keyed.

Per-output table as printed (transistor / connector pin as listed on the drawing; wire colour pair is the printed label beside the pin; load text is the printed label):

| Q | Pin | Wire (printed) | Printed load |
| --- | --- | --- | --- |
| Q25 | J6-1 | BLK-BRN | #25 Flash: Ramp (X2) — "#89 (Clear) X2" |
| Q26 | J6-2 | BLK-RED | #26 Map Eject — coil 26-1200 |
| Q27 | J6-3 | BLK-ORG | #27 Ark Motor — motor symbol `M`, "511-5120-00"; fuse "1/4A S.B. 250V SLO-BLO" in series; wire BRN-WHT |
| Q28 | J6-4 | BLK-YEL | #28 Flash: Backpanel LT — "#89 (Clear) X1" |
| Q29 | J6-5 | BLK-GRN | #29 Flash: Ark Front — "#89 (Clear) X1" |
| Q30 | J6-6 | BLK-BLU | #30 Swords. Motor / Relay (wire BLK-BLU to relay pin 2 "DRIVE") |
| Q31 | J6-7 | BLK-VIO | #31 Flash: Bumper (X3) — "#89 (Clear) X3" |
| Q32 | J6-8 | BLK-GRY | #32 Flash: Crusade — "#89 (Clear) X1" |
| (J6-10 / J7-1) | | | "ORG 20VDC LOW POWER", "BRN 20VDC LOW POWER" |
| Q17 | J7-2 | VIO-BRN | #17 Left Slingshot — coil 23-800 |
| Q18 | J7-3 | VIO-RED | #18 Right Slingshot — coil 23-800 |
| Q19 | J7-4 | VIO-ORG | #19 Flash: Temple of Doom — "#89 (Clear) X1" |
| Q20 | J7-6 | VIO-WHT | #20 Flash: Raiders — "#89 (Clear) X1" |
| Q21 | J7-7 | VIO-GRN | #21 Flash: Slingshot (X2) — "#89 (Clear) X2" |
| Q22 | J7-8 | VIO-BLU | #22 Flash: Sankara Stone — "#89 (Clear) X1" |
| Q23 | J7-9 | VIO-VIO | #23 Flash: Kingdom — "#89 (Clear) X1" |
| Q24 | J7-10 | VIO-GRY | #24 Optional Coil (e.g. Meter) — "OPTIONAL", "RED 5VDC", "J16-P4>8 I/O PCB +5VDC RED POWER OUT" |
| Q1 | J8-1 | BRN-BLK | #1 Trough Up-Kicker (4-Ball) — coil "25-1240 or 26-1200" |
| Q2 | J8-3 | BRN-RED | #2 Auto Launch (Shooter) — coil 23-800 |
| Q3 | J8-4 | BRN-ORG | #3 Ark Magnet — "22-650", "BLK BLK CONNECTOR" |
| Q4 | J8-5 | BRN-YEL | #4 Grail Scoop Eject — coil 24-940 |
| Q5 | J8-6 | BRN-GRN | #5 Ball Stop (Ramp) — coil 32-1800 |
| Q6 | J8-7 | BRN-BLU | #6 Temple Motor / Relay (wire BRN-BLU to relay pin 2 "DRIVE") |
| Q7 | J8-8 | BRN-VIO | #7 Ark Diverter (Ramp) — coil 23-1500 |
| Q8 | J8-9 | BRN-GRY | #8 Shaker Motor (Optional) — "OPTIONAL" |
| Q9 | J9-1 | BLU-BRN | #9 Left Pop Bumper — coil 26-1200 |
| Q10 | J9-2 | BLU-RED | #10 Top Pop Bumper — coil 26-1200 |
| Q11 | J9-4 | BLU-ORG | #11 Bottom Pop Bumper — coil 26-1200 |
| Q12 | J9-5 | BLU-YEL | #12 Right Pop Bumper — coil 26-1200 |
| Q13 | J9-6 | BLU-GRN | #13 Left Slingshot (Top) — coil 23-800 |
| Q14 | J9-7 | BLU-BLK | #14 Right Slingshot (Top) — coil 23-800 |
| Q15 | J9-8 | ORG-GRY | #15 (Lower) Left Flipper — coil 22-1080; "GRY-YEL" fuse side |
| Q16 | J9-9 | ORG-VIO | #16 (Lower) Right Flipper — coil 22-1080; "BLU-YEL" fuse side; "3A S.B. 250V SLO-BLO" |

[Pin numbers beside each row were read from the pin column of the drawing; pins 2 on J8 and 3 on J9 are marked "[ 2 KEY ]" / "[ 3 KEY ]" in the printed key brackets, and J6 "[ 9 KEY ]", J7 "[ 5 KEY ]". The coil on #3 is labelled "22-650"; the shaker is described under the optional kit.] Power labels printed: "+50VDC VIO-YEL J10-P8 FUSE F7 I/O PCB" and "+50VDC YEL-VIO J10-P9/10 FUSE F8 I/O PCB HIGH POWER"; "RED-YEL 50VDC J10-P6/7 I/O PCB +50VDC RED-YEL VOLTAGE OUTPUTS"; "J16-P4>8 I/O PCB +5VDC RED POWER OUT".

Optional shaker: "SHAKER MOTOR order 502-5027-00 SM Kit"; box "P6 [ J1 ] P2 Shaker Motor PCB P3 [ J2 ] P2" (green); "+12VDC" with a motor `M`, wires BLUE and RED; "J17-P7 I/O PCB +12VDC +16VAC RED-WHT TRANS- FORMER"; "More Shaker Motor details in the Cabinet Wiring Diagram on Page 100."

### Relay and motor wiring (right side of the same page)

Box heading (red, literal): "Relay with Wiring + Conn. 500-6700-00 (Qty. 2) for: Temple Captive Ball Target Up/Down Motor and Swordsman Open/Close Motor (above Map Room)".

Two identical relay drawings. Upper one (Swordsman, tied to Q30):

- "PICKER RELAY #PC113-2C-C1-24D-LD COIL 24VDC 12A 250VAC/28VDC 10A 277VAC 1/2HP 125VAC". Relay contact terminals: 1 N.C. 2; 3 N.O. 4; 5 COMM 6; coil terminals 7 and 8 ("DRY ... +28") with a flyback diode drawn across the coil.
- "Metal Oxide Varistor 47Z7 Red 14mm 150-5010-00" connected from the COMM (5/6) side to the N.O. (4) side.
- Relay-to-connector wires: pin 7 `VIO` to connector pin 2; pin 8 `BRN` to connector pin 1; COMM/varistor side `BLK-ORG` to connector pin 4; N.O./varistor side `WHT` to connector pin 3. (Contact terminals 1 N.C. and 2 are drawn without wires.)
- Four-pin connector below the relay: pin 2 `DRIVE`, pin 1, pin 4, pin 3 "SWITCHED AC". Outbound wires: pin 2 `BLK-BLU` "DRIVE" (to Q30, J6-6), pin 1 `BRN` ("BRN 20VDC" bus), pin 4 `BLK-ORG` to "J11-P2 FUSE F5 I/O PCB +48VDC BLK-ORG AC VOLTAGES", pin 3 `WHT` "SWITCHED AC" to the motor connector pin 1.
- Motor connector pin 2 is fed from "J10-P1 FUSE F6 I/O PCB +24VAC YEL-BLK VOLTAGE OUTPUTS"; the motor leads are `BLUE` and `BLUE` (connector pins 2 and 1) to the yellow `M`.
- "SYNCRONOUS MOTOR 24VAC 50/60HZ 12 RPM 3W CLOCKWISE (041-5103-02)"; "Motor with Wiring + Conn. 511-5063-02"; "Q30 = 041-5103-02 *".

Lower one (Temple, tied to Q6): identical, with connector pin 2 `BRN-BLU` "DRIVE" (to Q6, J8-7) and "BRN 20VDC" on pin 1; "SYNCRONOUS MOTOR 24VAC 50/60HZ 12 RPM 3W CLOCKWISE (041-5103-00)"; "Motor with Wiring + Conn. 511-5063-00"; "Q6 = 041-5103-00 *".

Printed footnote: "*Note: The "-00" motor is identical to the "-02" motor with the following important exception : The "-02" has a divet hole on the flat portion of the motor shaft to keep the Set-Screw in place (due to the space restraints under the playfield, the motor has to be mounted upside-down in this Swordsman Assembly)."

No LED flash board wiring is on this page.

## Backbox board layout wiring, driver connectors (PDF page 112, printed Section 5, Chapter 1, Page 92)

"Backbox Board Layout Wiring Diagram", I/O POWER DRIVER PC BOARD (S.A.M. System) 520-5249-00. Coil and flash-lamp drive connectors and the transformer connector J17 only; the page's other connectors are not transcribed.

| Pin | J8 HIGH CURRENT SOLENOIDS | J9 HIGH CURRENT SOLENOIDS | J7 LOW CURRENT SOLENOIDS | J6 FLASH LAMPS | J17 POWER FROM THE TRANSFORMER |
| --- | --- | --- | --- | --- | --- |
| 1 | BRN-BLK | BLU-BRN | BROWN +20VDC | BLK-BRN | RED 8VAC |
| 2 | KEY | BLU-RED | VIO-BRN | BLK-RED | GRY 19VAC |
| 3 | BRN-RED | KEY | VIO-RED | BLK-ORG | GRY-GRN 19VAC |
| 4 | BRN-ORG | BLU-ORG | VIO-ORG | BLK-YEL | RED 8VAC |
| 5 | BRN-YEL | BLU-YEL | KEY | BLK-GRN | GRY-WHT GND |
| 6 | BRN-GRN | BLU-GRN | VIO-YEL | BLK-BLU | WHT-RED 16VAC |
| 7 | BRN-BLU | BLU-BLK | VIO-GRN | BLK-VIO | RED-WHT 16VAC |
| 8 | BRN-VIO | ORG-GRY | VIO-BLU | BLK-GRY | BLU-WHT 13VAC |
| 9 | BRN-GRY | ORG-VIO | VIO-BLK | KEY | BLU-WHT 13VAC |
| 10 | [no pin] | [no pin] | VIO-GRY | ORANGE +20VDC | [no pin] |

(J7 pin 6 is `VIO-YEL` here; the coil chart and PDF page 111 print `VIO-WHT` for the same Q20 pin.)

## General Illumination Circuit Detailed Wiring Diagram (PDF page 113, printed Section 5, Chapter 2, Page 93)

Headings (literal): "Section 5 Chapter 2 of 4 — Playfield Wiring"; "General Illumination Circuit Detailed Wiring Diagram"; "Partial View I/O Power Driver PCB (520-5249-00)"; "Below: Bottom of Playfield shown as if leaning up against the Backbox." Bulb note: "* G.I. Bulb quantities may change during production."

Schematic fragments: "G.I. RELAY RLY1" (FRL264, contacts drawn as pins 1, 5 `NC`, 3 `NO` and 2, 6 `NC`, 4 `NO`; coil 7, 8), `U21 74HCT273 DATA LATCH` (`+5VDC`, `GND`, `U20`), `D49 1N4004`, `R150 1K`, `Q44 MMBT3904 TRANSISTOR`, "RELAY DRIVER", `+20VDC`, "G.I.s 5.7VAC INPUT FROM TRANSFORMER"; fuses `F1`, `F2`, `F3`, `F4` each "5A 250V SLO-BLO"; LEDs `L9`-`L12` ("AP2012EC LED") with `D50`-`D53` (1N4148) and `R14`-`R17` (680); connector `J14` (pins 1-6: YEL, YEL, YEL, YEL-WHT, YEL-WHT, YEL-WHT; "TRANSFORMER": "Primary", "2ndary 5.7v AC") and `J15` (pins 9 8 7 6 [KEY] 4 3 2 1; "GENERAL ILLUMINATION"). Transformer: "PRI-103.5-115-207-230V 50/60Hz 750VA CLASS 130 EPBO".

Circuits as printed:

| Circuit | Fuse / connector pins | Wires | Printed location | Bulbs |
| --- | --- | --- | --- | --- |
| Circuit 1 | "J15-P6 to J15-P1 (Fuse F1)" = "BRN-WHT to WHT-BRN" (B) | wire colours labelled BRN-WHT (J15 pin 6) / WHT-BRN | "Location: Mainly Upper Left Corner X14" | "14 ea. #44 Bulb" (#1, #2 ... #14*) |
| Circuit 2 | "J15-P7 to J15-P2 (Fuse F2)" = "YELLOW to WHT-YEL" (Y) | YELLOW (pin 7) / WHT-YEL | "Location: Mainly Left Playfield & Upper Right Corner X16" | "14 ea. #44 Bulb" and "2 ea. #555 Bulb" (#1, #2 ... #16*); "Note: GI above P/F are #555 Bulbs." |
| Circuit 3 | "J15-P8 to J15-P3 (Fuse F3)" = "GREEN to WHT-GRN" (G) | GRN (pin 8) / WHT-GRN | "Location: Back Panel X10 + US Coin Door X2 (Euro X3)" | "10 ea. #44 Bulb"; "2 ea. #555 Bulb" on "Coin Door" via "Wiring Harness Connector" (wire YEL-WHT / YEL); "On Coin Door" #3 ... #12* |
| Circuit 4 | "J15-P9 to J15-P4 (Fuse F4)" = "VIOLET to WHT-VIO" (V) | VIOLET (pin 9) / WHT-VIO | "Location: Main Right Playfield X18" | "16 ea. #44 Bulb" and "2 ea. #555 Bulb" (#1, #2 ... #18*); "Note: GI above P/F are #555 Bulbs." |

Top-of-column labels printed above the circuit rows: pin 9 VIOLET, 8 GREEN, 7 YELLOW, 6 BRN-WHT, 4 WHT-VIO, 3 WHT-GRN, 2 WHT-YEL, 1 [blank]. Footnote at circuit 1: "Note: Various Colors, see Page 62 for Part Numbers."

Left playfield drawing callouts (literal): "Above Playfield: G.I. in Light Reflector on Left Slingshot Plastic."; "Above Playfield: G.I. in Light Reflector on Right Slingshot Plastic."; "Above Playfield: G.I. in Light Reflector by Ramp above X5 Targets."; "Above Playfield: G.I. Reflector behind Top Pop Bumper."; "This Edge is "Top of Playfield"."; "GIs on rear Back Panel (X10)" with wires "WHT-GRN" and "GREEN"; "Below: Located at the top of the P/F, rear view of the Back Panel." Drawing markers colour-coded B (circuit 1, brown), Y (circuit 2, yellow), G (circuit 3, green), V (circuit 4, violet); counted on the 200 dpi render, with the legend letters left out:

| Marker | Sockets marked on the bottom of the playfield | Above-playfield reflector boxes | Back panel (rear view) |
| --- | --- | --- | --- |
| B | 14 | 0 | 0 |
| Y | 14 | 2 (left slingshot plastic; behind top pop bumper) | 0 |
| V | 16 | 2 (right slingshot plastic; by ramp above X5 targets) | 0 |
| G | 0 | 0 | 10 |

The pixel of every marker is recorded in `tools/seeds/stern/indiana-jones-2008-callouts.json`.

## Playfield terminal strips, fuses and DOTS (PDF page 116, printed Section 5, Chapter 2, Page 96)

Heading: "Playfield Terminal Strips, Fuses & Misc. Wiring Descriptions & Locations". Printed: "Please Note: Terminal Strip(s), Diode Board(s) and/or Fuse Holder(s) locations shown, represent the general location (your game may differ slightly)." "All fuses are rated: 3A 250v Slo-Blo Do Not Over-Fuse". Explanation (literal): "All Switches, Lamps & Coils require diodes. Coil diodes are located on the I/O Power Driver PCB (in Backbox). Some diodes from switches or lamps are moved onto Terminal Strips (located under the playfield). This is done where space constraints or excessive vibrations are present. The Switch & Lamp Matrix Grids also note which Switch or Lamp has a diode on a Terminal Strip, noted by DOTS (Diode On Terminal Strip)." "Note: Some wires 'appear' to be doubled on the lugs. The switches and lamps are in a series, so you may see 1 or 2 wires depending where the switch or lamp is in the string."

Fuse labels: "820-6221-LL LOWER LEFT FLIPPER FUSE Rated 3A 250V S.B." (RED-YEL / 3A S.B. / GRAY-YEL) and "820-6221-LR LOWER RIGHT FLIPPER FUSE Rated 3A 250V S.B." (RED-YEL / 3A S.B. / BLUE-YEL).

Boards A-F on the page (labels as printed; "Continued Next Page"; "See Sec. 4, Chp. 1 (Pink Pages), Playfield Bottom - Misc. Parts and Brackets for Terminal Strips, Diodes, Fuses and Fuse Holders Part #s." with a diode `1N4004 112-5003-00` CATHODE SIDE / ANODE SIDE and `TERMINAL STRIP`):

- A: `820-6221-A4A` "LAMP 60 / LAMP 61": labels "* LEFT BUMPER" (BLACK), "TOP BUMPER" (BLACK); two `1N4004` diodes drawn; wires `RED-GRY` to J12-9, `YEL-BLK` to J13-6, `YEL-GRN` to J13-5, `BLK`, `BLK`; "I/O PCB". The asterisk after LEFT BUMPER is printed without an explanation visible on the page.
- B: `820-6221-A4C` "LAMP 63": "RIGHT BUMPER", BLACK; `1N4004`; `RED-GRY` to J12-9; `YEL-VIO` to J13-3.
- C: `820-6221-A4B` "LAMP 62": "BOTTOM BUMPER", BLACK; `1N4004`; `RED-GRY` to J12-9; `YEL-BLU` to J13-4.
- D, E, F are marked on the playfield drawing (D = "LAMP 80", E = "Switch 11", F = "Switch 12" per the small yellow labels on the drawing) with yellow board decals; their drawings are on the next page.

### Page 117 (printed Section 5, Chapter 2, Page 97): "Playfield Terminal Strips, Fuses & Misc. Wiring Descriptions & Locations Continued"

- D: `820-6221-A4D` "LAMP 80", "GRAIL (CUP)": `BLACK` / CONN. / `ORG-RED` / `1N4004` on the terminal strip / `RED` to J12-11; `BLACK` / CONN. / `YEL-GRY` / `YEL-GRY` to J13-1; "I/O PCB".
- E: `820-6221-A4E` "SWITCH 11", "GRAIL EJECT": `(TAN)-ORG` / CONN. / `ORANGE` / `1N4004` / `TAN-ORG` to J12-P7; `GRN-BRN` / CONN. / `GRN-BRN` / `GRN-BRN` to J1-1; "CPU PCB".
- F: `820-6221-A4F` "SWITCH 12", "TRANSFER TROUGH": `ORG-(YEL)` / CONN. / `ORG-(YEL)` / `1N4004` / `TAN-YEL` to J12-6; `GRN-BRN` / CONN. / `GRN-BRN` / `GRN-BRN` to J1-1; "CPU PCB". Printed above it: "(WIRE COLOR NOTE: ORG-YEL MAY APPEAR ORG-TAN)".

The playfield outline marks E, D, F, C and B in the upper half and A in the lower half. The right half of the page holds three generic drawings, "Typical Switch Wiring & Schematic ... with Switch Diode on a Terminal Strip (DOTS)" and two of "Typical Lamp Wiring & Schematic ... with Lamp Diode on a Terminal Strip (DOTS)" (#555 wedge base; LED wedge base "Usually when an LED Module is used as a Controlled Lamp for a Pop Bumper."), with placeholder colours `-XXX`.

## Two-flipper circuit wiring (PDF page 118, printed Section 5, Chapter 2, Page 98)

Heading: "2-Flipper Circuit Wiring Diagram". "Partial View CPU/Sound PCB (520-5246-00)", "Dedicated Switch IC Source Number : LVC245A". Connector `J3` "DEDICATED SWITCHES", pins 1 2 [3 KEY] 4 5 6 7 8 9 10 (printed pin numbers 1, 2, 4, 5, 6, 7, 8, 9, 10 with "[ 3 KEY ]" between 2 and 4); each pin line labelled `IC-U4` except pin 10 `Ground`. Wire labels below the connector: `GRY-BRN`, `GRY-RED`, `GRY-ORG`, `GRY-YEL`, `GRY-GRN`, `GRY-BLU`, `GRY-VIO`, `GRY-BLK`, `BLACK`.

Drawn switches (literal; each ends at "GND (Black)"):

| Switch | State printed | Printed name | Location text | Type text |
| --- | --- | --- | --- | --- |
| SW. D-9 | N.O. | LEFT FLIPPER BUTTON | ON CABINET INSIDE LEFT DOUBLE-STACK | DEDICATED SWITCH |
| SW. D-11 | N.O. | RIGHT FLIPPER BUTTON | ON CABINET INSIDE RIGHT DOUBLE-STACK | DEDICATED SWITCH |
| SW. D-13 | N.O. (greyed) | UPPER LEFT FLIPPER BUTTON | ON CABINET INSIDE UPR. LEFT DOUBLE-STACK | DEDICATED SWITCH |
| SW. D-15 | N.O. (greyed) | UPPER RIGHT FLIPPER BUTTON | ON CABINET INSIDE UPR. RIGHT DOUBLE-STACK | DEDICATED SWITCH |
| SW. D-10 | N.C. | LEFT FLIPPER E.O.S. | ON LEFT FLIPPER ASSEMBLY | DEDICATED SWITCH |
| SW. D-12 | N.C. | RIGHT FLIPPER E.O.S. | ON RIGHT FLIPPER ASSEMBLY | DEDICATED SWITCH |
| SW. D-14 | N.C. (greyed) | UPPER LEFT FLIPPER E.O.S. | ON LEFT FLIPPER ASSEMBLY | DEDICATED SWITCH |
| SW. D-16 | N.C. (greyed) | UPPER RIGHT FLIPPER E.O.S. | ON RIGHT FLIPPER ASSEMBLY | DEDICATED SWITCH |

The mapping of each GRY-xxx wire to a switch is by the drawn lines (D-9 from pin 1 GRY-BRN, D-11 from pin 2 GRY-RED, D-10/D-12 from pins 4 and 5 GRY-ORG/GRY-YEL region, D-13/D-15 and D-14/D-16 from the later pins); the individual line routing was not exhaustively traced and is not asserted here. Note box: "NOTE: N.C. = Normally Closed; N.O. = Normally Open; E.O.S. = End-of-Stroke".

Side text (literal): "The Outside LEFT FLIPPER BUTTON located on the Cabinet operates both the Left Flipper & Upper Left Flipper, if used. The Outside RIGHT FLIPPER BUTTON located on the Cabinet operates both the Right Flipper & Upper Right Flipper, if used. RIGHT & LEFT BUTTONS: These switches are Double-stacked. Pressing half-way down operates the Lower Flippers (respectively); pressing full down operates both the Lower Flipper & Upper Flippers (respectively) simultaneously."

Technical Overview (literal): "Our Flipper System uses one supply voltage (+50VDC) for both kick & hold. Once the Game CPU detects a Flipper Cabinet Switch closure (during game play) it applies a 40msec pulse to the gate of the Flipper Drive Transistor (STP22NE10L). If it continues to detect a Flipper Cabinet Switch closure (the player holding the button in) it will continue to pulse the flipper drive transistor 1msec every 12msecs for the hold cycle." "The E.O.S. (End-Of-Stroke) Switch serves the same function as before as it prevents foldback when the player energizes the flipper to capture balls. The E.O.S. Dedicated Switch is a normally closed switch which opens approximately 1/16" when the flipper is energized. The Game CPU will detect a switch closure if the flipper bat is forced back by a high velocity shot or rebound on the playfield and will apply another 40msec pulse of 50VDC to the coil."

Coil wiring (I/O POWER DRIVER PCB, "Partial View I/O Power Driver PCB (520-5249-00)", connector `J10` "VOLTAGE OUTPUTS" and `J9` "HIGH CURRENT SOLENOIDS"; "MOS FET IC Source Number : STP22NE10L"; "+50VDC RED-YEL HIGH POWER" into J10 pin 6 and "BLACK GROUND" at pins 2/4; "Flippers" bus on J10-5/6; J9 pins 1 2 [3 KEY] 4 5 6 7 8 9):

| Transistor | Printed J9 wire | Coil | Printed load | Fuse wire |
| --- | --- | --- | --- | --- |
| Q13 (greyed) | BLU-GRN | 00-0000 | #13 Upper PF Left Flipper | GRY-YEL, 3A SLO-BLO |
| Q14 (greyed) | BLU-BLK | 00-0000 | #14 Upper PF Right Flipper | BLU-YEL, 3A SLO-BLO |
| Q15 | ORG-GRY | 22-1080 | #15 (Lower) Left Flipper | GRY-YEL, 3A SLO-BLO |
| Q16 | ORG-VIO | 22-1080 | #16 (Lower) Right Flipper | BLU-YEL, 3A SLO-BLO |

Printed: "Q13-Q16: These Coil Fuses are located under the playfield NEAR the assembly, see Section 5, Chapter 2, Playfield Wiring." "NOTe: Coil Diodes (1N4004) are integrated on the I/O Power Driver PC Board." "RED-YEL 50VDC" bus at the bottom.

## Shaker motor wiring (PDF page 120, printed Section 5, Chapter 3, Page 100, "Cabinet Wiring Diagram")

Coil power interlock switch (location : inside Coin Door), two N.O. poles: `16VAC RED-WHT` "NORMALLY OPEN -1" to `J17` pin 7, from "COMMON - 1" `16VAC WHT-RED` TRANSFORMER; `48VAC BLK-YEL` "NORMALLY OPEN -2" to `J11` pin 3, from "COMMON - 2" `48VAC BLK-YEL` TRANSFORMER. The poles are labelled "20VDC COILS" and "50VDC COILS".

`SHAKER MOTOR PCB 520-5065-00`: J1 pin 2 is `RED-WHT` from the J17-P7 line, through fuse F3 (2.5A 250V SLO-BLO), diode D3 (1N5404) and R1 (10 ohm 10W) to J2 pin 3 `BLU`; J2 pin 2 `RED` returns to J1 pin 6 `BRN-GRY`, which runs to `[ Q8 ] BRN-GRY` at I/O board J8 pin 9. The motor is marked `+12VDC`, BLUE (+) and RED (-), "OPTIONAL Q6 SHAKER MOTOR [as printed; the drive is labelled Q8] order 502-5027-00 SM Kit See Page 88 for Kit Details.", "(loc. : under Left Flip. Button)", "INSIDE CABINET LEFT SIDE WHEN INSTALLED". D2 and the 2.5A spare fuse F2 are printed in grey.

## Lamp (X20 #555 Wedge Base Bulbs) PCB 520-5287-00 (PDF pages 152-154, printed Section 5, Chapter 4, Pages 132-134)

| Connector | Pin | Socket = lamp-matrix number | I/O board wire and pin |
| --- | --- | --- | --- |
| J1 | 1 | LMP1 - LMP5 (GND I/O) | RED-BLK J12-P2 |
| J1 | 2 | LMP 1 = 9 | YEL-BRN J13-P9 |
| J1 | 3 | LMP 2 = 10 | YEL-RED J13-P8 |
| J1 | 4 | LMP 3 = 11 | YEL-ORG J13-P7 |
| J1 | 5 | LMP 4 = 14 | YEL-BLU J13-P4 |
| J1 | 6 | LMP 5 = 16 | YEL-GRY J13-P1 |
| J1 | 7 | KEY |  |
| J1 | 8 | LMP6 - LMP10 (GND I/O) | RED-GRN J12-P5 |
| J1 | 9 | LMP 6 = 35 | YEL-ORG J13-P7 |
| J1 | 10 | LMP 7 = 36 | YEL-BLK J13-P6 |
| J1 | 11 | LMP 8 = 37 | YEL-GRN J13-P5 |
| J1 | 12 | LMP 9 = 38 | YEL-BLU J13-P4 |
| J1 | 13 | LMP10 = 39 | YEL-VIO J13-P3 |
| J1 | 14 | N/U |  |
| J2 | 1 | LMP11 - LMP15 (GND I/O) | RED-VIO J12-P8 |
| J2 | 2 | LMP11 = 49 | YEL-BRN J13-P9 |
| J2 | 3 | LMP12 = 50 | YEL-RED J13-P8 |
| J2 | 4 | LMP13 = 51 | YEL-ORG J13-P7 |
| J2 | 5 | LMP14 = 52 | YEL-BLK J13-P6 |
| J2 | 6 | LMP15 = 53 | YEL-GRN J13-P5 |
| J2 | 7 | N/U |  |
| J2 | 8 | KEY |  |
| J2 | 9 | LMP16 - LMP20 (GND I/O) | RED-WHT J12-P10 |
| J2 | 10 | LMP16 = 66 | YEL-RED J13-P8 |
| J2 | 11 | LMP17 = 67 | YEL-ORG J13-P7 |
| J2 | 12 | LMP18 = 68 | YEL-BLK J13-P6 |
| J2 | 13 | LMP19 = 69 | YEL-GRN J13-P5 |
| J2 | 14 | LMP20 = 72 | YEL-GRY J13-P1 |

Each socket LMPn has its own diode Dn in the column line (schematic, PDF page 152, `1N4004 x 10` per connector). Parts (PDF page 154): PCB Assembly 1, 520-5287-00 "(Will Not Include Bulbs!)"; D1-D20 20, 112-5003-00 "Diode, 1N4001"; LMP1-LMP20 20, 077-5207-01 "Wedge Base Socket, Vertical Solder"; Ref. 5, 254-5007-06 1" Slf. Rtn. Plastic Spacer White; Not Included: 20, 165-5002-00 "#555 Wedge Base Bulb (Clear)"; 5, 232-5007-00 #6 X 1-1/2" PPH (Zinc). The photograph on page 153 shows board REV. C and the layout on page 152 REV. D.

## Opto boards and LED flash boards (PDF pages 123, 149, 150, 151, 156, 157)

### Page 123 (printed Section 5, Chapter 4, Page 103): Trough Up-Kicker Dual OPTO PCBs

Heading: "Trough Up-Kicker Dual OPTO PCBs (515-0173-00 & 515-0174-00) Theory of Op. & Schematic". Theory text (literal): "As light from the Transmitter LED1 falls on the Receiver LED1, it generates a Positive Bias Voltage (0.7v to 1.5v) which is applied to the Gate (G) of Q1 (Fet 2N5460) turning Q1 off. When Q1 is held off, no current flows through Q2's (2N3906) Base (B). With no base current, Q2 is off and acts as an OPEN SWITCH. When the light is interrupted (BLOCKED) R1 (Rec. Bd.) bleeds the gate voltage off of Q1 allowing it to conduct, switching Q2 on, which acts as a CLOSED SWITCH. The LED2 (Trans/Rec) Circuit operates identical as the LED1 Circuit."

Schematic labels: 520-5173-00 Transmitter: CN1 pin 2 `+5v` `RED`; pin 1 `BLK` GND; R1 180 Ω, LED 1 TLRH180P, R2 180 Ω, LED 2 TLRH180P. 520-5174-00 Receiver: CN1 pin 1 `WHT/XXX (Switch Row/ Return +)`; pin 3 `WHT/XXX (Switch Row/ Return +)`; pin 2 `GRN/XXX (Switch Col/ Drive -)`; LED 1 TLRH180P, R1 10M Ω, R3 10K Ω, R2 4.7K Ω, Q1 2N5460, Q2 2N3906; LED 2 TLRH180P, R4 10M Ω, R6 10K Ω, R5 4.7K Ω, Q3 2N5460, Q4 2N3906; test points A and B.

Component layout and parts (literal):

| Item | Qty | Part | Ref. | Description |
| --- | --- | --- | --- | --- |
| A+C & D | 1 | 515-0173-00 | | Dual-OPTO Transmitter PCB Assembly (Item A PCB + Items C & D) |
| A | 1 | 520-5173-00 | | Dual-OPTO Transmitter PCB (includes Items A-1 - A-3) |
| A-1 | 1 | 045-5111-02 | CN1 | 2X, .156" Rt. Angle (26-60-5020) Conn. |
| A-2 | 2 | 165-5052-00 | LED1, LED2 | LED TLRH180P (Ultra Bright Red) |
| A-3 | 2 | 121-5067-00 | R1, R2 | 180 Ω Resistor SMT, 1/8W (CRCW) |
| B+C & D | 1 | 515-0174-00 | | Dual-OPTO Receiver PCB Assembly (Item B PCB + Items C & D) |
| B | 1 | 520-5174-00 | | Dual-OPTO Receiver PCB (includes Items B-1 - B-7) |
| B-1 | 1 | 045-5111-03 | CN1 | 3X, .156" Right Angle (26-60-5030) Conn. |
| B-2 | 2 | 165-5052-00 | LED1, LED2 | LED TLRH180P (Ultra Bright Red) |
| B-3 | 2 | 110-5006-00 | Q1, Q3 | 2N5460, Transistor (P-FET SOT-23) |
| B-4 | 2 | 110-0086-00 | Q2, Q4 | 2N3906, Transistor |
| B-5 | 2 | 121-5082-00 | R1, R4 | 10M Ω Resistor SMT, 1/8W (CRCW) |
| B-6 | 2 | 121-5083-00 | R2, R5 | 4.7K Ω Resistor SMT, 1/8W (CRCW) |
| B-7 | 2 | 121-5011-00 | R3, R6 | 10K Ω Resistor SMT, 1/8W (CRCW) |
| C | 3/per | 530-5308-02 | | OPTO PCB Brass Tube Spacer |
| D | 3/per | 545-5518-00 | | OPTO PCB Rubber Grommet |

"Replacement Part: LED TLRH180P (T1-3/4 GaAlAs) SPI Part Nº: 165-5052-00". Switch numbers served are not printed on this page (the trough assembly page shows SW. 21 and SW. 22 on the opto boards).

### Page 149 (printed Section 5, Chapter 4, Page 129): OPTO Interrupter 520-5251-00

Heading (literal): "OPTO Interrupter (520-5251-00) Schematic & Wiring (for OPTO Switch 64)"; "U-Shaped OPTO Located on the Swordsman Assembly Sw. 64, Swordsman Forward". Connector pins: 2 `RED` `+5 Vdc` (from "I/O J16-P4/8 RED"); 4 `WHT/VIO` `SW RTN` (to "CPU/SND J12-P2 TAN-VIO"; via D1 1N4148); 3 `GRN/YEL` `SW DRV` (to "CPU/SND J1-P5 GRN/YEL"; via R3 33); 1 `BLK` `GND` (to "I/O GROUND BLACK"). Components: Q1 BSS123, R2 22 K, R1 150, OPTO 1 QVE11233, D1 1N4148. Layout wires: "WHT (to TAN-WHT)", "GRN (to GRN-YEL)", "RED", "BLACK"; board marked "SW. 64". Parts table: "— 1 520-5251-00 (Ref. Only 237-0350) OPTO "U" Interuptor PCB, Complete PCB Assembly (Rev. C)"; 1 (REV C) R1 Resistor, 150 Ω; 2 R2 Resistor, 22K Ω; 3 R3 Resistor, 33 Ω; 4 Q1 Transistor, BSS123; 5 D1 Diode, 1N4148; 6 "112-6003-00 (225-0007940)" OPTO 1 "OPTO, Slotted QVE11233"; 7 "045-5002-04 (055-5022-06)" "GND, RTN, STR, +5V" "Conn., 4-Pin Molex (Male Lugs required)". Printed pin labels on the board image: "GND RTN STR +5V". [Wire pairing in the schematic text "WHT/VIO" at connector pin 4 versus "TAN-VIO" at CPU/SND J12-P2 and layout label "WHT (to TAN-WHT)" are all as printed.]

### Page 150 (printed Page 130): Playfield Switches OPTO Transceiver PCBs and Amplifier PCB

"Playfield Switches OPTO Transceiver PCBs (500-6775-01) Schematic": "Mini PCB OPTO 15" Lead (Black Bracket) 500-6775-01"; Pin-2 `A` (LED anode), Pin-1 `K`, "White Stripe". Parts: "A, B & D 2 pair 500-6775-01 Mini OPTO Transceiver PCB Assembly (Items A PCB + B + C)"; "A 1 520-5237-00 Mini OPTO Transceiver PCB"; "A-1 1 545-6092-00 Black Bracket (Plastic) Holder"; "A-2 1 237-5909-00 #4-40 X 1/4" PPH Screw"; "A-3 1 165-5052-00 LED (Ultra Bright Red)"; "B 1 601-5023-15 K, A 15" Speaker Wire (1-Side White Stripe)"; "D 1 045-5020-02 2-Pin Cn., .100 KK Cmp Trm Molex 08-50-0113"; "Note White Strip to Pin-1".

"Playfield OPTO Transmitter / Receiver Amplifier PCB (520-5239-01) Schematic": connectors J1-1/J1-2, J2-1/J2-2, J3-1/J3-2, J4-1/J4-2 (2PK100) and J5-1 to J5-5 (5PKK156); components U1-A..U1-D LM339M, Q1 and Q2 2N3904, D1 and D2 1N4148, L1 and L2 RED, R1-R13, C1-C3. Values not individually transcribed.

### Page 151 (printed Page 131): Amplifier PCB for OPTO Switches 39 & 40

Heading (literal): "Playfield OPTO Transmitter/Receiver Amplifier PCB (520-5239-01-ASY) Component Layout & Parts (for OPTO Switches 39 & 40)". Parts: "— 1 520-5239-01-ASY OPTO Transmitter/Receiver Amplifier PCB (incl. Items 1-14 + Item 15 spacers)"; 1 qty 1 R7 Resistor SMT 805, 150K Ω 1/10W 5%; 2 qty 2 R5, R6 180 Ω; 3 qty 1 R9 180K Ω; 4 qty 4 R1, R3, R12, R13 1K Ω; 5 qty 2 R10, R11 1M Ω; 6 qty 2 R2, R4 470 Ω; 7 qty 1 R8 6.8K Ω; 8 qty 3 C1, C2, C3 Cap.-SMT Cer. .1uF 50v 10% X7R; 9 qty 2 D1, D2 Diode, 1N4148W, 100v, 350MW; 10 qty 2 Q1, Q2 Transistor, MMST3904, NPN, 40v, .02A; 11 qty 1 U1 LM339M, Low Power Offset QUA; 12 qty 4 J1, J2, J3, J4 (Mfg. 22-23-2021) Conn. 2-Pin, 0.1 Header; 13 qty 1 J5 (Mfg. 640445-5) Conn. 5-Pin, .156 Header; 14 qty 2 L1, L2 (Mfg. APT3216SURC) LEDD-SMT, Red 1206; 15 qty 4 corners 254-5007-02 Spacer, 1/4" Slf. Rtn.

Wiring (General) (OPTO Switches 39 & 40), literal: "TRANSCEIVER (Transceiver PCBs (Qty. 2 per Switch) 500-6775-01)" 2-conductor cable, "SILVER Anode / COPPER Cathode". SWITCH 39: "TRANSCEIVER ARK ENTER (OPTO) [ REAR ]", connected to J2 "RECEIVER 1" and J1 "TRANSMITTER 1". SWITCH 40: "TRANSCEIVER HIT ARK (OPTO) [ FRONT ]", connected to J3 "TRANSMITTER 2" and J4 "RECEIVER 2". "OPTO Amplifier Board 520-5239-01". J5 "Part of Playfield Cable" pins 1-5: "WHT-VIO Return to CPU PCB J6-P2"; "WHT-GRY Return to CPU PCB J6-P1"; "GRN-ORG Drive to CPU PCB J1-P4"; "BLK Ground"; "RED +5V DC to I/O PCB J16-P8"; heading "Switch Matrix". [Pin-to-signal alignment of the J5 pins 1-5 against these five lines is by row order on the page.]

### Page 155 (printed Page 135): Auxiliary (3X Transistor) Driver PCB with Coin/Ticket Meter and Ticket Dispenser

Heading (literal, stray marks omitted): "Auxiliary (3X Transistor) Driver PCB (in Backbox) with the Coin/Ticket Meter and Ticket Dispenser Wiring Diagram". The page also draws the "BETA brite Electronic Color Message Display" with its data cable to "CPU/SOUND PCB IN BACKBOX (RIGHT SIDE) J14".

| Source | Pin | Wire | Goes to |
| --- | --- | --- | --- |
| I/O Power Driver PCB J2 | 1 | ORG-BRN (DATA 0) | 6-pin connector 2, aux. board J1-7 |
| I/O Power Driver PCB J2 | 2 | ORG-RED (DATA 1) | 6-pin connector 3, aux. board J1-6 |
| I/O Power Driver PCB J2 | 3 | ORG-BLK (DATA 2) | 6-pin connector 4, aux. board J1-8 |
| I/O Power Driver PCB J2 | 4 | KEY | |
| I/O Power Driver PCB J2 | 5 | ORG-YEL (DATA 3) | "TO FLASH X2 LED PCBs (4 EA.) ABOVE THE PLAYFIELD (AUXILLARY OUTPUTS) SEE PAGES 136-137" |
| I/O Power Driver PCB J2 | 6 | ORG-GRN (DATA 4) | the same |
| I/O Power Driver PCB J2 | 7 | ORG-BLU (DATA 5) | the same |
| I/O Power Driver PCB J2 | 10 | N/C | |
| I/O Power Driver PCB J3 | 12 | PNK-WHT (STROBE) | 6-pin connector 5, aux. board J1-9 |
| J16 I/O PCB +5VDC | | RED | 6-pin connector 1, aux. board J1-4 |

"Auxiliary Driver PC Board 520-5068-01" J2: 1 NC, 2 KEY, 3 `WHT`, 4 `BRN`, 5 NC, 6 `BLK`, 7 `BLK-WHT`. Legend: "AUX 1: TICKET ADVANCE ( ENABLE ) WHITE"; "AUX 2: TICKET METER BROWN"; "AUX 3: SWITCHED GROUND BLK-WHT".

Cabinet part: the ticket meter takes `RED` and `BRN`; the coin meter takes `RED` (J16 I/O PCB +5VDC) and `VIO-GRY` (Q24, J7-P10 I/O PCB); a 1K resistor marked "5V PULL-UP (TIX. ENABLE)" joins `WHT` to `RED`; terminal strip 500-6640-00 "IN CABINET (RIGHT SIDE)". The "Ticket Dispenser" ("Deltronics DL-1275 Circuit Board or compatible") connector: 1 `LT. GRN-ORG` "Notch Return Signal", 2 `BLK-WHT` "Switched Ground", 3 `WHT` "Drive Signal (Tix. Enable)", 4 `GRY` "+12V DC". The notch signal goes to "J13-P4 CPU/SND DED. SW." "TICKET NOTCH DEDICATED SWITCH 19".

### Pages 156 and 157 (printed Pages 136-137): LED (X2 Flash) PCB 520-5289-00

Page 156 heading (literal): "LED (X2 Flash) PCB (520-5289-00) Schematic (for Auxiliary Flashers (LEDs) #36, #37 & #38)". Schematic: J1 pins 1-4; `+20vdc`; U1 LM317; Q1, Q2 MMBT2222A; D1, D2 LXCL-PWF3; R1 1K, R2 10K, R3 1K, R4-R7 4.7 ohm, R8 1K, R9 0 ohm; C1 47uF 35V, C2 .1ufd. Parts: "— 4 520-5289-00 LED (X2 Flash) PCB Complete PCB Assembly (may include spacers)"; 1 qty 3 R1, R3, R8 Resistor, 1K Ω; 2 qty 1 R2 Resistor, 10K Ω; 3 qty 4 R4, R5, R6, R7 Resistor, 4.7 Ω; 4 qty 1 R9 Resistor, 0 Ω; 5 qty 2 Q1, Q2 Transistor, MMBT2222A; 6 qty 2 D1, D2 Super Bright LED, LXCL-PWF3; 7 qty 1 U1 IC, LM317; 8 qty 1 C1 Capacitor 47uF 35V; 9 qty 1 C2 Capacitor .1ufd; "Ref. 2 254-5007-02 n/a 1/4" Slf. Rtn. Plastic Spacer White". Note: "If a part is required where a part number is not provided, call Technical Support (see back of cover)."

Page 157 heading (literal): "LED (X2 Flash) PCB (520-5289-00) Wiring (for Auxiliary Flashers (LEDs) #36, #37 & #38)". Wiring, literal:

- Source: "J6-P10 I/O PCB +18VDC ORG LOW POWER" and "J16-P10>16 I/O PCB GND". Backbox: "I/O POWER DRIVER & AUX. DRIVER PCBs IN BACKBOX (LEFT SIDE)", "Conn. to I/O Power Driver PCB J2" pins 1-8: pin 1 `ORG-BRN (DATA 0)`, pin 2 `ORG-RED (DATA 1)`, pin 3 `ORG-BLK (DATA 2)`, pin 4 `KEY`, pin 5 `ORG-YEL (DATA 3)`, pin 6 `ORG-GRN (DATA 4)`, pin 7 `ORG-BLU (DATA 5)`, pin 8 [no wire printed]; "Conn. to I/O Power Driver PCB J3" pins 1-12 with pin 12 `PNK-WHT (STROBE)`; "TO OPTIONAL AUX. DRIVER PCB (AUXILLARY OUTPUTS) SEE PAGE 135 WIRING DIAGRAM."
- "Ark Flash LED Cable 036-5529-18-A4": connector pins 1 `+18VDC` ORG, 2 `KEY`, 3 `NC`, 4 `DATA 3` ORG-YEL, 5 `Ground` BLK; feeds two boards: "LED (X2 Flash) PCB 520-5289-00 ARK (Left)" and "ARK (Right)", each with 4 pins: 1 `+18VDC` ORG, 2 `KEY`, 3 `DATA 3` ORG-YEL, 4 `Ground` BLK. "AUX. OUT: #36 FLASH: ARK LEDS (X2)".
- "Swordsman Flash LED Cable 036-5529-19-A4": pins 1 `+18VDC` ORG, 2 `KEY`, 3 `DATA 4` ORG-GRN, 4 `Ground` BLK; board "SWORDSMAN" (pins 1 `+18VDC`, 2 `KEY`, 3 `DATA 4`, 4 `Ground`). "AUX. OUT: #37 FLASH: SWORDSMAN LEDS".
- "Skull Flash LED Cable 036-5529-20-A4": pins 1 `+18VDC` ORG, 2 `KEY`, 3 `DATA 5` ORG-BLU, 4 `Ground` BLK; board "CRYSTAL SKULL" (pins 1 `+18VDC`, 2 `KEY`, 3 `DATA 5`, 4 `Ground`). "AUX. OUT: #38 FLASH: SKULL LEDS".

(The page 157 cable drawings show the J2 data lines on the left by name, ORG-YEL (DATA 3), ORG-GRN (DATA 4), ORG-BLU (DATA 5), feeding the Ark, Swordsman and Skull cables respectively. The Ark Top parts page (PDF page 99) labels each Ark LED PCB "Q37 Flash" and the Swordsman Gate page (PDF page 95) labels its LED PCB "Q27 Flash"; the wiring pages above name them AUX. OUT #36 (Ark), #37 (Swordsman) and #38 (Skull). The numbers are recorded as printed; no reconciliation is made.)
