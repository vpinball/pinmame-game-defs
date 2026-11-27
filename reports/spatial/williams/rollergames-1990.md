# Rollergames spatial audit

Coverage is partial. Positions use x=0 at left and y=0 at the rear.

VPX `RollerGames (Drop Target Mod) - (Williams 1990) 1.2.vpx` SHA-256 `6386aabd86b326a2cd2f60ca22247d4881bab9f0e2242b116e2bbbcb15507be2`.
Embedded script SHA-256 `253b1e2c88d69cb3dfb2fceaae682f39b481eb3d9a24d4bbe56ec2fa7abdc57e`.
Operations manual SHA-256 `02d97cdc76cdfff50c58dffa6ba7873fef620116f5f08e5ab42150e361a6d880`.
vpxtool git:v0.33.3 extracted 917 files and 173704155 bytes.
Full manifest SHA-256 `39392e9b5c6c71e438d3846c890003de3a013a1d011c3ecc68a259d8877850bd`. The manifest uses case-sensitive relative POSIX paths, file sizes and SHA-256, serialized as compact sorted-key JSON plus a final LF.

VPX bounds are (0, 0) to (952, 2162). The normalization subtracts the left/top bounds and divides by width/height, rounded to six places.

The local table runs rollr_l2 and is the only geometry source. Its object centers are observed positions, not surveyed sockets: no control-point registration ties the manual's top-view drawings or the IPDB photographs to the VPX frame.
The table models the trough (9, 11-13) and the wall lock (53, 54) as virtual ball stacks, so those switches have no object. Outhole switch 9 and the outhole kicker (1) are projected onto the Drain kicker where the ball enters the stack; trough switches 11-13 and lock switches 53 and 54 stay unplaced.
Three-bank reset 6 is projected onto the middle drop target, the slingshot coils and switches onto the sling event walls, and the jet coils onto the bumper centers.
Ramp diverter 18 rotates two table walls (RampDiverter and RampDiverter2) and stays unplaced.
The table numbers its flasher objects one ahead of the manual (SolFlasher26 lights Flasher3), so its flasher objects are not proof of the physical domes; no flasher is placed.
Matrix lamps 9-64 have no placement. The table models no lamp bulb or socket under the playfield: each script-bound light is an insert overlay (image Playfield, no bulb mesh, insert-shaped outline), which marks the insert, not the bulb. The overlays the script binds are listed below for reference; a table that models the insert bulbs, or the manual's lamp drawing (PDF page 79) measured against table controls, would place them.
Lamp 40 lights one insert at each return lane (Light40 and Light40a). Lamp 45 lights one insert at each outlane, but the table binds only Light45 on the right; its left overlay, Light66, is bound to no lamp. Lamp 55 lights the ball popper insert (Light55) and the DEEP FREEZE insert at the magnet (IPDB 34189 and 38881); the table's overlay there, Light67, is bound to no lamp.
Playfield G.I. (11) is placed at the 19 bulb lights the table models in aGiLights, which SolGi switches from 11, after collapsing two render doubles to the member with the smaller falloff (gi15 for gi3, gi16 for gi1): 17 placements. The table's grouping gives no bulb count, no machine-side drawing places the G.I. sockets, and the relay board under the playfield is not placed. The insert-panel G.I. (10) is in the backbox.
SKATE targets 25-29 are standup HitTargets in the table, as on production machines (addendum; IPDB photograph 38883).

## Observed placements (69)

