# The Champion Pub (Bally, 1998) recreation knowledge

The physical machine is Bally model 50063, IPDB 4358, WPC-95 with one 128 × 32 DMD. This partial definition enumerates 88 public inputs (8 dedicated, 64 matrix, 8 flipper-register and 8 DIP), 50 solenoid/state outputs, 96 lamp bits (64 matrix and 32 serial LED-register bits, eight of them without a load), 5 GI strings and 17 physical mechanisms. Factory circuit and part tables establish the construction documented in retained regions; unproved contact types remain unknown; the retained mfuegemann 1.2 table establishes runtime binding and ball motion; pinned PinMAME establishes exported addresses and remaps. Literal table cells, blanks and merged rows are retained beside the definition.

Complete factory component subtrees establish leaf contacts for the three-bank targets, slingshots, Enter Lock Up/Enter Rope and lower EOS. The lower flipper drawing and blade adjustment notes independently confirm EOS construction. Half Guy 55/56 identifies A-17795-6 with dashed switch-part cells. Williams Green Parts Catalog 16-9932, page 332/printed 6-2, explicitly identifies exact A-17795-6 as a stationary-target blade switch and cross-references SW-1A-178-6. The 1998 game manual establishes fitment; the shared parts catalog establishes construction without supplying a Champion Pub quantity. Unused switch 77 has dashed part cells and retains unknown construction.

Production cp_15 and cp_16 share cpGameData and sound images; authorized ZIP members match the pinned source CRC and SHA-1 declarations. Zen Studios' 2019 cp_16pfx entry is a software modification supported by the same factory board and address contract. Its program changes remain uncharacterized, without a claim of production-identical gameplay or display-only edits. [Upstream commit 405e0682](https://github.com/vpinball/pinmame/commit/405e06829516fc25ebdb5db4f550a9cc434293da) introduced ROM declarations, catalog registration and release notes for this software MOD, without emulator I/O changes. It introduces no separate physical edition and does not block the factory recreation.

PinMAME normalizes switch column 3 with mask 0x3f and column 4 with mask 0xff. Ordinary contacts and normalized optos use controller active 1. Physically normally closed Right Jab Made 38 is outside the mask: production 1.5 and 1.6 T.1 diagnostics call public 0 active and 1 released. Its retained script Hit=1 is a consumed-artifact defect. Rope Cam 64 is also unmasked, but T.1 calls public 1 active; its opto encoder construction does not make its exported contact contract normally closed. Scoop 61 and 62 activate at 1. Compact runtime records pin controls 32 and 52, fresh state, scenario, library, ROM ZIP and DMD pixels. Host feedback stops before diagnostic stimuli.

Factory F1/F3 EOS contacts are SW-1A-194; F2/F4 lower cabinet optos are A-17316. F5 through F8 have no fitted upper assemblies. FLIP_SW(L|U) nevertheless publishes upper buttons 116 and 118, and ROM T.1 identifies them as F6 and F8. They are used virtual states and may trigger the lower flippers and automatic EOS. Direct writes to 111 and 113 while PinMAME synthesizes them do not measure physical EOS polarity.

Initialize closed door 22, raised scoops 61/62 and the four occupied trough slots 32 through 35 consistently with the physical state. Constant 24 is Always Closed. Eight DIP bits are preserved; the retained script selects Dip(0)=0 without proving an immutable factory setting. Start, Launch, tilt, slam, coin and service controls are cabinet devices. The main display uses controlled cabinet placement.

Public solenoids 1 through 28 match the main factory table. Printed lower flipper 29/30 map to public 45/46; printed 31/32 map to 47/48. Because cpGameData has FLIP_SOL(L), public 33 Rope Popper, 34 Ramp Diverter and 35/36 separate Speed Bag fists remain nonflipper circuits. Public 29/30 are emulator J111 states, 31 is game-on fastflip state, 32 is constant zero, 49 is the disabled manual shooter state at constant zero and 50 is reserved. Outputs 37 through 40 are serial clock, strobe, right DA and left DB transport; 41 through 44 are their virtual mirrors. The serial driver is A-21967-2.

