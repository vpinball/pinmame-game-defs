# NASCAR — Functionality Test and NASCAR Diagnostics

Transcribed from `Nascar_Manual.pdf`, PDF pages 2 (inside front cover), 15-16 (printed pages `iii`-`iv`, "OPERATOR
ALERT: NASCAR PINBALL GAME FUNCTIONALITY TEST", SPI `756-5038-86`), and 43-44 (Section 3, Chapter 2, printed pages
27-28, "NASCAR DIAGNOSTICS"). Every excerpt was read from 150 dpi renders.

## Inside Front Cover (PDF page 2)

- `For Proper Operation of this Pinball Game, (4) Pinballs must be installed in the Ball Trough!`
- Adjustment decals shown for the Car Target Drive (`DO NOT OVER-TIGHTEN STOP NUTS! TIGHTEN until SNUG, then BACK OFF 1/2 turn`) and Left & Right Diverter Assemblies (set screw adjustment holding diverter blade open while pushing plunger to coil stop).

## Functionality Test highlights (PDF pages 15-16, printed iii-iv)

- **Pitch & balls (Steps 1-2):** `6.5°` playfield pitch required for the perimeter race track ("The race track feature assumes a game pitch of 6.5°. Pitching the game MORE steeply than this may cause problems with the race tracks ability to propel the balls all the way around the circumference of the game."); 4 pinballs installed in the trough (plus 2 captive balls on the playfield).
- **Race Track (Steps 9-10):** Plunging launches the ball onto the full-perimeter race track; it orbits counterclockwise around the game via the magnetic accelerators, then enters the main playfield when the **Right Diverter Gate** (curved blade, `Q21`) opens.
- **3-Bank Drop Targets (Step 11):** Knocking down all 3 drop targets on the right resets the bank (`Q12`).
- **Pit Lane 3-Ball Lock & 2-Post Diverter (Steps 12, 24):** Dropping a ball into Pit Lane on the left activates the 2-Post Ball Diverter: the right post (`Q28`) releases the ball back onto the main playfield; during Multiball (Step 24), once all 4 RACE letters are lit, the rotating car assembly parks itself across the Left Ramp to block the first two lock shots so both balls fall into Pit Lane and stay locked, then moves out of the way so the third Left Ramp shot enters the rear kicker (`SW. 23`/`Q3`) to start main Multiball, after which the left post (`Q27`) releases one ball from Pit Lane onto the outer race track while the other two play on the main playfield.
- **Rotating Car in NASCAR Hauler & Left/Right Ramps (Steps 13-16, 24):** The Rotating Car (`Q4` motor) normally spins inside the hauler at the top of the Left Ramp. Missing the spinning car sends the ball into the rear Truck Ramp Kicker (`SW. 23` / `Q3`), which kicks it to the Right Ramp, where the Right Ramp Diverter (`SW. 24` / `Q13`) directs it to the left flipper. Hitting the spinning car awards "move up 1 position in the race" and rolls the ball back against the wire gate and left onto Pit Lane. During the ball-lock sequence (Step 24), the assembly parks across the ramp to deflect the first two balls into Pit Lane and then moves clear for the third shot to enter the rear kicker and start Multiball. Two optos on the hauler (`SW. 20` / `SW. 21`) report car position and ramp make.
- **Captive Ball (Step 18):** Two captive steel balls (Newton ball) on the right side strike the Captive Ball Standup (`SW. 38`).
- **Test Car & Garage Up-Down Scoop (Steps 19-21):** Hitting the Test Car (`SW. 40`) raises the car above the playfield (`Q14`, opening `SW. 39` Car Mech Down); shooting the exposed Garage VUK (`SW. 52`) pops the ball back out via `Q6`.
- **Center Drain / Track Exit Popper (Step 23):** A drained ball drops into the center drain under-trough and is popped up into the 4-ball trough by the lower drain popper (`SW. 30` / `Q7`).

## NASCAR Diagnostics Menu (`NASC` icon, PDF pages 43-44, printed 27-28)

- **Track Diagnostics Test (`TRAK`):**
  - `The OPTO Switches to be tested are in the following order (ball runs on the track counter-clockwise only): 48, 47, 37, 35 & 34. The Accelerator Magnet Coils are Q20, Q25 and Q26, respectively.`
  - `The OPTOs are labeled in order: H0 (SW. 48), H1 (SW. 47), L0 (SW. 37), L1 (SW. 35) and L2 (SW. 34). As the ball leaves the Shooter Lane (groove), H0 is the first OPTO and H1 is the second OPTO for the Upper (High) 1-Coil Magnet Accelerator (Q20). L0 is the first OPTO, L1 is the second OPTO and L2 is the third OPTO for the Lower (Low) 2-Coil Magnet Accelerator (Q25 & Q26).`
- **Truck Diagnostics Test (`SEMI`):**
  - Monitors Left Ramp OPTO (`21`) and Semi-Truck (Hauler) OPTO (`20`).
  - `The OPTO status monitor will illuminate when an OPTO's beam is blocked and will remain illuminated as long as the OPTO is closed.`
  - `HIDE CAR TEST`: turns motor (`Q4`) until car is hidden (`Truck OPTO` extinguished, `20 = 0`).
  - `SHOW CAR TEST`: turns motor (`Q4`) until car is in view (`Truck OPTO` illuminated, `20 = 1`).
- **Car Diagnostics Test (`CAR`):**
  - Monitors `36 (STAND-UP TARGETS X2)`, `40 (TEST CAR)`, `39 (CAR DOWN)` and `52 (Vertical Up-Kicker)`.
  - `In the PLAY TEST the car will raise when it's struck, lower when the stand-up targets are struck and operate the Vertical Up-Kicker (VUK) when the ball enters the Garage (Up-Down) Scoop.`