| Group | Address | VPX item | Raw x, y | Normalized x, y | Evidence role |
| --- | --- | --- | --- | --- | --- |
| pinmame.input.switch | 9 | `gameitems/Kicker.Drain.json` | 506.90436, 2055.9292 | 0.532463, 0.950939 | Projection of the trough stack's outhole switch onto the Drain kicker where the ball enters the trough |
| pinmame.input.switch | 14 | `gameitems/Kicker.UpperKickBack.json` | 51.2859, 786.41473 | 0.053872, 0.363744 | Script-bound bsULock saucer switch on the upper kickback kicker |
| pinmame.input.switch | 16 | `gameitems/Kicker.Sw16.json` | 286.7535, 745.7137 | 0.301212, 0.344918 | Script-bound bsVuk saucer switch on the ball popper kicker |
| pinmame.input.switch | 18 | `gameitems/Trigger.Sw18.json` | 740.2349, 1620.6807 | 0.777558, 0.749621 | Script-bound rollover trigger center |
| pinmame.input.switch | 19 | `gameitems/Trigger.Sw19.json` | 806.9685, 1671.8475 | 0.847656, 0.773287 | Script-bound rollover trigger center |
| pinmame.input.switch | 20 | `gameitems/Trigger.Sw20.json` | 892.6527, 1961.8727 | 0.93766, 0.907434 | Script-bound rollover trigger center |
| pinmame.input.switch | 21 | `gameitems/Trigger.Sw21.json` | 157.56967, 159.34218 | 0.165514, 0.073701 | Script-bound rollover trigger center |
| pinmame.input.switch | 22 | `gameitems/Trigger.Sw22.json` | 844.5925, 121.54733 | 0.887177, 0.05622 | Script-bound rollover trigger center |
| pinmame.input.switch | 40 | `gameitems/Trigger.Sw40.json` | 48.34145, 1740.7766 | 0.050779, 0.80517 | Script-bound rollover trigger center |
| pinmame.input.switch | 44 | `gameitems/Trigger.Sw44.json` | 218.31137, 289.3507 | 0.229319, 0.133835 | Script-bound rollover trigger center |
| pinmame.input.switch | 46 | `gameitems/Trigger.Sw46.json` | 519.8868, 176.62149 | 0.5461, 0.081694 | Script-bound rollover trigger center |
| pinmame.input.switch | 47 | `gameitems/Trigger.Sw47.json` | 619.9147, 181.56842 | 0.651171, 0.083982 | Script-bound rollover trigger center |
| pinmame.input.switch | 48 | `gameitems/Trigger.Sw48.json` | 721.2707, 177.05585 | 0.757637, 0.081894 | Script-bound rollover trigger center |
| pinmame.input.switch | 56 | `gameitems/Trigger.Sw56.json` | 114.062706, 1619.2233 | 0.119814, 0.748947 | Script-bound rollover trigger center |
| pinmame.input.switch | 52 | `gameitems/Trigger.sw52.json` | 656.948, 482.8228 | 0.690071, 0.223322 | Script-bound ramp entry trigger center |
| pinmame.input.switch | 38 | `gameitems/Trigger.Sw38.json` | 177.5204, 116.145164 | 0.186471, 0.053721 | Script-bound diverter ramp trigger center |
| pinmame.input.switch | 39 | `gameitems/Trigger.Sw39.json` | 468.50928, 102.482925 | 0.492132, 0.047402 | Script-bound diverter ramp trigger center |
| pinmame.input.switch | 23 | `gameitems/Spinner.Sw23.json` | 159.40712, 680.3727 | 0.167444, 0.314696 | Script-bound spinner center |
| pinmame.input.switch | 24 | `gameitems/Spinner.Sw24.json` | 841.003, 536.9769 | 0.883407, 0.24837 | Script-bound spinner center |
| pinmame.input.switch | 25 | `gameitems/HitTarget.sw25.json` | 164.73831, 1050.6396 | 0.173044, 0.485957 | Script-bound standup target center |
| pinmame.input.switch | 26 | `gameitems/HitTarget.sw26.json` | 162.24637, 1111.3817 | 0.170427, 0.514053 | Script-bound standup target center |
| pinmame.input.switch | 27 | `gameitems/HitTarget.sw27.json` | 160.3774, 1171.8121 | 0.168464, 0.542004 | Script-bound standup target center |
| pinmame.input.switch | 28 | `gameitems/HitTarget.sw28.json` | 156.63942, 1229.127 | 0.164537, 0.568514 | Script-bound standup target center |
| pinmame.input.switch | 29 | `gameitems/HitTarget.sw29.json` | 153.83598, 1287.6885 | 0.161592, 0.595601 | Script-bound standup target center |
| pinmame.input.switch | 30 | `gameitems/HitTarget.sw30.json` | 767.66925, 1154.2678 | 0.806375, 0.533889 | Script-bound standup target center |
| pinmame.input.switch | 31 | `gameitems/HitTarget.sw31.json` | 790.69543, 1199.7928 | 0.830562, 0.554946 | Script-bound standup target center |
| pinmame.input.switch | 32 | `gameitems/HitTarget.sw32.json` | 812.47174, 1245.7081 | 0.853437, 0.576183 | Script-bound standup target center |
| pinmame.input.switch | 41 | `gameitems/HitTarget.sw41.json` | 352.52985, 368.86157 | 0.370304, 0.170611 | Script-bound standup target center |
| pinmame.input.switch | 42 | `gameitems/HitTarget.sw42.json` | 350.0379, 429.60364 | 0.367687, 0.198707 | Script-bound standup target center |
| pinmame.input.switch | 43 | `gameitems/HitTarget.sw43.json` | 348.1689, 490.03406 | 0.365724, 0.226658 | Script-bound standup target center |
| pinmame.input.switch | 49 | `gameitems/HitTarget.Sw49.json` | 518.127, 636.6968 | 0.544251, 0.294494 | Script-bound drop target center; the opto sits behind this target |
| pinmame.input.switch | 50 | `gameitems/HitTarget.Sw50.json` | 570.1816, 663.8316 | 0.59893, 0.307045 | Script-bound drop target center; the opto sits behind this target |
| pinmame.input.switch | 51 | `gameitems/HitTarget.Sw51.json` | 624.45123, 691.5202 | 0.655936, 0.319852 | Script-bound drop target center; the opto sits behind this target |
| pinmame.input.switch | 33 | `gameitems/Wall.LeftSlingshot.json` | 205.318265, 1594.469525 | 0.21567, 0.737497 | Sling event wall centroid, projected to the paired contacts |
| pinmame.input.switch | 34 | `gameitems/Wall.RightSlingshot.json` | 645.8482725, 1597.544925 | 0.678412, 0.73892 | Sling event wall centroid, projected to the paired contacts |
| pinmame.input.switch | 35 | `gameitems/Bumper.Bumper1b.json` | 557.5748, 369.53076 | 0.585688, 0.170921 | Script-bound bumper center |
| pinmame.input.switch | 36 | `gameitems/Bumper.Bumper2b.json` | 749.3906, 431.1013 | 0.787175, 0.199399 | Script-bound bumper center |
| pinmame.input.switch | 37 | `gameitems/Bumper.Bumper3b.json` | 604.691, 568.92505 | 0.63518, 0.263148 | Script-bound bumper center |
| pinmame.output.solenoid | 1 | `gameitems/Kicker.Drain.json` | 506.90436, 2055.9292 | 0.532463, 0.950939 | Projection of the outhole kicker onto the Drain kicker (bsTrough.SolIn) |
| pinmame.output.solenoid | 2 | `gameitems/Kicker.BallRelease.json` | 821.76807, 1884.2036 | 0.863202, 0.87151 | Shooter lane feeder at the trough's BallRelease exit kicker (bsTrough.SolOut) |
| pinmame.output.solenoid | 4 | `gameitems/Kicker.Sw16.json` | 286.7535, 745.7137 | 0.301212, 0.344918 | Ball popper at its saucer kicker (bsVuk.SolOut) |
| pinmame.output.solenoid | 6 | `gameitems/HitTarget.Sw50.json` | 570.1816, 663.8316 | 0.59893, 0.307045 | Projection of the three-bank reset onto the middle drop target |
| pinmame.output.solenoid | 8 | `gameitems/Flipper.LockDiverter.json` | 857.1464, 1020.6331 | 0.900364, 0.472078 | Script-bound lock diverter pivot (vpmSolDiverter LockDiverter) |
| pinmame.output.solenoid | 13 | `gameitems/Kicker.UpperKickBack.json` | 51.2859, 786.41473 | 0.053872, 0.363744 | Upper kickback at its saucer kicker (bsULock.SolOut) |
| pinmame.output.solenoid | 14 | `gameitems/Kicker.KickBack.json` | 888.1242, 1113.6245 | 0.932904, 0.51509 | Lock kickback at the lock stack's exit kicker (bslLock.ExitSol_On) |
| pinmame.output.solenoid | 15 | `gameitems/Wall.LeftSlingshot.json` | 205.318265, 1594.469525 | 0.21567, 0.737497 | Sling event wall centroid, projected to the kicker arm |
| pinmame.output.solenoid | 16 | `gameitems/Wall.RightSlingshot.json` | 645.8482725, 1597.544925 | 0.678412, 0.73892 | Sling event wall centroid, projected to the kicker arm |
| pinmame.output.solenoid | 17 | `gameitems/Bumper.Bumper1b.json` | 557.5748, 369.53076 | 0.585688, 0.170921 | Bumper center, the coil's ring |
| pinmame.output.solenoid | 19 | `gameitems/Bumper.Bumper2b.json` | 749.3906, 431.1013 | 0.787175, 0.199399 | Bumper center, the coil's ring |
| pinmame.output.solenoid | 21 | `gameitems/Bumper.Bumper3b.json` | 604.691, 568.92505 | 0.63518, 0.263148 | Bumper center, the coil's ring |
| pinmame.output.solenoid | 20 | `gameitems/Kicker.LaserKick.json` | 48.15025, 1794.1896 | 0.050578, 0.829875 | Left outlane kickback kicker enabled by SolAutoPlunge |
| pinmame.output.solenoid | 22 | `gameitems/Trigger.imanT.json` | 759.9098, 923.1072 | 0.798225, 0.426969 | cvpmMagnet field trigger (Iman.InitMagnet imanT; Iman.Solenoid = 22) |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi8.json` | 861.89014, 53.385254 | 0.905347, 0.024693 | Table G.I. bulb gi8 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi7.json` | 904.9665, 98.802734 | 0.950595, 0.0457 | Table G.I. bulb gi7 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi9.json` | 569.61786, 175.8435 | 0.598338, 0.081334 | Table G.I. bulb gi9 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi10.json` | 668.2719, 175.8435 | 0.701966, 0.081334 | Table G.I. bulb gi10 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi29.json` | 471.95038, 176.83005 | 0.495746, 0.08179 | Table G.I. bulb gi29 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi6.json` | 928.37756, 538.4626 | 0.975187, 0.249058 | Table G.I. bulb gi6 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi17.json` | 226.5766, 634.6477 | 0.238001, 0.293547 | Table G.I. bulb gi17 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi4.json` | 873.5957, 732.3064 | 0.917643, 0.338717 | Table G.I. bulb gi4 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi2.json` | 111.18518, 829.111 | 0.116791, 0.383493 | Table G.I. bulb gi2 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi5.json` | 122.444435, 938.4444 | 0.128618, 0.434063 | Table G.I. bulb gi5 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi18.json` | 123.26572, 1168.3771 | 0.129481, 0.540415 | Table G.I. bulb gi18 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi15.json` | 195.88959, 1672.8961 | 0.205766, 0.773772 | Table G.I. bulb gi15 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi16.json` | 658.73267, 1674.2819 | 0.691946, 0.774413 | Table G.I. bulb gi16 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi11.json` | 138.41177, 1747.7489 | 0.145391, 0.808394 | Table G.I. bulb gi11 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi14.json` | 721.23834, 1752.1368 | 0.757603, 0.810424 | Table G.I. bulb gi14 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi13.json` | 654.491, 1794.6334 | 0.687491, 0.83008 | Table G.I. bulb gi13 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |
| pinmame.output.solenoid | 11 | `gameitems/Light.gi12.json` | 201.46379, 1794.8646 | 0.211622, 0.830187 | Table G.I. bulb gi12 (show_bulb_mesh) in aGiLights, which SolGi switches from 11 |

