# Mata Hari spatial audit

**Author ready.** Every playfield device has a validated placement: 106
placements for 72 devices, 30 of them the bulbs of the general
illumination. Each comes from an opening of the bare board, from a part
located on several photographs, or from a table object that the factory
drawing or an opening confirms.
[Spatial report data](mata-hari-1977.json)

## Frame

The frame is the retained `Mata Hari (Bally 1978).vpx` under
`vpx-sources/bally/mata-hari-1977`. Its bounds are `(0, 0, 952, 1927)`.
A table object's position is x/952, y/1927 with six decimal places. The
1977 build has the same lineage and bounds and gives the lower bumper
light meshes at the same centres. UnclePaulie's 2.0.0 table was placed
independently on a scan of a whole bare board. That scan is the main
measuring page. The JSON report gives the digests, counts and manifests
of all three tables. [VPX binding evidence](../../../evidence/excerpts/bally.mata-hari.1977/vpx-bindings.md) ·
[Independent table](../../../evidence/excerpts/bally.mata-hari.1977/vpx-fixtures.md)

## How the places were measured

- **Openings.** Every hole, slot and insert was read on the scan of the
  bare board and again on up to ten other views: the playfield picture of
  the 1978 table, three bare boards from above and three machines from
  below. Readers who had not seen the table data took the pixels. Each
  photograph is fitted to the scan over the openings and screws seen on
  both. A position counts when each photograph and the table object, where
  there is one, agree within 0.02 normalized, and when controls surround
  it on the scan and on at least one photograph. All 89 openings pass.
- **Parts below the board.** The tilt weight and the two reset coils hang
  below the wood, where a flat fit shifts them. Each was read on three
  undersides of two machines and located from the crossing sight lines.
  The largest miss is 6.8 pixels. The coils can move by more than 0.02
  when the lenses and the reads are varied, so no position rests on them.
- **Factory drawing.** The numbered drawing on printed page 18 of FO 579
  confirms the sixteen lane and drop target switches within 0.07
  normalized. Seven controls fit it: the four bumper rims, the saucer and
  the two flipper pivots. Both older scripts number the right bank the
  other way round, so 17/18/19/20 are placed at Target9/8/7/6 as the
  drawing shows. [Factory drawing](../../../evidence/excerpts/bally.mata-hari.1977/factory-locations.md)

## What stands where

- **Switches.** The eight lane switches are at the slots, the saucer at
  its cup and the bumper contacts at their bumper. The outhole switch and
  the outhole kicker share the middle of the outhole cut-out: the switch
  reaches it from below, the arm of the kicker from above. The kicker's
  coil itself lies on the wood at the player's left.
- **Slingshots.** Four round holes stand behind each rubber. The outer two
  hold illumination bulbs and the inner two a leaf switch each, so each
  slingshot switch has two placements. The coils are placed at the opening
  of the kicker arm.
- **Rebound contacts.** Address 27 has one contact behind each bank, in
  the stem of the T-shaped opening. A photograph of the right bank from
  above shows the contact standing there. The left opening mirrors it.
- **Tilt.** The placement is the weight of the panel contact. The other two
  contacts of address 7 are in the cabinet.
- **Reset coils.** Each is placed at the middle of the bank it lifts. That
  is a projection: the coil itself hangs elsewhere below the board, near
  the front end of the bank. The middle of each bank's opening was read on
  the scan and on six other views of bare boards. The last section gives
  what the photographs and the factory drawing say of the coils.
- **Lamps.** Each controlled lamp is placed at its insert, and the lamps of
  the A and B lanes at two inserts each. The caps of the two lower bumpers
  belong to 41 and 57. The credit lamp is placed at its hole under the
  apron, which three bare boards and an underside show.
- **General illumination.** 27 bulbs stand in plain holes. The other three
  light the 3000 arrow and the caps of the two upper bumpers. A reader
  listed every open hole of the bare board, and every hole that holds no
  bulb has another known use.
  [Photographs](../../../evidence/excerpts/bally.mata-hari.1977/fixture-photo-register.md)

