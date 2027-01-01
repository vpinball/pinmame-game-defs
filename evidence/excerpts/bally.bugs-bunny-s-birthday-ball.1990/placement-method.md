# Bugs Bunny's Birthday Ball: how the placements were measured

`reviewed: true`; written by the curator on 2027-01-01
`source: tools/seeds/bally/bugs-bunny-s-birthday-ball-1990-spatial.json`, the spatial seed, which holds every reading

The frame is the flat picture of the whole playfield in the retained table (image BBBBPlayfield), which shows every hole, slot and insert. x runs over the width
of the table, y over its height.

1. **A stripped board.** One photograph shows a playfield of another machine, stripped and sanded (Pinside post 5909916). An independent reader was given 78 numbered
   features of the picture and found them on the photograph without coordinates. One plane fit brings them onto the picture with a median error of 0.003 and a largest one of 0.012.
2. **Undersides.** The whole undersides of two machines (ads 167432 and 108836) are fitted with 23 and 24 inserts and slots each. They give the sockets, coils and the switches of the trough.
3. **The mini playfield.** Its inserts and slots come from photographs of two machines from above (posts 5832734 and 5701369).
4. **Location drawings.** The drawings on PDF pages 95, 97 and 99 were read without knowledge of the table. A callout confirms a part when it ends within 0.07 of it. The
   excluded ones settle nothing and are listed in the report.
5. **The back panel.** Four photographs of three machines show the windows of the skill shot and the Shopping Spree. Each camera is solved from printed features that were matched
   automatically, and two readers read the windows independently.

Where a table object lies within 0.02 of the measurement, its exact coordinate is recorded, otherwise the measurement.

## What the pictures show

- **Mini playfield lamps.** The lamp drawing prints 17 and 19 the wrong way round. In the bank run of the ROM a hit on 62 counts only while 17 is lit, on 61 with 18 and on 60 with 19. The switch drawing has 62 at
  the front left and 60 at the rear right; the wires of the three targets on an underside agree, one clearly (green at the middle one, 61) and two less clearly.
- **Candles 10 and 11.** The table has their lights 50 and 51 the wrong way round; the recorded ones follow the lamp drawing.
- **Outhole.** Both undersides have the lever of switch 10 at (.542, .954), within 0.003 of each other and 0.056 away from the table's object.
- **General illumination.** 26 bulbs: 18 #44 sockets under the main playfield, two #555 wedge sockets behind the rabbit's face and six A-14282 holders around the mini playfield. A third wedge socket there is the Bugs Face Flasher (30).
- **Relays.** The LOONEY relay board lies at (.47, .63), the TUNES one at (.90, .57) and the G.I. one at (.88, .31), under the board.

## What stays open

21 placements are recorded as observed, because no check that could fail has confirmed them:

- the two lower slingshots (coils 18 and 20, switches 55 and 56): the names and the drawings of the manual contradict each other, and the ring colours of the wires cannot be read clearly on the photographs;
- the trough switches 11 and 12, the feeder (2) and the shooter lane switch (14): both undersides put them within 0.015 of the table's objects, but the controls do not reach the front right corner;
- the window of the 500K skill shot (lamp 8): the panel offers two places for it;
- the flasher bulbs behind the back panel (31 and 32) and the second bulb of the Left Ramp Flashers (25) at the rear of the mini playfield;
- the sockets 6, 7 and 15 of the general illumination, which lie outside the controls, and the six holders around the mini playfield, which stand between its plane and the main playfield.
