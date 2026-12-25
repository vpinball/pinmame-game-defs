# Guns N' Roses (Data East, 1994)

This definition describes the production machine and all three pinned 3.00 ROM
variants. It is partial for one reason: a few places on the playfield are not settled. The
seven trough switches have none, and those listed at the end are only observed. The I/O contract,
names, wiring, mechanisms and all other positions are settled.

Six balls circulate and one remains captive. Initialize trough switches 9-14
active before starting the controller. Switch 15 is a real seventh/right trough
sensor; VPW's virtual
staging is an implementation convenience. Boot/missing-ball diagnostics must
not be confused with a phantom contact. Gun switch 62, right shooter switch 16
and auto-launch coil 3 are separate from the rose-handle spring plunger and left
shooter switch 24.

The two three-drop banks latch independently; reset coil 12 clears switches
33/34/59 and reset coil 9 clears 36/35/57. Four captive DUFF standups 17-20 and
JAM lanes 21-23 are distinct. Special drivers 17-22 are CPU/PIA-driven; GnR has
no ssSw host autofire mapping. All 64 matrix lamps are fitted, including cabinet
lamp 63 Extra-Ball and 64 Credit; 55 has two playfield bulbs. Three center-playfield
magnets 51-53 mirror 37-39 and use the
factory latch permutation. Do not add three duplicate magnets at raw addresses.

Flippers use the SSFB, with timed 50 V power and lower 8 V holding circuits.
Physical EOS contacts are normally closed knockback retriggers outside the ROM
matrix. Consumer buttons 82 (right) and 84 (left) are copied to matrix 64/63;
direct writes to 63/64 cannot operate them. Active Switch Test calls those matrix
addresses RIGHT/LEFT END OF STROKE, but the pinned core proves they receive the
button copies. Public outputs 45-48 are synthetic controller states. Public 36
never drives a GnR coil. The upper staged flipper works through de.vbs/core.vbs
cvpmFlips2 direct callback capture while 23 enables flippers. A recreation must
provide the third physical flipper and staged host control without inventing
a CPU coil 36 or ROM switch 88. Its coil is 23-1100: the labels on two machines agree with the
assembly's parts list, and the 25-1100 of the coil chart is a misprint.

Output 10 selects the PPB left/right mux: 1-8 are mechanical left loads and 25-32
are right flasher banks. Output 11 is the general-illumination relay on the power supply
board. All four 6.3 VAC strings pass its closed contacts, so asserting 11 darkens the playfield,
the backbox and the coin door together; PinMAME models it as a #44 bulb with reversed brightness and
has no separate illumination output. The yellow string (with the coin door) and the violet string light
the playfield: twenty-three sockets under the board and at the slingshots, and four spotlights above it.
Each flasher bank has four bulbs: 14 playfield, 16 backbox insert and 2 rear playfield back-panel bulbs
in total. Bank 1R (public 25) has two playfield bulbs at the rear corners and two domes on the back panel.
Bank 2R lights the two clear domes at the right side, 3R two holes at the left side, 4R the window behind
the bumpers and the skull's window in front of the DUFF targets, 5R and 6R share the windows of
lamps 34 and 39, 7R has the two white windows under the R ramp and 8R the two yellow ones under the G ramp.
The PDF 40 / printed page 36 Backbox Flash Lamps drawing includes only 2R-8R.

Public 37-44 are the CPU board's printer port. Its three lowest lines also drive the magnet board, so
37-39 mirror the magnets 51-53. 40-44 carry only the audit printout, which waits for a printer that PinMAME
does not model, and stay 0; a coin on every chute and a game start moved none of the eight in any ROM set.

The older Team PP script shares glow objects, reverses output 31
and has bad l2/l3 timer bindings.
Those implementation defects stay in notes; they do not change factory wiring.

Positions use the player's view, x left to right and y rear to front. Flat parts were measured on
photographs of bare boards and wired undersides, raised lamps and ramp switches on photographs of assembled machines.
The Laser Kick's coil stands above the board in a recess below the left outlane. Six lamps on brackets, 9 and 36
on the apron, 35, 40, 54 and the second bulb of 55 over the ramps, have no window in the board; neither have 62 and the
first bulb of 55 at the shooter lanes. The brackets are thin: on one machine lamp 54 is bent 0.03 away.
The retained table draws the four ramp switches, the top switch of the left orbit and the two outer magnets 0.03 to 0.05
from the real parts, and its flipper objects include the upper-left pivot LeftFlipper1, which the older embedded
script moves with the lower-left flipper, while VPW supplies staged control.