## Limits

- The left rebound contact was not photographed in place. Its opening was
  measured, and the wiring sheet draws the two contacts in parallel.
- The two table lights of an arrow insert shade one insert. The lamp is
  placed at the light over the arrow's head, where the socket sits.
- One read on the front underside of the second board belonged to another
  opening than the side A arrow and was left out. The arrow is confirmed on
  the other views.
- The scan is a second table's picture. It agrees with the picture of the
  1978 table within 0.016 normalized, and least well at the front edge,
  which the older picture smears.

## Fits of the photographs

| Photograph | Controls | Largest offset | Largest offset when left out |
| --- | ---: | ---: | ---: |
| a-top | 207 | 0.0094 | 0.0096 |
| d-top | 197 | 0.0074 | 0.0075 |
| f-top | 202 | 0.0065 | 0.0071 |
| a-underside | 75 | 0.0062 | 0.0066 |
| a-underside-sockets | 74 | 0.009 | 0.0094 |
| a-underside-wired | 36 | 0.0133 | 0.0138 |
| b-underside | 23 | 0.0099 | 0.018 |
| b-underside-front | 34 | 0.0081 | 0.0107 |
| e-underside | 22 | 0.009 | 0.0097 |

## Openings of the board

A reader listed the open holes and slots of the bare board that are not inserts, 58 in all. 29 of them are places of general illumination bulbs, two at the middle of a bumper. Those that are no position of the register:

- (0.134, 0.97): The large round hole at the front left: no part and no socket stands in it on any underside.
- (0.455, 0.131): The cut-out of the saucer cup, around the saucer itself.

