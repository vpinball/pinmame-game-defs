# Indiana Jones (Stern, 2008)

Coverage: **partial - I/O, wiring, mechanisms and variants validated; exact spatial placements pending.**

Stern Pinball, April 2008, model I-00A4, S.A.M. board system (IPDB 5306, OPDB `G4e1d-MJ5Bj`). Design John Borg, art Kevin O'Connor. Two flippers, four pop bumpers, four slingshots, an Ark that holds four balls in play, a motorized temple captive-ball target, the Cairo Swordsman gate, the Holy Grail scoop and an eight-ball game. Every `ij4_` driver in pinned PinMAME is a firmware revision or language of this one machine.

## Identity and evidence precedence

- Physical facts (wiring, parts, quantities, locations) come from the Stern service manual (Internet Archive `Stern_Pinball_Indiana_Jones_Manual`, 203 pages). Its text layer uses a shifted font encoding and prints phantom D.O.T.S. and NOT USED marks, so every table was read from renders. The transcriptions are under `evidence/excerpts/stern.indiana-jones.2008/`.
- Names and public addresses come from the ROM's own service tests on fresh NVRAM: the switch, dedicated-switch, coil and lamp tests of ij4_210 (V2.10). The ROM prints each device's name and wire colours, and the harness records which public address changed (`rom-service-tests.md`, `evidence/runtime/sam/indiana-jones-stern-ij4_210-*.json`).
- Controller-facing behaviour (pulse or hold, ball stacks) follows the known-working Hanibal 2.6 table. Its embedded script is the pinned jsm174 corpus script for that table.
- Emulator facts come from pinned `sam.c` (46e1a01a).

## What the ROM tests settle