ROM evidence uses the verified pinned DLL and US 3.00 in new empty state.
The bounded DMD adapter matches exact header pixels and waits for game-on 23
after transient service titles. Holding Start cycles all three magnets; in Laser
Kick Test, switch 54 fires 14, 37 fires 4, 39 fires 5 and 38 fires 6. Host left/right
buttons generate 47/48 and 45/46. Active Switch Test screenshots display bumper,
sling, trough and trigger names; public readback alone is never counted as proof.

French CPU/DMD and Dutch CPU differ; Dutch DMD contents match US under a
different filename. Sound images, controller transport and physical I/O are
shared. US DMD header templates are not verified for localized firmware.
Prototype extra standup/insert, captive rest-rollover and mini-loop contact are
not production fitment; historical unbuilt stage-lock ideas are not mechanisms.
Optional factory headphone jacks do not add PinMAME I/O.

Factory SB63 (October 4, 1994) addresses auto-launch failures; SB64 (November 1, 1994)
changes shooter-ramp mounting. Retained primary documents and secondary
prototype description stay external, hashed and attributable. No physical
ball-path force, animation timer or magnet radius is inferred from VPX tuning.

## Six-ball trough and lockout

Six active balls rest on 9-14; 15 is the seventh/right staging contact. Lock-ball assembly 500-5684-01 and trough are separate cooperating assemblies. Driver 1 operates the 25-1240 lockout linkage; driver 2 ejects with 23-800 toward shooter 16. VPW initializes 9-14 active, shifts its six kicker objects on a 300 ms timer, asserts 15 after SolTrough and clears it after SolRelease. Those local kicks are a surrogate, not proof of physical coil timing. Unexpected occupancy invokes ball search / missing-ball diagnostics.

## Gun trigger and right auto launch

Spring-return 22-600 striker auto launches the right shooter lane when the gun microswitch 62 requests launch. Gun 500-5834-00 has a trigger spring and no separate solenoid. The rose plunger is physically separate. SB63 addresses electrical launch failures: failed climbs can accumulate balls and overheat the coil. It describes a 3.00 watchdog disabling auto launch on repeated shooter-switch closures. SB64 lowers the rear ramp mount approximately half an inch and advances its entrance in the routed slots.

## Left rose handle manual shooter

Manual long-shaft spring plunger returns from pulled to released, propelling the left shooter lane. No CPU coil drives the rose handle. VPW shares a host plunger key with gun trigger, and permits rose pull/fire only when no ball is in the right shooter; do not merge those two physical controls.

## Upper-left ball eject

24-940 coil pulls a plunger/link and pivots an eject cam; spring restores it. Switch 37 reports an occupied cup. Driver 4 ejects, validated in the ROM kick test. Legacy upper-left VUK ID stays stable although the factory calls it Eject.

## Upper-right vertical up-kicker

25-1240 vertical striker lifts the captured ball into the upper wireform; 39 detects occupancy. Spring restores the plunger. Driver 5 fires in ROM kick test. VPW destroys/creates a ball on the wireform as a simulation technique.

## Center power scoop and Kick Big

Power scoop and 500-5740-00 Kick Big are separate assemblies working together. 38 is the scoop microswitch, driver 6 is a 50V 23-800 striker. VPW can retain up to three balls before kicking; destroy/create and timer logic implement a virtual stack, not additional sensors. ROM kick test confirms 38 to 6.

## G-ramp trap door and snake-pit route

28-1050 plunger, linkage pin and flap control a hole in the G ramp. VPW starts SolTrapDoor 0 closed; assertion opens the drop route and release restores the ramp route. The ramp enter/exit and funnel switches detect balls, not door position. No home/limit sensor is fitted in the complete switch chart.

## Right three-drop bank

Each target latches down on impact and closes its own switch; one 23-800 reset lifts all three. Bottom/middle/top are 36/35/57, not numeric order. Script holds closure until bank reset; stock BOM on page 61 includes unused 2/4-bank options that do not make this game a larger bank.

## Left three-drop bank

Each target latches down; one 23-800 reset lifts the whole bank. Bottom/middle/top 33/34/59. The exact scripts reset through driver 12.

## Left outlane Laser Kick

A 50V 23-800 striker returns a left-outlane ball to play; spring restores it. Outlane closure 54 fires 14 in the dedicated ROM test after game-on 23 enables outputs. It is distinct from manual shooter 24, though the retained table kicks its left-lane plunger for the effect.

## Captive DUFF ball and four standups

One captive ball strikes four DUFF standups; six other balls circulate. D/U/F/F are four distinct contacts, not duplicates. The historical prototype rest-rollover, mini-loop sensor and extra Time To Rock standup were removed before production and are not silently populated into unused addresses.

## Three center-playfield electromagnets