| Opening | x | y | Offsets of the checks |
| --- | ---: | ---: | --- |
| insert-lane-a-rear | 0.295 | 0.093 | scan-1 0.0017, a-top 0.0022, d-top 0.0036, f-top 0.0024, a-underside 0.0003, a-underside-sockets 0.0009, a-underside-wired 0.002, b-underside 0.0069, Light.L52a 0.0013 |
| insert-lane-b-rear | 0.608 | 0.093 | scan-1 0.0028, a-top 0.0011, d-top 0.0003, f-top 0.0016, a-underside 0.0003, a-underside-sockets 0.0017, a-underside-wired 0.0021, b-underside 0.0096, Light.L36a 0.0017 |
| insert-saucer-5x | 0.452 | 0.229 | scan-1 0.0034, a-top 0.0017, d-top 0.0025, f-top 0.0021, a-underside 0.0005, a-underside-sockets 0.0018, b-underside 0.009, b-underside-front 0.0047, Light.L26a 0.0082 |
| insert-saucer-3x | 0.453 | 0.276 | scan-1 0.0037, a-top 0.0013, d-top 0.0034, f-top 0.0027, a-underside 0.0019, a-underside-sockets 0.0026, a-underside-wired 0.0047, b-underside 0.0169, b-underside-front 0.0048, Light.L42a 0.0099 |
| insert-saucer-2x | 0.453 | 0.323 | scan-1 0.0043, a-top 0.0017, d-top 0.0035, f-top 0.0018, a-underside 0.0018, a-underside-sockets 0.0021, b-underside 0.0055, b-underside-front 0.007, Light.L58a 0.0097 |
| insert-saucer-3000 | 0.453 | 0.371 | scan-1 0.0046, a-top 0.0013, d-top 0.0035, f-top 0.002, a-underside 0.0016, a-underside-sockets 0.0009, a-underside-wired 0.0138, b-underside 0.0024, b-underside-front 0.0068 |
| insert-target-special | 0.452 | 0.455 | scan-1 0.0066, a-top 0.0019, d-top 0.001, f-top 0.0005, a-underside 0.0028, a-underside-sockets 0.0005, a-underside-wired 0.0064, b-underside 0.0004, b-underside-front 0.0036, e-underside 0.0045, Light.L51 0.0062 |
| insert-lane-a-side | 0.094 | 0.488 | scan-1 0.0035, a-top 0.0029, d-top 0.0067, f-top 0.0027, a-underside 0.0016, a-underside-sockets 0.0008, a-underside-wired 0.006, Light.I52b 0.0118 |
| insert-lane-b-side | 0.815 | 0.489 | scan-1 0.0042, a-top 0.0072, d-top 0.0075, f-top 0.0065, a-underside 0.0066, a-underside-sockets 0.0094, a-underside-wired 0.0097, b-underside 0.0148, b-underside-front 0.0167, Light.I36b 0.0101 |
| insert-ab-1000 | 0.265 | 0.53 | scan-1 0.0056, a-top 0.0027, d-top 0.0027, f-top 0.0011, a-underside 0.0041, a-underside-sockets 0.0004, a-underside-wired 0.0061, b-underside 0.0021, b-underside-front 0.004, e-underside 0.0017, Light.L6a 0.0054 |
| insert-ab-2000 | 0.329 | 0.53 | scan-1 0.006, a-top 0.0011, d-top 0.0015, f-top 0.0007, a-underside 0.0028, a-underside-sockets 0.0003, a-underside-wired 0.0035, b-underside 0.0017, b-underside-front 0.0028, e-underside 0.0018, Light.L22a 0.0061 |
| insert-ab-3000 | 0.39 | 0.53 | scan-1 0.0057, a-top 0.0017, d-top 0.0005, f-top 0.0011, a-underside 0.0023, a-underside-sockets 0.0011, a-underside-wired 0.0042, b-underside 0.001, b-underside-front 0.0029, e-underside 0.0018, Light.L38a 0.0054 |
| insert-ab-4000 | 0.452 | 0.53 | scan-1 0.0055, a-top 0.0005, d-top 0.0012, f-top 0.001, a-underside 0.0016, a-underside-sockets 0.0009, a-underside-wired 0.0048, b-underside 0.0019, b-underside-front 0.0031, e-underside 0.0014, Light.L54 0.0055 |
| insert-ab-5000 | 0.515 | 0.53 | scan-1 0.0057, a-top 0.0025, d-top 0.0015, f-top 0.0013, a-underside 0.0015, a-underside-sockets 0.005, a-underside-wired 0.0039, b-underside 0.0022, b-underside-front 0.0022, e-underside 0.0004, Light.L7a 0.0051 |
| insert-ab-extra-ball | 0.575 | 0.53 | scan-1 0.0053, a-top 0.0022, d-top 0.0015, f-top 0.001, a-underside 0.0012, a-underside-sockets 0.0049, a-underside-wired 0.0057, b-underside 0.0026, b-underside-front 0.0011, e-underside 0.0023, Light.L23a 0.0051 |
| insert-ab-special | 0.637 | 0.53 | scan-1 0.0053, a-top 0.0021, d-top 0.0015, f-top 0.0013, a-underside 0.0022, a-underside-sockets 0.005, a-underside-wired 0.0069, b-underside 0.0059, b-underside-front 0.0041, e-underside 0.0032, Light.L39a 0.0052 |
| insert-10000 | 0.402 | 0.588 | scan-1 0.0076, a-top 0.0025, d-top 0.0013, f-top 0.0011, a-underside 0.0032, a-underside-sockets 0.0015, b-underside 0.0039, b-underside-front 0.0049, e-underside 0.0006, Light.L19a 0.0073 |
| insert-20000 | 0.501 | 0.588 | scan-1 0.0074, a-top 0.0033, d-top 0.0021, f-top 0.0009, a-underside 0.0017, a-underside-sockets 0.0022, b-underside 0.0043, b-underside-front 0.0021, e-underside 0.0021, Light.L35a 0.0074 |
| insert-9000 | 0.453 | 0.619 | scan-1 0.0064, a-top 0.001, d-top 0.0008, f-top 0.0002, a-underside 0.002, a-underside-sockets 0.0007, b-underside 0.0039, b-underside-front 0.0022, e-underside 0.0061, Light.L3 0.0067 |
| insert-8000 | 0.453 | 0.646 | scan-1 0.0066, a-top 0.0018, d-top 0.0016, f-top 0.0008, a-underside 0.0014, a-underside-sockets 0.0007, b-underside 0.0046, b-underside-front 0.0016, e-underside 0.003, Light.L50a 0.0066 |
| insert-7000 | 0.453 | 0.673 | scan-1 0.0077, a-top 0.0018, d-top 0.0023, f-top 0.0015, a-underside 0.0013, a-underside-sockets 0.0013, b-underside 0.0138, b-underside-front 0.0008, e-underside 0.0034, Light.L34a 0.0074 |
| insert-6000 | 0.453 | 0.7 | scan-1 0.0074, a-top 0.0014, d-top 0.0024, f-top 0.0008, a-underside 0.002, a-underside-sockets 0.0016, b-underside-front 0.0022, e-underside 0.0025, Light.L18a 0.0073 |
| insert-5000 | 0.453 | 0.727 | scan-1 0.008, a-top 0.0011, d-top 0.0019, f-top 0.0018, a-underside 0.0016, a-underside-sockets 0.0009, b-underside-front 0.0013, e-underside 0.0029, Light.L22 0.008 |
| insert-4000 | 0.453 | 0.753 | scan-1 0.0078, a-top 0.0006, d-top 0.0016, f-top 0.0016, a-underside 0.0013, a-underside-sockets 0.0001, b-underside-front 0.0012, e-underside 0.002, Light.L49a 0.0076 |
| insert-3000 | 0.453 | 0.78 | scan-1 0.0078, a-top 0.0001, d-top 0.0019, f-top 0.0011, a-underside 0.0015, a-underside-sockets 0.0006, b-underside-front 0.0022, e-underside 0.0039, Light.L33a 0.0079 |
| insert-2000 | 0.453 | 0.807 | scan-1 0.008, a-top 0.0002, d-top 0.0012, f-top 0.0008, a-underside 0.0011, a-underside-sockets 0.002, b-underside-front 0.0029, e-underside 0.0039, Light.L17a 0.008 |
| insert-1000 | 0.453 | 0.833 | scan-1 0.0082, a-top 0.0005, d-top 0.0005, f-top 0.0002, a-underside 0.0006, a-underside-sockets 0.0013, b-underside-front 0.0075, e-underside 0.0029, Light.L1a 0.0084 |
| insert-outlane-left-50000 | 0.062 | 0.639 | scan-1 0.008, a-top 0.0004, d-top 0.0022, f-top 0.001, a-underside 0.0009, a-underside-sockets 0.0006, b-underside-front 0.0083, e-underside 0.0014, Light.L56 0.0086 |
| insert-outlane-right-50000 | 0.839 | 0.639 | scan-1 0.007, a-top 0.0014, d-top 0.0023, f-top 0.0026, a-underside 0.0016, a-underside-sockets 0.0023, b-underside 0.018, b-underside-front 0.0107, e-underside 0.0042, Light.L40a 0.0067 |
| insert-2x | 0.329 | 0.635 | scan-1 0.0078, a-top 0.0005, d-top 0.0031, f-top 0.0018, a-underside 0.0009, a-underside-sockets 0.0019, b-underside 0.0097, b-underside-front 0.0083, e-underside 0.012, Light.L60a 0.0065 |
| insert-3x | 0.329 | 0.67 | scan-1 0.0083, a-top 0.0022, d-top 0.0021, f-top 0.0023, a-underside 0.0006, a-underside-sockets 0.0019, b-underside 0.0125, b-underside-front 0.0075, Light.L44a 0.0087 |
| insert-5x | 0.577 | 0.636 | scan-1 0.0051, a-top 0.0016, d-top 0.0025, f-top 0.0009, a-underside 0.0015, a-underside-sockets 0.0008, a-underside-wired 0.0034, b-underside 0.0052, b-underside-front 0.0052, e-underside 0.0097, Light.L28a 0.0133 |
| insert-shoot-again | 0.576 | 0.67 | scan-1 0.0055, a-top 0.003, d-top 0.0035, f-top 0.0015, a-underside 0.0012, a-underside-sockets 0.0023, b-underside 0.0091, b-underside-front 0.0072, e-underside 0.0057, Light.L43a 0.012 |
| socket-rear-left-inner | 0.181 | 0.036 | scan-1 0.0063, a-top 0.0012, d-top 0.0031, f-top 0.002, a-underside 0.0005, a-underside-sockets 0.0051, a-underside-wired 0.0046, Light.GI_Bulb19 0.0028 |
| socket-rear-left-outer | 0.102 | 0.071 | scan-1 0.0063, a-top 0.0038, d-top 0.0055, f-top 0.0021, a-underside 0.0029, a-underside-sockets 0.0012, a-underside-wired 0.0051, Light.GI_Bulb9 0.0044 |
| socket-rear-right-inner | 0.816 | 0.035 | scan-1 0.0048, a-top 0.0005, d-top 0.0014, f-top 0.0017, a-underside-sockets 0.0037, a-underside-wired 0.006, b-underside 0.0042, Light.GI_Bulb5 0.0052 |
| socket-rear-right-outer | 0.897 | 0.07 | scan-1 0.0045, a-top 0.0024, d-top 0.0032, f-top 0.0025, a-underside 0.0027, a-underside-sockets 0.009, a-underside-wired 0.0112 |
| socket-arch-left-inner | 0.221 | 0.151 | scan-1 0.002, a-top 0.0021, d-top 0.0028, f-top 0.0021, a-underside 0.0017, a-underside-sockets 0.0023, a-underside-wired 0.0035, b-underside 0.0055, Light.GI_Bulb20 0.0045 |
| socket-arch-left-outer | 0.096 | 0.17 | scan-1 0.0022, a-top 0.0024, d-top 0.0022, f-top 0.0012, a-underside 0.0003, a-underside-sockets 0.0024, a-underside-wired 0.0044, Light.GI_Bulb16 0.0037 |
| socket-arch-right-rear | 0.771 | 0.125 | scan-1 0.0022, a-top 0.0012, d-top 0.0024, f-top 0.0011, a-underside 0.002, a-underside-sockets 0.0061, a-underside-wired 0.0059, b-underside 0.0099, Light.GI_Bulb10 0.0038 |
| socket-arch-right-inner | 0.67 | 0.152 | scan-1 0.0036, a-top 0.0018, d-top 0.0017, f-top 0.0009, a-underside 0.0017, a-underside-sockets 0.0063, a-underside-wired 0.0046, b-underside 0.0048, Light.GI_Bulb14 0.004 |
| socket-arch-right-outer | 0.845 | 0.186 | scan-1 0.0015, a-top 0.0014, d-top 0.0021, f-top 0.0032, a-underside 0.0021, a-underside-sockets 0.0043, a-underside-wired 0.004, Light.GI_Bulb22 0.0037 |
| socket-saucer-left | 0.347 | 0.15 | scan-1 0.0055, a-top 0.002, d-top 0.0014, f-top 0.0022, a-underside 0.0017, a-underside-sockets 0.0019, a-underside-wired 0.0045, Light.GI_Bulb27 0.0024 |
| socket-saucer-right | 0.559 | 0.15 | scan-1 0.0018, a-top 0.0028, d-top 0.0027, f-top 0.0035, a-underside 0.0027, a-underside-sockets 0.0008, a-underside-wired 0.0059, Light.GI_Bulb28 0.0038 |
| socket-left-plastic-1 | 0.157 | 0.249 | scan-1 0.0034, a-top 0.0011, d-top 0.0013, f-top 0.001, a-underside 0.0006, a-underside-sockets 0.0013, a-underside-wired 0.0089, Light.GI_Bulb11 0.0047 |
| socket-left-plastic-2 | 0.119 | 0.305 | scan-1 0.0046, a-top 0.001, d-top 0.0004, f-top 0.0009, a-underside 0.0024, a-underside-sockets 0.0025, a-underside-wired 0.0027, Light.GI_Bulb8 0.0044 |
| socket-left-plastic-3 | 0.18 | 0.365 | scan-1 0.0055, a-top 0.0009, d-top 0.0015, f-top 0.0011, a-underside 0.0004, a-underside-sockets 0.003, a-underside-wired 0.0037, Light.GI_Bulb17 0.0066 |
| socket-left-plastic-4 | 0.118 | 0.396 | scan-1 0.0058, a-top 0.0021, d-top 0.0011, f-top 0.0002, a-underside 0.001, a-underside-sockets 0.0017, a-underside-wired 0.0017, Light.GI_Bulb6 0.0068 |
| socket-right-plastic-1 | 0.742 | 0.249 | scan-1 0.0041, a-top 0.0009, d-top 0.0008, f-top 0.0011, a-underside 0.002, a-underside-sockets 0.004, Light.GI_Bulb21 0.0054 |
| socket-right-plastic-2 | 0.783 | 0.305 | scan-1 0.0048, a-top 0.0022, d-top 0.0018, f-top 0.0021, a-underside 0.0015, a-underside-sockets 0.0027, a-underside-wired 0.0018, Light.GI_Bulb12 0.0053 |
| socket-right-plastic-3 | 0.727 | 0.366 | scan-1 0.0056, a-top 0.0017, d-top 0.0014, f-top 0.001, a-underside 0.0002, a-underside-sockets 0.0036, a-underside-wired 0.0039, Light.GI_Bulb18 0.0058 |
| socket-right-plastic-4 | 0.783 | 0.397 | scan-1 0.0066, a-top 0.0047, d-top 0.0016, f-top 0.0016, a-underside 0.0004, a-underside-sockets 0.0013, a-underside-wired 0.0017, Light.GI_Bulb7 0.009 |
| socket-left-wall-rear | 0.04 | 0.522 | scan-1 0.0063, a-top 0.002, d-top 0.0027, f-top 0.0024, a-underside 0.0036, a-underside-sockets 0.0023, a-underside-wired 0.0088, b-underside-front 0.0046, Light.GI_Bulb15 0.0076 |
| socket-left-wall-front | 0.077 | 0.586 | scan-1 0.007, a-top 0.0008, d-top 0.0028, f-top 0.0015, a-underside 0.003, a-underside-sockets 0.005, b-underside-front 0.0034, Light.GI_Bulb26 0.008 |
| socket-right-wall-rear | 0.863 | 0.522 | scan-1 0.0049, a-top 0.0046, d-top 0.0035, f-top 0.0027, a-underside 0.0028, a-underside-sockets 0.0032, Light.GI_Bulb24 0.0047 |
| socket-right-wall-front | 0.825 | 0.586 | scan-1 0.0038, a-top 0.0021, d-top 0.0026, f-top 0.0015, a-underside 0.0018, a-underside-sockets 0.0024, a-underside-wired 0.0042, b-underside 0.0097, b-underside-front 0.0042, Light.GI_Bulb25 0.0048 |
| socket-left-slingshot-rear | 0.177 | 0.704 | scan-1 0.0083, a-top 0.0013, d-top 0.0018, f-top 0.0006, a-underside 0.0017, a-underside-sockets 0.0005, b-underside-front 0.0062, Light.GI_Bulb3 0.0082 |
| socket-left-slingshot-front | 0.22 | 0.748 | scan-1 0.0089, a-top 0.002, d-top 0.0009, f-top 0.0005, a-underside 0.0027, a-underside-sockets 0.0001, b-underside-front 0.0071, Light.GI_Bulb2 0.0085 |
| socket-right-slingshot-rear | 0.723 | 0.707 | scan-1 0.0063, a-top 0.002, d-top 0.0015, f-top 0.0023, a-underside 0.0007, a-underside-sockets 0.002, b-underside-front 0.0032, Light.GI_Bulb23 0.0098 |
| socket-right-slingshot-front | 0.68 | 0.751 | scan-1 0.007, a-top 0.0016, d-top 0.0014, f-top 0.0018, a-underside 0.001, a-underside-sockets 0.0021, Light.GI_Bulb13 0.0095 |
| contact-left-slingshot-rear | 0.208 | 0.696 | scan-1 0.0075, a-top 0.0004, d-top 0.0024, f-top 0.0019, a-underside 0.0016, a-underside-sockets 0.0027 |
| contact-left-slingshot-front | 0.251 | 0.742 | scan-1 0.0079, a-top 0.0017, d-top 0.0008, f-top 0.0012, a-underside 0.0012, a-underside-sockets 0.0017, b-underside-front 0.0033 |
| contact-right-slingshot-rear | 0.692 | 0.701 | scan-1 0.0068, a-top 0.0026, d-top 0.0016, f-top 0.0019, a-underside 0.0003, a-underside-sockets 0.0005, b-underside-front 0.0035 |
| contact-right-slingshot-front | 0.651 | 0.745 | scan-1 0.007, a-top 0.001, d-top 0.0016, f-top 0.0015, a-underside 0.0011, a-underside-sockets 0.0014, b-underside-front 0.0034 |
| socket-credit | 0.167 | 0.883 | scan-1 0.0103, a-top 0.0012, d-top 0.0036, f-top 0.0016, a-underside 0.0003, e-underside 0.0038 |
| bumper-bottom-left | 0.201 | 0.324 | scan-1 0.004, a-top 0.0028, d-top 0.003, f-top 0.0017, Bumper.Bumper1 0.0053 |
| bumper-bottom-right | 0.7 | 0.323 | scan-1 0.0036, a-top 0.0021, d-top 0.0036, f-top 0.0027, Bumper.Bumper4 0.0041 |
| bumper-top-left | 0.342 | 0.251 | scan-1 0.002, a-top 0.0022, d-top 0.0031, f-top 0.0021, Bumper.Bumper2 0.0022 |
| bumper-top-right | 0.557 | 0.251 | scan-1 0.0021, a-top 0.0034, d-top 0.003, f-top 0.0029, Bumper.Bumper3 0.0053 |
| saucer | 0.456 | 0.131 | scan-1 0.0048, a-top 0.002, d-top 0.0033, f-top 0.0046, Kicker.Kicker1 0.0053 |
| lane-a-rear | 0.294 | 0.15 | scan-1 0.0011, a-top 0.0013, d-top 0.0014, f-top 0.0014, a-underside 0.0004, a-underside-sockets 0.0009, a-underside-wired 0.0017, Trigger.sw31 0.0014 |
| lane-b-rear | 0.608 | 0.149 | scan-1 0.0022, a-top 0.0005, d-top 0.0023, f-top 0.0016, a-underside 0.0015, a-underside-sockets 0.0014, a-underside-wired 0.0046, Trigger.sw30 0.0022 |
| lane-a-side | 0.056 | 0.322 | scan-1 0.004, a-top 0.0023, d-top 0.0043, f-top 0.0017, a-underside 0.0015, a-underside-sockets 0.0014, a-underside-wired 0.003, Trigger.sw29 0.0048 |
| lane-b-side | 0.847 | 0.322 | scan-1 0.0044, a-top 0.0024, d-top 0.0032, f-top 0.0007, a-underside 0.0006, a-underside-sockets 0.0079, a-underside-wired 0.0064, Trigger.sw28 0.0054 |
| lane-outlane-left | 0.054 | 0.714 | scan-1 0.0077, a-top 0.0009, d-top 0.001, f-top 0.0016, a-underside 0.0006, a-underside-sockets 0.0005, Trigger.sw34 0.0105 |
| lane-feeder-left | 0.121 | 0.714 | scan-1 0.0078, a-top 0.0023, d-top 0.0027, f-top 0.0017, a-underside 0.0007, a-underside-sockets 0.0016, Trigger.sw26 0.0105 |
| lane-feeder-right | 0.779 | 0.714 | scan-1 0.0054, a-top 0.0013, d-top 0.001, f-top 0.0012, a-underside 0.002, a-underside-sockets 0.0025, b-underside-front 0.0014, Trigger.sw25 0.006 |
| lane-outlane-right | 0.847 | 0.714 | scan-1 0.0068, a-top 0.0016, d-top 0.0013, f-top 0.0031, a-underside 0.0043, a-underside-sockets 0.0048, b-underside-front 0.0016, Trigger.sw33 0.0087 |
| kicker-left-slingshot | 0.219 | 0.721 | scan-1 0.0084, a-top 0.0096, d-top 0.0043, f-top 0.0047, Wall.LeftSlingShot 0.0189 |
| kicker-right-slingshot | 0.681 | 0.723 | scan-1 0.0067, a-top 0.001, d-top 0.001, f-top 0.0025, Wall.RightSlingShot 0.0166 |
| shaft-left-flipper | 0.28 | 0.833 | a-top 0.0012, d-top 0.002, f-top 0.0011, a-underside 0.0019, a-underside-sockets 0.0013, Flipper.LeftFlipper 0.0113 |
| shaft-right-flipper | 0.625 | 0.833 | a-top 0.001, d-top 0.0012, f-top 0.0009, a-underside 0.0014, a-underside-sockets 0.0045, Flipper.RightFlipper 0.0121 |
| outhole | 0.463 | 0.961 | a-top 0.0025, f-top 0.003, a-underside 0.0074 |
| hole-outhole-switch | 0.323 | 0.959 | a-top 0.0019, f-top 0.003, a-underside 0.0011 |
| slot-front-left | 0.236 | 0.953 | a-top 0.0014, f-top 0.0039, a-underside 0.0013, e-underside 0.0029 |
| stem-left-targets | 0.191 | 0.388 | scan-1 0.0041, a-top 0.0032, d-top 0.0037, f-top 0.0022, a-underside 0.0018, a-underside-sockets 0.0046, a-underside-wired 0.0024 |
| stem-right-targets | 0.713 | 0.387 | scan-1 0.0037, a-top 0.0036, d-top 0.0047, f-top 0.0014, a-underside 0.0021, a-underside-sockets 0.0104, a-underside-wired 0.0091 |
| slot-left-targets | 0.22 | 0.401 | scan-1 0.0053, a-top 0.0054, d-top 0.0022, f-top 0.0017, a-underside 0.0051, a-underside-sockets 0.0023 |
| slot-right-targets | 0.684 | 0.4 | scan-1 0.0051, a-top 0.0054, d-top 0.0032, f-top 0.0028, a-underside 0.0032, a-underside-sockets 0.0095 |

