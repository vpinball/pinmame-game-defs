# Bally The Shadow (1994) — lamp sockets in the factory parts list

Every bulb and lamp-board row of the playfield assembly in `Bally_1994_The_Shadow_Parts_List.txt`, the factory's indented
bill of materials on IPDB, with the assemblies each row belongs to. "Item" is the printed item number; the dots of the level
column show the depth. Parts and descriptions are quoted.

| Item | Level | Part number | Description | Used | Belongs to |
| ---: | --- | --- | --- | ---: | --- |
| 533 | 1 | 50032-PL | the shadow playfield assy | 1 | |
| 534 | .2 | A-11905 | socket & #44 bulb assy | 38 | 50032-PL |
| 769 | .2 | A-17624-1 | 3 lamp & spacer assy | 1 | 50032-PL |
| 848 | .2 | A-17807 | socket & #44 bulb assy w/dio | 5 | 50032-PL |
| 881 | .2 | A-17835 | socket & #44 bulb assy w/dio | 5 | 50032-PL |
| 905 | ...4 | A-19545-1 | bulb & socket-2 pin assy | 1 | A-19160-1 ring assy, in A-17854 |
| 911 | ..3 | B-12156 | singl flsh lmp assy | 1 | A-17854 |
| 963 | .2 | A-17983 | socket & #89 bulb assy | 4 | 50032-PL |
| 1171 | ...4 | A-17803 | socket & #89 bulb assy | 1 | A-19751, in A-18382 (mini playfield) |
| 1172 | ...4 | A-17807 | socket & #44 bulb assy w/dio | 2 | A-19751, in A-18382 (mini playfield) |
| 1182 | ..3 | A-19107-1 | 4 lamp pcb & spcr assy | 2 | A-18382 (mini playfield) |
| 1269 | ..3 | B-12156 | singl flsh lmp assy | 3 | A-18529 back panel assy-50032 |
| 1575 | .2 | A-19108-1 | 16 lamp pcb & spcr assy | 1 | 50032-PL |
| 1584 | .2 | A-19109-1 | 19 lamp pcb & spcr assy | 1 | 50032-PL |
| 1747 | ...4 | A-19545-2 | bulb & socket-3 pin assy | 1 | A-19160-2 ring assy, in A-19701 ramp assy-lft ramp-rt drain |
| 1768 | ...4 | A-19545-1 | bulb & socket-2 pin assy | 1 | A-19160-1 ring assy, in A-19702 ramp assy-rt ramp-lft drain |
| 1795 | ...4 | B-12156 | singl flsh lmp assy | 1 | A-19703 shooter ramp assy, in A-19730 |
| 1804 | ....5 | A-19545-2 | bulb & socket-3 pin assy | 1 | A-19160-2 ring assy, in A-19700 ramp assy-rt ramp-rt drain |
| 1814 | ...4 | B-12156 | singl flsh lmp assy | 1 | A-19700 ramp assy-rt ramp-rt drain, in A-19730 |

## What the rows add up to

- Six single flash-lamp boards: three on the back panel (circuits 26, 27 and 28) and three on the ramps (circuits 21, 22 and 23).
- Five #89 flash bulbs: four on the main playfield (circuits 18, 21, 22 and 23) and one on the mini playfield (circuit 17).
- The matrix lamps: 3 + 16 + 19 on lamp boards, 5 + 5 single sockets with a diode, 4 + 4 on the mini playfield's two boards,
  2 single sockets there and 4 in the ramp rings. That is 62; the Start and Buy-In button lamps make the matrix's 64.
- 38 plain #44 sockets, the playfield's general illumination. `gi-sockets-and-wires.md` compares them with the boards.