Three separately switched magnetic fields disturb rolling balls; no position marks, limit contacts or fourth magnet. Board Q1/Q2/Q3 map to center/left/right via the factory latch permutation and exact script. Hold Start in Magnet Test to cycle all three. They begin deenergized; GrabCenter=False means no scripted ball pinning. SB63 states that 3.00 turns the magnets off in multiball when a 50 V coil fires, reducing shared supply loading; the service-test traces do not independently exercise that gameplay condition. The 16 force radius is table tuning, not a factory measurement.

## Lower-left flipper

Cabinet-wired SSFB coil 22-1080: timed 50V actuation, 8VAC-derived holding power, spring return. Normally-closed physical EOS can retrigger power on knockback; it has no GnR ROM-readable address. Output 23 enables the host flipper controller; 47/48 are synthetic states, not additional physical coils.

## Lower-right flipper

Same SSFB timed power/hold topology with a right cabinet button. Host 82 copies to matrix 64 and fabricates 45/46 while 23 is enabled. Lower physical EOS belongs to the SSFB circuit and is not host 81.

## Staged upper-left flipper

Third physical flipper, driven directly by a staged cabinet contact through SSFB channel C. No upper EOS in the factory flipper chart. VPW cvpmFlips2 captures the callback keyed by 36 and invokes it from the host staged input; core cannot publish 36; do not invent an active ROM coil. The coil is 23-1100, 090-5030-00, as the assembly's parts list says and as the label on the coils of two machines confirms; the 25-1100 of the coil chart is a misprint.

## Left turbo bumper

Ball impact tilts the skirt and closes the leaf contact; the ROM drives the 23-800 coil, pulling the plunger/yoke and rod/ring down to repel the ball. The spring restores the resting ring. GnR has no ssSw array; do not add host autofire bypasses.

## Bottom turbo bumper

Ball impact tilts the skirt and closes the leaf contact; the ROM drives the 23-800 coil, pulling the plunger/yoke and rod/ring down to repel the ball. The spring restores the resting ring. GnR has no ssSw array; do not add host autofire bypasses.

## Right turbo bumper

Ball impact tilts the skirt and closes the leaf contact; the ROM drives the 23-800 coil, pulling the plunger/yoke and rod/ring down to repel the ball. The spring restores the resting ring. GnR has no ssSw array; do not add host autofire bypasses.

## Left slingshot

Two leaf contacts detect rubber deflection through one matrix circuit. The ROM drives the 23-800 coil; its plunger/link pivots the arm and tip into the rubber to repel the ball, and the spring restores the resting arm. The top assembly rotates the coil 90 degrees. GnR has no ssSw array; do not add host autofire bypasses.

## Right slingshot

Two leaf contacts detect rubber deflection through one matrix circuit. The ROM drives the 23-800 coil; its plunger/link pivots the arm and tip into the rubber to repel the ball, and the spring restores the resting arm. The top assembly rotates the coil 90 degrees. GnR has no ssSw array; do not add host autofire bypasses.

## Top slingshot

Two leaf contacts detect rubber deflection through one matrix circuit. The ROM drives the 23-800 coil; its plunger/link pivots the arm and tip into the rubber to repel the ball, and the spring restores the resting arm. The top assembly rotates the coil 90 degrees. GnR has no ssSw array; do not add host autofire bypasses.

## Cabinet knocker

23-800 striker hits the cabinet stop and spring returns; no position sensor or playfield emitter.

## Evidence and remaining work

Factory transcriptions: evidence/excerpts/data-east/guns-n-roses-1994/. Positions: reports/spatial/data-east/guns-n-roses-1994.md, with the photo register and cameras in tools/seeds/data-east/guns-n-roses-1994-photo-register.json and guns-n-roses-1994-photo-cameras.json beside it. Runtime hashes and expected transitions: tools/guns_n_roses_runtime.json, tools/guns_n_roses_printer.json and reusable tools/harness-scenarios/gnr-300-magnet-laser.json. Complete originals, extraction manifests, ROM inventory, fresh-state traces and native renders remain under the external working root.

Remaining, with the way to settle each:

- The trough switches 9 to 15 have no place, and coil 1, the trough's lockout, only the end of a drawing's arrow. A photograph of the trough with the apron off would settle all eight.
- The switch at the G ramp's exit (52) was measured on photographs, but beyond the parts of the board that they were checked on. Photographs with a flat part to its left in view would settle it.
- The two domes of bank 1R on the back panel need a straight view of the panel on two machines.
- One of the two holes of bank 3R needs a picture of the wires at its socket.
- The four spotlights can be turned and stand elsewhere on another machine; they are placed as one machine has them.
- Ten further holes may hold illumination bulbs. A lit photograph without ramps would show them.