## Insert overlays, not published as placements (57)

The script binds each matrix lamp to these overlays. They mark the insert, not the bulb under it, so no lamp placement is derived from them.

| Group | Address | VPX item | Raw x, y | Normalized x, y | Binding |
| --- | --- | --- | --- | --- | --- |
| pinmame.output.lamp | 9 | `gameitems/Light.Light9.json` | 332.7143, 1679.4362 | 0.34949, 0.776798 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 10 | `gameitems/Light.Light10.json` | 370.34515, 1614.679 | 0.389018, 0.746845 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 11 | `gameitems/Light.Light11.json` | 294.80176, 1372.4144 | 0.309666, 0.634789 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 12 | `gameitems/Light.Light12.json` | 370.56805, 1393.3104 | 0.389252, 0.644454 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 13 | `gameitems/Light.Light13.json` | 539.16284, 1447.5798 | 0.566348, 0.669556 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 14 | `gameitems/Light.Light14.json` | 426.74652, 1689.5807 | 0.448263, 0.78149 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 15 | `gameitems/Light.Light15.json` | 485.07654, 1393.6226 | 0.509534, 0.644599 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 16 | `gameitems/Light.Light16.json` | 483.80508, 1614.3514 | 0.508199, 0.746694 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 17 | `gameitems/Light.Light17.json` | 368.7204, 1503.5676 | 0.387311, 0.695452 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 18 | `gameitems/Light.Light18.json` | 427.43945, 1559.1216 | 0.448991, 0.721148 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 19 | `gameitems/Light.Light19.json` | 313.36035, 1447.6926 | 0.32916, 0.669608 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 20 | `gameitems/Light.Light20.json` | 483.32526, 1503.17 | 0.507695, 0.695268 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 21 | `gameitems/Light.Light21.json` | 428.97507, 1905.249 | 0.450604, 0.881244 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 22 | `gameitems/Light.Light22.json` | 190.84616, 808.0787 | 0.200469, 0.373764 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 23 | `gameitems/Light.Light23.json` | 304.68848, 997.80743 | 0.320051, 0.461521 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 24 | `gameitems/Light.Light24.json` | 776.73254, 755.5893 | 0.815896, 0.349486 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 25 | `gameitems/Light.Light25.json` | 229.40775, 1053.1969 | 0.240975, 0.48714 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 26 | `gameitems/Light.Light26.json` | 227.17671, 1113.4642 | 0.238631, 0.515016 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 27 | `gameitems/Light.Light27.json` | 223.8422, 1172.4586 | 0.235128, 0.542303 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 28 | `gameitems/Light.Light28.json` | 221.17671, 1230.6836 | 0.232328, 0.569234 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 29 | `gameitems/Light.Light29.json` | 218.1537, 1290.6589 | 0.229153, 0.596975 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 30 | `gameitems/Light.Light30.json` | 685.0447, 1291.2094 | 0.719585, 0.597229 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 31 | `gameitems/Light.Light31.json` | 695.8143, 1337.269 | 0.730897, 0.618533 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 32 | `gameitems/Light.Light32.json` | 707.0831, 1385.116 | 0.742734, 0.640664 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 33 | `gameitems/Light.Light33.json` | 346.66223, 1091.0349 | 0.364141, 0.504641 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 34 | `gameitems/Light.Light34.json` | 501.48706, 1091.2612 | 0.526772, 0.504746 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 35 | `gameitems/Light.Light35.json` | 655.36633, 1090.7228 | 0.68841, 0.504497 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 36 | `gameitems/Light.Light36.json` | 347.4368, 1203.8811 | 0.364955, 0.556837 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 37 | `gameitems/Light.Light37.json` | 501.68848, 1207.4644 | 0.526984, 0.558494 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 38 | `gameitems/Light.Light38.json` | 655.11066, 1203.7551 | 0.688141, 0.556778 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 39 | `gameitems/Light.Light39.json` | 366.54373, 985.78107 | 0.385025, 0.455958 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 40 | `gameitems/Light.Light40.json` | 739.43896, 1466.2379 | 0.776722, 0.678186 | Script-bound insert overlay (NFadeLm 40); right return lane |
| pinmame.output.lamp | 40 | `gameitems/Light.Light40a.json` | 114.34484, 1466.1559 | 0.12011, 0.678148 | Script-bound insert overlay (NFadeLm 40); left return lane |
| pinmame.output.lamp | 41 | `gameitems/Light.Light41.json` | 409.15356, 487.80627 | 0.429783, 0.225627 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 42 | `gameitems/Light.Light42.json` | 411.6009, 434.37943 | 0.432354, 0.200916 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 43 | `gameitems/Light.Light43.json` | 414.85358, 380.91632 | 0.435771, 0.176187 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 44 | `gameitems/Light.Light44.json` | 408.6585, 299.1314 | 0.429263, 0.138359 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 45 | `gameitems/Light.Light45.json` | 805.58997, 1538.9592 | 0.846208, 0.711822 | Script-bound insert overlay (nFadeL); right outlane, the left outlane insert has no bound light |
| pinmame.output.lamp | 46 | `gameitems/Light.Light46.json` | 518.5681, 85.78609 | 0.544714, 0.039679 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 47 | `gameitems/Light.Light47.json` | 623.03394, 83.79837 | 0.654447, 0.03876 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 48 | `gameitems/Light.Light48.json` | 719.47656, 85.81712 | 0.755753, 0.039693 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 49 | `gameitems/Light.Light49.json` | 502.62833, 695.762 | 0.527971, 0.321814 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 50 | `gameitems/Light.Light50.json` | 552.2139, 723.6614 | 0.580057, 0.334719 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 51 | `gameitems/Light.Light51.json` | 604.5854, 748.8948 | 0.635069, 0.34639 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 52 | `gameitems/Light.Light52.json` | 644.82, 922.27655 | 0.677332, 0.426585 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 53 | `gameitems/Light.Light53.json` | 538.05164, 825.3922 | 0.56518, 0.381773 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 54 | `gameitems/Light.Light54.json` | 420.79745, 724.7052 | 0.442014, 0.335201 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 55 | `gameitems/Light.Light55.json` | 309.71545, 870.419 | 0.325331, 0.402599 | Script-bound insert overlay (nFadeL); the ball popper insert, the magnet insert has no bound light |
| pinmame.output.lamp | 56 | `gameitems/Light.Light56.json` | 48.221096, 1648.8341 | 0.050652, 0.762643 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 57 | `gameitems/Light.Light57.json` | 348.87247, 1317.849 | 0.366463, 0.609551 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 58 | `gameitems/Light.Light58.json` | 425.38693, 1313.8864 | 0.446835, 0.607718 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 59 | `gameitems/Light.Light59.json` | 505.09982, 1317.1239 | 0.530567, 0.609215 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 60 | `gameitems/Light.Light60.json` | 559.18616, 1369.8993 | 0.58738, 0.633626 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 61 | `gameitems/Light.Light61.json` | 521.6075, 1678.1537 | 0.547907, 0.776204 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 62 | `gameitems/Light.Light62.json` | 358.2785, 1749.1292 | 0.376343, 0.809033 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 63 | `gameitems/Light.Light63.json` | 496.63623, 1751.5905 | 0.521677, 0.810171 | Script-bound insert overlay (nFadeL) |
| pinmame.output.lamp | 64 | `gameitems/Light.Light64.json` | 427.42816, 1779.8765 | 0.448979, 0.823255 | Script-bound insert overlay (nFadeL) |