The life bars hang on two serial lines. On the driver board A-21967-2 registers U2 and U3 take line DA for the right bar and U4 and U5 take line DB for the left bar. PinMAME publishes U4, U5, U2 and U3 as lamp columns 9, 10, 11 and 12, output 1 at the address that ends in 1: lamps 91 to 98 and 101 to 104 are the left bar and 111 to 118 and 121 to 124 the right one, each from the player's end to the rear. Each lamp lights two diodes in series that stand side by side under one bar insert, L1/L2 for the first and L23/L24 for the twelfth, 48 diodes in all. The boards have no transistor for the last four outputs of U3 and U5, so lamps 105 to 108 and 125 to 128 light nothing. The retained table binds its display segments by each Light's TimerInterval: LED91 maps to 95 and LED108 to 124.

Factory 2-55 GI columns reverse the actual playfield and insert destinations. H-22227 playfield lamp cable contains BRN/WHT-BRN and ORG/WHT-ORG; H-22231-1 insert cable contains YEL/WHT-YEL, GRN/WHT-GRN and VIO/WHT-VIO. Board connector list 3-33 and known-working UpdateGI agree independently: public 0/1 are playfield; 2/3/4 are insert/backbox. The insert panel has 42 #555 bulbs in total, without a proven per-string split. Original location and bulb columns are preserved as a consumed manual defect.

The two playfield strings divide the board into halves. The orange pair, public 1, feeds the sixteen sockets on the left and the brown pair, public 0, the eighteen on the right, 34 in all as the parts list counts. The wires on the undersides of three machines show it. The retained table instead lights its rear bulbs with public 0 and its front bulbs with public 1; follow the wires. Two sockets of each string stand in the outer ends of the slingshot slots.

Coordinates use retained bounds 0, 0, 970, 2100 and the repository rounding helper: x=0 left, x=1 right, y=0 rear and y=1 front. Direct switch and insert centers are reconciled with factory 2-52 and 2-45 topology. Assembly anchors use a retained world-space OBJ export. Stored primitive offsets and glow centers are not socket coordinates. Observed projections identify assembly footprints while retaining uncertainty about individual sensor and emitter locations. General-illumination sockets, life-bar diodes, slingshot contacts, the two posts and five of the flashers come from the table's playfield picture, a second scanned board and photographs of three undersides instead.

## Four-ball Trough

Assembly A-19963. Actuators: coil.solenoid-2. Sensors: switch.matrix-31, switch.matrix-32, switch.matrix-33, switch.matrix-34, switch.matrix-35.

Four balls queue below the apron at optos 32–35. Coil 2 sends the leading ball through eject opto 31 into the shooter lane. Retained bsTrough initializes switches 32–35 and pulses switch 31 on release. Draining replenishes the queue. Occupancy follows actual balls, not the drain kicker. Boot with the physical queue populated; a jam at the release obstructs launch.

## Shooter / Catapult

Assembly A-16757-2. Actuators: coil.solenoid-1. Sensors: switch.matrix-18.

Coil 1 launches the ball waiting at shooter switch 18. Retained FireCatapult/bsCatapult supplies the launch and releases switch 18 as the ball leaves. Hidden CatapultKicker and CatapultLaunchKicker are separate staging/motion helpers, not interchangeable factory sensor locations. A trapped ball keeps switch 18 occupied.

## Left Corner Eject

Assembly A-22214. Actuators: coil.solenoid-5. Sensors: switch.matrix-37.

The left cup closes switch 37 on capture. Coil 5 ejects the ball and switch 37 releases after departure. The retained ball stack owns capture/release. A failed kick leaves occupancy, rather than pulsing a trough input.

## Left Rear Popper

Assembly A-22169. Actuators: coil.solenoid-14. Sensors: switch.matrix-28.

Ball closes switch 28 in the left rear cup. Coil 14 fires the vertical up-kicker to the rope feed route; switch 28 releases after departure. Retained VUK1..VUKTop transport helpers and timer are one physical ball path, not extra solenoids. A blocked tube can leave switch 28 occupied.

