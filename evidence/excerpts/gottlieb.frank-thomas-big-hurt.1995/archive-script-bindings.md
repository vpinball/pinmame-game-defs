# Big Hurt (Gottlieb 1995).vpx: controller bindings

Source: the embedded script of the retained second table `Big Hurt (Gottlieb 1995).vpx` (table SHA-256
`0069389ad74fa97cf0b01fadf90fba9717d9105c4ea38d8d9e64e967dff3c574`), extracted with vpxtool as `script.vbs` (SHA-256
`f6c5d214be1d75ce48f549dc198539f173a5c00bc643fa8b8a1fd92c7ab4ffbf`). The file names no author. It is a different build from
ninuzzu's: other object names, another trough and ramp model, and other bounds. Used to compare each bound object's
position. Line numbers are the extracted file's.

| Line | Text |
| --- | --- |
| 18-37 | the same coil callbacks for 5-14, 16, 17, 25, 26 and 28-30 under its own handler names; `SolCallBack(16) = "SolPlungergate"`, `(17) = "SolTopgate"` |
| 55-59 | `SolCallback(18) = "vpmFlasher Flasher18,"` ... `(22) = "vpmFlasher Flasher22,"` |
| 62-69 | `SolCallBack(51) = "vpmFlasher F1,"` ... `(58) = "vpmFlasher F8,"` for the auxiliary board, addresses PinMAME never publishes |
| 145 | `vpmNudge.TiltSwitch = 151` |
| 150-151 | `bsTrough.InitSw 24,14,0,0,0,0,0,0` · `bsTrough.InitKick BallRelease,110,8` |
| 233-241 | `sw21_Hit`, `sw22_Hit`, `sw110_Hit` add the ball to their stacks; `Kicker26_Hit` (the bullpen hole) sends it to the stack of 21 |
| 244-249 | `sw100_Hit` pulses 100 and sends the ball to the stack of 110 |
| 173, 252-254 | `dtDrop.InitDrop Array(sw7,sw17,sw27),Array(7,17,27)`; the hit handlers are named `Sw25_Dropped`, `Sw26_Dropped` and `Sw27_Dropped`, which match none of the three wall targets |
| 257-258 | `Bumper1_Hit` pulses 10 · `Bumper2_Hit` pulses 11 |
| 261-292 | the rollovers, optos and targets, each writing its own number |
| 431, 437 | `If BallSpeed > 15 Then vpmTimer.PulseSw 117 'Glove all the way` |
| 516-591 | `UpdateLamps`: `NfadeL n, Light<n>` for each insert lamp, `Flash 42, F42` ... `47, F47`, `91, F91` ... `93, F93`; 94-97 commented out as left and right ramp |
| 737-756 | `RightSlingShot_Slingshot` pulses 13 · `LeftSlingShot_Slingshot` pulses 12 |