## Used or unresolved addresses without a placement

- pinmame.input.switch 11 · Ball Trough 1 (Left)
- pinmame.input.switch 12 · Ball Trough 2 (Middle)
- pinmame.input.switch 13 · Ball Trough 3 (Right)
- pinmame.input.switch 53 · Ball Lock 1
- pinmame.input.switch 54 · Ball Lock 2
- pinmame.output.solenoid 9 · Flash 9
- pinmame.output.solenoid 18 · Ramp Diverter
- pinmame.output.solenoid 25 · Flash 1
- pinmame.output.solenoid 26 · Flash 2
- pinmame.output.solenoid 27 · Flash 3
- pinmame.output.solenoid 28 · Flash 4
- pinmame.output.solenoid 29 · Flash 5
- pinmame.output.solenoid 30 · Flash 6
- pinmame.output.solenoid 31 · Flash 7
- pinmame.output.solenoid 32 · Flash 8
- pinmame.output.lamp 9 · Track 13
- pinmame.output.lamp 10 · Track 11
- pinmame.output.lamp 11 · Track 4
- pinmame.output.lamp 12 · Bonus 2X
- pinmame.output.lamp 13 · Track 7
- pinmame.output.lamp 14 · Bonus 1X
- pinmame.output.lamp 15 · Bonus 4X
- pinmame.output.lamp 16 · Track 12
- pinmame.output.lamp 17 · Track 8
- pinmame.output.lamp 18 · Track 10
- pinmame.output.lamp 19 · Track 6
- pinmame.output.lamp 20 · Track 9
- pinmame.output.lamp 21 · Skate Again
- pinmame.output.lamp 22 · Left Jetway
- pinmame.output.lamp 23 · Roller Motion
- pinmame.output.lamp 24 · Right Jetway
- pinmame.output.lamp 25 · SKATE S
- pinmame.output.lamp 26 · SKATE K
- pinmame.output.lamp 27 · SKATE A
- pinmame.output.lamp 28 · SKATE T
- pinmame.output.lamp 29 · SKATE E
- pinmame.output.lamp 30 · Standup A
- pinmame.output.lamp 31 · Standup B
- pinmame.output.lamp 32 · Standup C
- pinmame.output.lamp 33 · Bad Attitude
- pinmame.output.lamp 34 · Maniacs
- pinmame.output.lamp 35 · Violators
- pinmame.output.lamp 36 · Rockers
- pinmame.output.lamp 37 · Hot Flash
- pinmame.output.lamp 38 · T-Birds
- pinmame.output.lamp 39 · Williams Bonus
- pinmame.output.lamp 40 · Lites Jetway
- pinmame.output.lamp 41 · Upper Standup 3
- pinmame.output.lamp 42 · Upper Standup 2
- pinmame.output.lamp 43 · Upper Standup 1
- pinmame.output.lamp 44 · Extra Ball
- pinmame.output.lamp 45 · Outlane Specials
- pinmame.output.lamp 46 · Jet Lane J
- pinmame.output.lamp 47 · Jet Lane E
- pinmame.output.lamp 48 · Jet Lane T
- pinmame.output.lamp 49 · Drop Target W
- pinmame.output.lamp 50 · Drop Target A
- pinmame.output.lamp 51 · Drop Target R
- pinmame.output.lamp 52 · Jackpot
- pinmame.output.lamp 53 · Lock
- pinmame.output.lamp 54 · Million
- pinmame.output.lamp 55 · Deep Freeze Magnet
- pinmame.output.lamp 56 · Atomic Whip
- pinmame.output.lamp 57 · Track 1
- pinmame.output.lamp 58 · Track 2
- pinmame.output.lamp 59 · Track 3
- pinmame.output.lamp 60 · Track 5
- pinmame.output.lamp 61 · Track 14
- pinmame.output.lamp 62 · Track 15
- pinmame.output.lamp 63 · Track 16
- pinmame.output.lamp 64 · Track 17