## Left Jab Scoop

Assembly A-22176. Actuators: coil.solenoid-3, coil.solenoid-9. Sensors: switch.matrix-61, switch.matrix-42, switch.matrix-36.

One dual-winding scoop has power coil 3/hold coil 9. Initially raised with 61 active, the retained hold callback moves it and writes switch 61. Beam 42 behind the scoop and made-jab beam 36 report balls separately. Lowering opens the jab route; raising catches/deflects. Restore raised state at startup and let a jam prevent the position transition.

## Right Jab Scoop

Assembly A-22176. Actuators: coil.solenoid-4, coil.solenoid-10. Sensors: switch.matrix-62, switch.matrix-43, switch.matrix-38.

One scoop uses power coil 4/hold coil 10 and starts raised with 62 active. Retained hold callback moves it. Beam 43 behind the scoop and made-jab beam 38 are ball sensors; switch 38 is an unmasked ROM-active public 0 exception. Lowering opens the route, distinct from ball beam events.

## Rotating Boxer / Heavy Bag

Assembly A-22171. Actuators: motor.solenoid-27, control_signal.solenoid-26, coil.solenoid-11, coil.solenoid-13. Sensors: switch.matrix-41, switch.matrix-46, switch.matrix-47, switch.matrix-48, switch.matrix-12, switch.matrix-66, switch.matrix-67, switch.matrix-68.

Motor 27 rotates a shared pole carrying boxer and heavy-bag faces; control 26 reverses direction. A-22260 optos 41/46/47/48 encode facing marks. Impacts 12/66/67/68 are separate target contacts. Coils 11 (right) and 13 (left) lift spring-return arms. Retained model wraps ±180, advances 1 degree per 15 ms, and opens switch 41 near 0, 46 near ±180, 47 near -27.5, 48 near +27.5. These windows/speed are simulation clues, not measured cams. Boot must answer ROM motor commands with changing feedback; static marks can stall self-test. A jam is distinct from an impact.

SB 107 addresses boxer arm shoulder fractures that can trap a ball or prevent arm movement. Revised left 31-3065.1 and right 31-3066.1 arms carry an interior B mark. The bulletin specifies a small amount of Loctite 425 intended for plastic on the mounting screw threads. This material revision does not introduce another controller address or mechanism.

## Jump Rope

Assembly A-22147. Actuators: motor.solenoid-25, magnet.solenoid-7, coil.solenoid-33. Sensors: switch.matrix-64, switch.matrix-45, switch.matrix-78, switch.matrix-71.

Motor 25 turns a continuous rope; switch 64 senses its cam. Magnet 7 catches the ball at 45, and coil 33 pops it for the rope to pass underneath. Switch 78 is entry, switch 71 is the downstream exit. T.16 home points downward at 45 degrees with CAM OPEN; ball opto indication is OPEN with a ball on the magnet. Retained 720 step circle asserts switch 64 at phase 0..20/700..720 and kicks in a difficulty-dependent window. These are table settings, not RPM. Model missed catches, departure, motor coast and real sensor travel.

## Speed Bag and Fists

Assembly A-22148. Actuators: coil.solenoid-35, coil.solenoid-36. Sensors: switch.matrix-65, switch.matrix-72.

Separate coils 35 (left) and 36 (right) drive fists against the bag. Switch 72 is ball entry; switch 65 (SW-1A-215) senses motion/impact. Retained fists spring back and a bag timer pulses switch 65. Factory Power/Hold type labels do not make the two AE-27-1200 coils one dual-winding flipper. Default both retracted; a failed stroke can leave switch 65 quiet.

## Center Up/Down Post

Assembly A-22173. Actuators: coil.solenoid-6, coil.solenoid-12. Sensors: switch.matrix-75.

One post uses power coil 6/hold coil 12. Retained hold callback raises it and writes switch 75=1, lowering to switch 75=0 on release. Default down; preserve position if jammed. Lamp 85 is its separate illumination circuit, not its actuator.

