# Star Wars Episode I mechanism assemblies

Source: *Star Wars Episode I Operations Manual*, Williams, 1999 (model 50069), IPDB machine 4458. Facts read from the assembly drawings and their parts lists, PDF pages 28, 31, 66 to 82, 89, 124 and 125. The page crops kept with this excerpt show the drawings.

| Assembly | PDF page | Printed parts and text | Reading |
| --- | --- | --- | --- |
| Ball Shooter A-17730-1 | 66 | Shooter rod with knob and springs | Hand plunger. No coil in the assembly. |
| Ball Trough A-19963-4 | 67 | Coil AE1-26-1500, bell armature A-6306-2, spring 10-135, LED PCB A-18617-1, transistor PCB A-18618-1 | One eject coil; opto boards along the trough. |
| Flipper A-23001-R-3 and A-23001-L-3 | 68, 69 | Coil FL1-11722 (green), E.O.S. switch SW-1A-194 | Power and hold winding in one coil; normally open end-of-stroke switch. |
| Kicker A-17811 | 70 | Coil AE1-27-1200, crank A-12664, spring 10-128 | Slingshot kicker, spring returned. |
| Eject A-21829-1 | 71 | Eject plunger 04-10932.1, spring 10-135, coil AE1-27-1200, eject shield 03-9101-9 (red), switch 5647-12693-66, bulb A-20507 | Used for both saucers; the bulb below the cup is lamp 58A or 27B. |
| Popper A-23170 | 72 | Coil AE1-26-1500, bell armature A-17767, spring 10-135, opto LED A-16908, opto photo transistor A-16909; scoop 01-15207.1 and ramp protector 01-15210.2 on the ramp page | Beam across the cup, coil throws the ball up. |
| 1 Bank Drop Target A-23293 (left), A-23407 (right) | 73, 74 | Target 03-8750, coil AE1-26-1200, plunger and reset plate A-11388-2, coil SM1-26-600 with armature A-15821 and spring 10-363, extension spring 10-433, switch 5647-12693-31 | AE1 coil raises, SM1 coil releases, spring pulls down, switch reads the down position. |
| Bumper Target Coil A-23010 and Bumper Target A-23009 | 75 | Coil FL1-15411 (orange), armature 04-12627.1, lift bracket 01-15161, spring 10-135, switch 5647-12693-06; two posts 02-5475 in bushings 03-9998, two black rubber rings 23-6694-11, three light blue posts 03-8247-30, top plate 01-15159, bottom plate 04-12626 | The shield. The exploded view shows the target above the playfield, its two posts passing down through the bushings to the lift bracket. The coil pushes the whole target up, the spring returns it, the switch reads the raised position. |
| Jet Bumper Coil A-22205-4 and A-22204-4, Jet Bumper B-9414-8 | 76, 77, 79 | Coil AE1-26-1200, switch assembly B-12030-2, light blue wafer 03-6035-31, yellow cap 03-8254-16. The factory parts list has two of these caps and one 03-10025 `jet cap-modified` | Three jets with the same moving parts. |
| Rollover Button A-18008-2 | 78 | Switch A-16443, lamp #44 | Switches 66 and 68 with lamps 17B and 57A. |
| Back Panel A-23147 | 80 | Six receptacles A-14265-13 with yellow twist-lock domes and #906 bulbs, one socket A-17802 with bracket | Three domes per side; the bare bulb sits behind the centre plastic. |
| Neon Saber A-23157 | 81 | Neon tube 24-8901, saber tube 03-10009, transformer 04-10947, handle 03-10010 | One tube, no moving parts. |
| Tilt Mechanism | 82 | Plumb bob | Cabinet. |
| Upper Playfield Ramps | 89 | 1 A-23149 Large Main Ramp; 2 A-23151 Skill Shot Ramp; 3 A-23150 Small Main Ramp; 4 01-15200.1-1 Large Main Ramp End Bracket, Right; 5 01-15200.1-2 End Bracket, Left; 6 01-15199 Large Main Ramp Guard Bracket; 7 01-15210.2 Ramp Protector Plate; 8 01-15207.1 Ball Popper Scoop; not shown H-23187 Ramp Reed Switch Cable | The drawing shows the small ramp at the rear, the large ramp with two arms running down the sides, and the skill shot ramp on the right. |
| Shield hit opto A-23032 | 124, 125 | Opto board A-15646: J3-1 WHT-GRY switch row 8, J3-3 GRN-BLK switch column 5, J3-4 BLK ground, J3-5 GRY +12V. Text: "The ball rolls between … and breaks the beam." | One LED and one photo transistor at opposite ends of the shield front. The page heading says switch #41 Shield Hit; its drawing and wiring say 58. |

## Operator adjustments that describe the devices

Quoted from PDF pages 28 and 31 (printed 1-20 and 1-23).

- Disable Shield: "This can be set to disable the shield device. If this is set to yes, the shield will not be touched. The game will use the shield targets to compensate for hits on the shield." "Note: If the shield is disabled it will remain down, which means that no balls will reach the shield popper. This causes the game to report the popper opto as bad."
- Disable Left Drop Target and Disable Right Drop Target: "If this is set to yes, the target will not be touched. The game will use the ramp enter opto to compensate for hits on the target."
- Disable Magnet: "This can be set to disable the magnet device. If this is set to yes, the magnet will not be pulsed."
- Targets Help Start Scene: "The targets on either side of the shield count as hits on the shield while the player is trying to start a scene. This feature is only available until a certain number of scenes have been played." Factory setting 3. "Note: If the shield opto is detected as being bad, the targets will ALWAYS help start the scenes, regardless of this adjustment."
- Hits to Light Locks: "This adjustment sets the number of times the player must shoot the lock saucers (Watto's Junk Shop, or Mos Espa Market) to light lock for the first multiball."