## Parts below the board

| Photograph | Controls | RMS (pixels) | Largest (pixels) |
| --- | ---: | ---: | ---: |
| b-underside | 21 | 5.8 | 11.5 |
| b-underside-front | 29 | 6.3 | 11.6 |
| e-underside | 22 | 3.8 | 9.6 |

| Part | x | y | Height (table units) | Photographs | Largest miss (pixels) |
| --- | ---: | ---: | ---: | ---: | ---: |
| panel-tilt | 0.228 | 0.641 | -21 | 3 | 6.8 |
| reset-coil-left | 0.154 | 0.485 | -71 | 3 | 4.9 |
| reset-coil-right | 0.733 | 0.502 | -121 | 3 | 3.9 |

## Unconfirmed places of the reset coils

- reset-coil-left: Three photographs of two machines show it near (0.154, 0.485), 0.107 from the middle of the bank. That place is not confirmed: with focal lengths up to 5 percent shorter and longer it moves up to 0.01 over every mixture of two readers' reads, and up to 0.03 with all reads off by the readers' largest difference of 12.0 pixels, where the limit is 0.02. The coil's symbol on the factory drawing lies 0.045 from it.
- reset-coil-right: Three photographs of two machines show it near (0.733, 0.502), 0.113 from the middle of the bank. That place is not confirmed: with focal lengths up to 5 percent shorter and longer it moves up to 0.023 over every mixture of two readers' reads, and up to 0.036 with all reads off by the readers' largest difference of 9.6 pixels, where the limit is 0.02. The coil's symbol on the factory drawing lies 0.078 from it.
