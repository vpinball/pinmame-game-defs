# Seawitch playfield illumination from photographs

The playfield string runs from `A2J1-8 (W)` to `A2J1-1 (R)` ([general illumination](general-illumination.md)). No sheet prints a number of bulbs.

`3008124_e75c0e90e451` (seshpilot) shows the underside of an original playfield early in its reassembly: the flippers, slingshots and thumpers are on, and with them two runs of the general-illumination string along the edges, before any lamp harness. `3010288_4eb766a93e26` shows the same board with the harness and `3028947_994ff70ec0f1` with the target banks. IPDB image 52422 shows a second machine, complete.

| Place | Bulbs | Seen on |
| --- | ---: | --- |
| Drilled holes under the plastics and behind the drop-target banks | 27 | Every hole on the bare board. IPDB image 52422 shows the sockets that no mechanism covers. The rebuilt board shows a socket at the others before its banks went on, apart from the one behind the upper-right bank. That bulb is lit between the third target and the plastic in `pf_SeaW-Playfield-08`, a third machine |
| Runway star button | 1 | A socket on a bracket at the button's opening. Its return joins the bare red return of the neighbouring general-illumination sockets, and its lamp row exists in neither list |
| Caps of the three thumper bumpers | 3 | Lit together with the string in `3124439_027368279691` and `2842182_5d805358f9d5`; no lamp row names a bumper |

## Lamps identified in attract mode

`3124439_81054b98282d` is a view of the lit board while the game runs its attract mode. Of the four spinner value inserts only the front one is lit. The three INCREASE X inserts, extra ball 2, the right return lane, SHOOT AGAIN and the two loop triangles are lit; the bank score inserts, the other extra balls, the left return lane, the specials and the other bank lamps are dark. In the retained game (`gameplay/run.json`) the ROM reaches that state at 30.594 seconds: public 4, 10, 11, 12, 14, 25 and 43 are on with public 8.

The ROM lights 10, 12, 14, 25 and 43 with 8; 26, 28, 30, 59 and 9 with 24; 42, 44, 46, 43 and 25 with 40; and 58, 60, 62, 27 and 9 with 56. The front insert is therefore public 8, BOTTOM on the sheet. The retained table's script binds the four inserts the other way round.

The wires at the two front spinner sockets read dark and those at the two rear ones light, on two machines. The sheet gives BRN-R and B-W for the bottom two rows and W-BLU and YEL-G for the top two.