- **Switches.** All 64 ROM switch names match the manual's grid, with the same drive/return wire colours. Switch 34 is "SWITCH #34", printed NOT USED in the manual. The playfield matrix is active-high at the public interface. `normally_closed` is false throughout, including the optos 21, 22, 39, 40 and 64, whose receiver outputs close while the beam is blocked.
- **Dedicated switches.** D-1 to D-24 sit at the usual S.A.M. public addresses (65-72, 84/83/82/81, 88/87/86/85, -7 to 0). Holding a flipper button makes the switch test show the end-of-stroke bit of the pair, because `samswitch_r` copies the button bit into the EOS bit of the word the CPU reads. The public EOS switches 83 and 81 themselves stay at 0. Holding 84 or 82 also fires flipper coil 15 or 16. D-13 to D-16 (upper flippers) are greyed out in the manual and fitted to nothing.
- **Coils.** The Single Coil Test walks #1-#32 and then the three auxiliary LED flash rows #36 FLASH: ARK LEDS (X2), #37 FLASH: SWORDSMAN LEDS and #38 FLASH: SKULL LEDS.
  - Each position fires exactly the public solenoid of the same number, except #24 OPTIONAL COIL, which publishes nothing.
  - #36-#38 drive public **54, 55 and 56**. That is pinned PinMAME's AUX_DRV latch, data bits 3-5, typed as LED outputs.
  - The motor tests (#6 temple, #27 Ark, #30 Swordsman) keep their output on until a limit switch changes. Public 6 turned off when switch 53 opened, 27 when switch 50 closed, and 30 when switch 64 closed. Without that the test stalls on #6.
- **Lamps.** Lamp test position n lights public lamp n, for all 80. Names match the manual, with two literal differences: lamp 12 prints LIGHT MYSTERY against the manual's LITE MYSTERY, and lamp 46 prints X MARKS THE SPOT against the manual's 2X MARKS THE SPOT. Lamps 3-6, 17, 18, 40, 44, 57-59, 74-76 and 78 print NOT USED.
- **Power-up.** On fresh NVRAM the ROM runs what looks like an Ark load. The harness models no ball travel:
  - Q1 fires with the Ark diverter Q7, and Q6 and Q27 cycle.
  - About 26 s later the autoplunger Q2 fires with Q7 again.
  - Start then began no game. The run does not show which condition the ROM was waiting for.
  - Public 24 pulses six times across the six coin inputs and Start, not in step with them, which fits a coin meter.
  - GI 0 comes on within the first second.

## Ball transport

Eight balls are installed in the trough, and four of them feed automatically into the Ark. The trough is a five-ball assembly (500-6318-25-ND). The four balls that stay in it rest on switches 18-21, which the manual calls the 4-ball trough: 21 is the up-kicker opto at the right end and 22 the jam opto above it. Switch 17 (Ark Auto Load) is the fifth position, at the end away from the up-kicker, and tells the ROM that more than four balls are in the trough. Q1 kicks the ball at 21 up into the shooter lane (switch 23), and the player plunges it or the autoplunger Q2 fires it.

The Ark is loaded from the playfield. The ramp diverter Q7 sends a ball into the Ark, and opto 39 sees it enter. The Ark motor Q27 opens the lid and spits the four balls out for multiball. The retained script models eight balls in its trough stack (21, 20, 19, 18, 17) and a four-ball Ark.

## Playfield mechanisms

- **Ark.** Diverter Q7, entry opto 39, hit opto 40 (both with the amplifier PCB for opto switches 39 and 40), magnet Q3 in front, lid motor Q27, and switches 50 (up) and 51 (down). Q27 is a 24 VDC 12 RPM motor in the Ark bottom assembly. The adjustments DISABLE ARK MOTOR and DISABLE ARK DIVERTER name switches 39, 50 and 51. Lights: the Ark LED flash boards (public 54, two boards) and the Ark front flash lamp Q29.
- **Temple.** Q6 drives relay 500-6700-00, which switches 24 VAC to a one-direction 12 RPM synchronous motor (511-5063-00). A driver disc and linkage raise and lower the Temple Newton captive-ball target (500-7119-NP). Switches 52 (up) and 53 (down) sit beside the disc. The assembly holds two captive balls, which hit the temple stand-up 59. Because the motor turns one way only, a recreation should drive the target through a full up-down cycle while the relay is on, rather than reversing the motor.
- **Upper captive balls.** Three captive balls sit above the top pop bumper, held by a plate and a wire form. Two microswitches on one bracket (500-5112-00) report the top (61) and bottom (62) ball positions. This assembly has no motor and is separate from the Temple.
- **Cairo Swordsman.** Q30 drives a second relay 500-6700-00 and a motor of the same electrical type with its shaft modified by a hole (511-5063-02 with its connector, 041-5103-02 alone), mounted upside-down. Its shaft turns the Swordsman gate weldment above the Map Room. Switch 63 marks the back position, and opto interrupter PCB 520-5251-00 (switch 64) marks forward. The Swordsman LED flash board is public 55.
- **Grail scoop.** A ball entering the Temple of Doom drops through the transfer trough (switch 12) to the scoop under the Holy Grail (switch 11). Q4 ejects it. Two lamps belong to the Grail and are not inserts: 80 (GRAIL), an amber #555 inside the cup, and 73 (MYSTERY), an amber #44 on the plate under it.
- **Map eject.** Hole switch 45, kicker Q26.
- **Ramp ball stop.** Q5, with no position switch.
- **Bumpers and slingshots.**
  - Pop bumpers: Q9/30 left, Q10/31 top, Q11/32 bottom, Q12/33 right. Their white LEDs are lamps 60-63.
  - Lower slingshots: Q17/26 and Q18/27.
  - Upper slingshots in the captive-ball area: Q13/46 and Q14/47.
  - Every slingshot assembly has two blade switches on its one address.
- **Optional devices.** Shaker motor kit 502-5027-00 on Q8 (its own PCB 520-5065-00 turns the 16 VAC feed into the motor's 12 VDC), coin meter on Q24, and a ticket dispenser with ticket meter on the backbox auxiliary driver PCB 520-5068-01. The manual numbers those outputs #33 (ticket advance), #34 (ticket meter) and #35 (switched ground). PinMAME publishes none of them; its public solenoid 33 is the synthetic game-on state.

## Lighting

- Twenty of the inserts (the five-step Raiders, Temple, Crusade and Kingdom ladders) share one lamp PCB, 520-5287-00, with its own connectors J1 and J2.
- 80 lamp-matrix addresses: two auxiliary columns of the S.A.M. matrix give lamps 65-80. Bulbs are mostly #555; #44 at 7, 8 and 65; #44 amber at 73; #555 amber at 80 (the lamp grid prints clear, the Grail parts page and the bulb table amber); white LEDs at 60-63.
- Flash lamps (#89) are Q19-Q23, Q25, Q28, Q29, Q31 and Q32. Q21, Q25 and Q29 drive two bulbs each, and Q31 drives three. The coil chart prints no "(X2)" for Q29 and the I/O board wiring page prints "X1", but the location drawing shows two lamps in front of the Ark in both views, and the parts page's 15 #89 bulbs and 15 sockets only add up with two. Q28 is on the back panel.
- Four LED flash boards (PCB 520-5289-00), two on the Ark and one each on the Swordsman and the skull, hang on three outputs. They are driven directly from data lines on the I/O Power Driver board's connector J2, with no strobe. They are public 54-56.
- G.I. is one public channel, GI 0: the relay RLY1 that switches all four fused 5.7 VAC circuits on J15. In total that is 54 #44 and 6 #555 bulbs, including the back panel and the US coin door (the European door has three bulbs instead of two). Circuit 1 lights the upper left corner (14), circuit 2 the left side and the upper right corner (16), circuit 3 the back panel (10) and the coin door (2), and circuit 4 the right side (18). Four of the #555 bulbs sit above the playfield in reflectors: behind the top pop bumper, by the ramp above the JONES targets, and on both lower slingshot plastics. The manual notes that quantities may change.
- Pinned PinMAME types public lamp 27 as an LED strobe output, labelled "Bumper 3 LEDs". Lamp 27 is the INDY letter I insert, a #555 bulb, so a consumer receives an LED-shaped brightness there.

## Spatial placement

Placements come from two places: the stored centres of the retained Hanibal 2.6 table's objects, normalized with the repository helper, and measurements on the manual's own drawings. The drawing check validates 58 of the 58 table placements it covers: 29 stand-up targets and rollovers against DR.5, and 29 G.I. sockets against the G.I. wiring page. Another 33 placements were measured on the drawings, because the table lacks the part or puts it elsewhere; they stay `observed`.

Measured on the drawings:

- Trough switches 17-20, and the wire gates of switches 48, 49 and 60. The table's triggers for those gates lie 0.08 to 0.16 further along their ramps.
- Flash lamps 19, 20, 23, 29 (two), 31 (three) and 32. The table has no light for 20 or 23, and has too few or displaced lights for the others.
- The G.I. sockets the table draws no bulb at, and the four G.I. reflectors.

Some placements are projections:

- Trough switches 21 and 22 use the BallRelease kicker.
- The Ark and temple motor switches use the Ark platform and temple base.
- The Swordsman switches and relay use the Swordsman's flasher light.
- Lamps 60-63 use their bumper centres, lamps 73 and 80 use the table's lights at the Grail, and the other lamps use the insert lights the script binds.
- The ten back-panel G.I. bulbs use the table's back-panel lights.
- Coils use the part they move, not the coil body.
- Each slingshot switch has one point for its two blades.
- Back-panel flash lamp 28 uses the table's Flasher28n light.

## Retained table defects (not machine facts)

- The script binds the Ark, Swordsman and Skull LED flashers to SolCallback 36, 37 and 38. Pinned PinMAME publishes them at 54, 55 and 56, so those handlers never fire. A consumer must bind 54-56.
- Flashes 20 and 23 show nothing. Their callbacks call SetLamp, whose writes are commented out.
- The table does not bind lamps 60-63. It lights its bumper lights on bumper hits instead.
- The script writes switch 40 (hit Ark opto) closed in Table_Init. It pulses switch 59 from its TempleWall2 object, and switch 60 from TriggerSW60 (its sw60 trigger subs are commented out).

## Variants

- `ij4_113`, `ij4_114`, `ij4_116` and `ij4_210`, each with French, German, Italian and Spanish language drivers (`ij4_210f` only for V2.10), share PinMAME's game data.
- Only the ij4_210 drivers have a fast-flip address in pinned `sam.c`. Only they publish the synthetic game-on solenoid 33, and the older firmware leaves it at 0.

## What remains

- Spatial placement is the open requirement. Every used playfield device has a position, but the projected and measured ones need a second source, such as playfield photographs, before they can be validated.
- No retained run observes solenoid 33 asserted. That would need a harness scenario that reaches a game in progress, probably by moving balls through the trough and the Ark.
- The assemblies-and-circuits excerpt is a candidate transcription that has not been checked cell by cell against the renders.

## Sources

Manual: Internet Archive `Stern_Pinball_Indiana_Jones_Manual`, SHA-256 `47608a85…`. Table: `Indiana Jones (Stern 2008)-Hanibal-2.6.vpx`, SHA-256 `8dbacf1a…`. Pinned PinMAME `46e1a01a`. IPDB 5306. The full source records are in the definition.