## Orbit Post Diverter

Assembly A-22167. Actuators: coil.solenoid-8. Sensors: switch.matrix-73.

Coil 8 raises an up/down post in the rear orbit, before the middle of the back panel, and a spring lowers it. Raised, the post stops a ball that comes round the orbit. Default down. Switch 73 on its own bracket A-22168 at the right rail senses a ball in the danger zone, not the post. The retained table raises its wall PostDiverter with this coil and pulses switch 73 from its danger-zone gate; the gate replaces a fixed rubber post there and is a modification without a coil.

## Lock Pin / Three-ball Lock

Assembly A-22221. Actuators: coil.solenoid-28. Sensors: switch.matrix-15, switch.matrix-57, switch.matrix-58, switch.matrix-74.

Coil 28 lowers the retention pin and releases balls. Spring return raises it. Three right-upper channel contacts 15/57/58 sense balls; switch 74 is entry. Retained timer delays pin return after release, a transport clue rather than measured factory timing. A jam can leave balls captured after the command.

## Upper Ramp Diverter

Assembly A-22172. Actuators: coil.solenoid-34. Sensors: switch.matrix-44, switch.matrix-11, switch.matrix-76.

Coil 34 changes the upper ramp fork. Switch 44 entry, 11 made ramp and 76 top of ramp are ball sensors, not home contacts. Retained default closed; energizing raises the model and collision posts. Spring return restores closed. This is distinct from the danger-zone post.

## Left Slingshot

Assembly A-22206-2. Actuators: coil.solenoid-15. Sensors: switch.matrix-51.

Ball deflects left rubber, scoring switch 51 closes, and ROM coil 15 kicks it. Assembly has separate A-17800 kick and diode-equipped A-17794 scoring contacts. Animation returns to rest; a stuck contact is a fault.

## Right Slingshot

Assembly A-22206-2. Actuators: coil.solenoid-16. Sensors: switch.matrix-52.

Ball deflects right rubber and scoring switch 52; ROM coil 16 supplies rebound. A-17800 kick and A-17794 scoring contacts are separate. Retained animation springs back to rest.

## Lower Right Flipper

Assembly A-15849-R-4. Actuators: coil.solenoid-45, coil.solenoid-46. Sensors: switch.flipper-111, switch.flipper-112.

Single FL-15411 dual-winding flipper has power coil 45/hold coil 46, remapped from printed 29/30. Button opto 112 and EOS 111 are distinct. Retained hold callback animates motion; power delivers the stroke and hold maintains it. Spring return restores rest. No upper flipper is fitted.

## Lower Left Flipper

Assembly A-15849-L-4. Actuators: coil.solenoid-47, coil.solenoid-48. Sensors: switch.flipper-113, switch.flipper-114.

Single FL-15411 flipper has power coil 47/hold coil 48, printed 31/32. Button 114 and EOS 113 are distinct. Power gives stroke, hold maintains it, and spring return restores rest. Upper virtual 118 can reach ROM flipper control without a physical upper coil.

## Remaining evidence

Only positions are open. The contacts and optos on the rotating boxer, under the scoops, in the rope's cam, the speed bag, the up/down post and the flippers are hidden and stand at their assemblies. The scoops, the rope and its magnet, the corner eject, the catapult, the boxer's arms and motor, the ramp diverter and the speed-bag fists rest on the retained table's models. The five trough optos are spaced along the trough by the ball diameter. The danger-zone switch, the boxer's relay board and the two reflector flash lamps beside the ramps rest on the location drawings alone, and the back-panel flash lamps 19, 23 and 24 on the table. The two diodes of a life-bar lamp are set .010 to either side of the measured centre of their insert, the distance the board's component drawing prints; the photographs show the pairs but no diode was measured by itself. Seventeen general-illumination sockets are covered by a harness, wired out of sight, shown wired on one machine only or enclosed by no second picture.

Photographs of an underside with the harness folded back, a playfield stripped to its assemblies and a top view of the ramps would settle most of these.
