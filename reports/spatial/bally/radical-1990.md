# bally.radical.1990 spatial evidence

Coverage: **partial**. 134 of 153 placements are validated; the other 19 stay observed.

x=0 left, x=1 right; y=0 rear/backglass, y=1 apron/player.

## Measured placements

The photo register (`tools/seeds/bally/radical-1990-photo-register.json`) measures 135 placements. The frame is the picture of the playfield that the table lies on. Drilled openings are measured on that picture; insert pockets, the trough, the lock pin and two targets, which it does not draw or draws only as art, are measured on photographs. Every place is compared with photographs of other boards, each fitted by a homography to the openings that the picture shows too. Controls within .02 of a measured part are left out of the fits that measure and check it. The limit is .02. An independent reader read the trough, the lane slot, the lock pin and the targets on enlargements without any coordinate; the retained folder `placement-reads` holds them.

| Photograph | What it shows | Board | Controls | Largest residual | Largest leave-one-out error |
| --- | --- | --- | ---: | ---: | ---: |
| machine eight | Pinside post 7645618: the whole underside of a machine with every mechanism in place | board eight | 49 | 0.0092 | 0.0105 |
| machine nine | Pinside post 2305376: front half of the underside of another machine with every mechanism in place | board nine | 32 | 0.0066 | 0.0084 |
| machine ten | Pinside post 7189737: rear half of the underside of a third machine | board ten | 47 | 0.0094 | 0.0098 |
| machine three | Pinside post 8522602: front left of the underside of the third machine, before it was stripped | board three | 30 | 0.0057 | 0.0064 |
| top five | Pinside post 3578542: a fifth, stripped board from above | board five | 51 | 0.0083 | 0.0089 |
| top four | Pinside post 3505830: a fourth, stripped board from above | board four | 53 | 0.0074 | 0.0083 |
| top one | Pinside post 8779072: the first bare board from above | board one | 53 | 0.0105 | 0.0117 |
| top seven | Pinside post 5907901: a seventh board from above | board seven | 53 | 0.0127 | 0.014 |
| top six | Pinside post 6419245: a sixth, stripped board from above | board six | 51 | 0.0088 | 0.0095 |
| top three | Pinside post 8522602: a third, stripped board from above | board three | 53 | 0.0102 | 0.011 |
| top two | Pinside post 7192773: the second bare board from above | board two | 49 | 0.0092 | 0.0099 |
| underside one | Pinside post 8779072: underside of a bare board | board one | 66 | 0.009 | 0.0115 |
| underside two | Pinside post 7192773: underside of a second bare board | board two | 54 | 0.0092 | 0.0095 |

The front end of the board lies beyond the openings that the picture draws. Seven landmarks there, the two steps of the outline, the four bolt holes of the hinge brackets and the cable hole, are measured on two bare undersides and one stripped board from above, each by the rule for placements outside the controls. As controls they enclose the trough on the photographs machine eight and machine nine. Four corners of the trough's mounting plate, measured on both, tie the factory drawing of the trough switches (PDF 71) to the board: the drawing is seen from below, so it is mirrored, and a similarity leaves at most 0.0012 (left out, 0.0046). It puts the end of the wire of switch 11 0.011 from the point where the photographs show that wire at the slot. The curator and a second reader, who knew neither those reads nor any coordinate, read these points separately; both sets give switches 10, 11 and 12 the same places within .002.

| Landmark | x | y |
| --- | ---: | ---: |
| cable hole | 0.82 | 0.965 |
| left bracket front bolt | 0.085 | 0.985 |
| left bracket rear bolt | 0.086 | 0.95 |
| left step | 0.045 | 0.931 |
| right bracket front bolt | 0.9 | 0.979 |
| right bracket rear bolt | 0.899 | 0.944 |
| right step | 0.931 | 0.913 |
| plate bend | 0.867 | 0.894 |
| plate front corner | 0.724 | 0.949 |
| plate side corner | 0.883 | 0.905 |
| plate slot mouth | 0.839 | 0.889 |

Boards five and eight have the large round hole of the prototype's ball popper at the rear left, as the handbook's drawings show it; the seven other boards whose rear is photographed are solid there. Machine eight has no popper in the hole, and its drop hole carries the production target. All openings that these two boards share with the others agree within the limit.

A table coordinate stays when it lies within .02 of the measurement; otherwise the measurement is recorded. For lamps the measured insert pocket is always recorded, and the last column gives its distance from the insert on the lamp drawing.

| Placement | x | y | Status | Measured on | Seen on | Largest offset | Distance from the table or drawing |
| --- | ---: | ---: | --- | --- | --- | ---: | ---: |
| `lamp.bonus-1-million-8.placement-1` | 0.6 | 0.721 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0056 | 0.0082 |
| `lamp.bonus-100k-53.placement-1` | 0.456 | 0.811 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0123 | 0.001 |
| `lamp.bonus-100k-6.placement-1` | 0.554 | 0.686 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0042 | 0.0092 |
| `lamp.bonus-200k-54.placement-1` | 0.477 | 0.832 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0107 | 0.0022 |
| `lamp.bonus-20k-2.placement-1` | 0.419 | 0.722 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0028 | 0.0061 |
| `lamp.bonus-300k-55.placement-1` | 0.541 | 0.832 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0097 | 0.002 |
| `lamp.bonus-400k-56.placement-1` | 0.562 | 0.811 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0085 | 0.0014 |
| `lamp.bonus-40k-3.placement-1` | 0.43 | 0.702 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0049 | 0.005 |
| `lamp.bonus-500k-7.placement-1` | 0.588 | 0.701 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0035 | 0.0085 |
| `lamp.bonus-60k-4.placement-1` | 0.463 | 0.687 | validated | underside one | underside two, top one, top three, top four, top seven | 0.006 | 0.0094 |
| `lamp.bonus-80k-5.placement-1` | 0.509 | 0.681 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0049 | 0.007 |
| `lamp.bonus-advance-44.placement-1` | 0.459 | 0.505 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0026 | 0.012 |
| `lamp.bonus-multiplier-2x-49.placement-1` | 0.412 | 0.781 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0091 | 0.0014 |
| `lamp.bonus-multiplier-3x-50.placement-1` | 0.477 | 0.78 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0039 | 0.002 |
| `lamp.bonus-multiplier-4x-51.placement-1` | 0.541 | 0.78 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0099 | 0.001 |
| `lamp.bonus-multiplier-5x-52.placement-1` | 0.605 | 0.78 | validated | underside one | underside two, top one, top three, top four, top seven | 0.002 | 0.0014 |
| `lamp.bonus-value-45.placement-1` | 0.443 | 0.53 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0081 | 0.004 |
| `lamp.jackpot-mega-million-46.placement-1` | 0.444 | 0.444 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0105 | 0.0032 |
| `lamp.left-kickback-41.placement-1` | 0.045 | 0.757 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0081 | 0.0041 |
| `lamp.left-return-38.placement-1` | 0.169 | 0.757 | validated | underside one | underside two, top one, top three, top four, top seven | 0.004 | 0.0045 |
| `lamp.left-special-37.placement-1` | 0.046 | 0.723 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0086 | 0.0061 |
| `lamp.letter-value-24.placement-1` | 0.509 | 0.721 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0018 | 0.001 |
| `lamp.lock-bottom-33.placement-1` | 0.281 | 0.647 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0089 | 0.0028 |
| `lamp.lock-lane-a-27.placement-1` | 0.145 | 0.517 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0098 | 0.001 |
| `lamp.lock-lane-e-29.placement-1` | 0.171 | 0.563 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0038 | 0.0014 |
| `lamp.lock-lane-k-28.placement-1` | 0.153 | 0.54 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0102 | 0.002 |
| `lamp.lock-lane-n-26.placement-1` | 0.149 | 0.493 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0088 | 0.001 |
| `lamp.lock-lane-s-25.placement-1` | 0.163 | 0.47 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0091 | 0.0022 |
| `lamp.lock-middle-34.placement-1` | 0.587 | 0.48 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0094 | 0.0124 |
| `lamp.lock-top-35.placement-1` | 0.625 | 0.286 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0032 | 0.0099 |
| `lamp.loop-ramp-25k-42.placement-1` | 0.283 | 0.598 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0089 | 0.0022 |
| `lamp.loop-ramp-extra-ball-43.placement-1` | 0.377 | 0.582 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0048 | 0.0122 |
| `lamp.right-extra-ball-40.placement-1` | 0.892 | 0.79 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0062 | 0.002 |
| `lamp.right-million-64.placement-1` | 0.724 | 0.455 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0096 | 0.0073 |
| `lamp.right-return-39.placement-1` | 0.855 | 0.697 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0103 | 0.0022 |
| `lamp.shoot-again-1.placement-1` | 0.51 | 0.861 | validated | underside one | underside two, top one, top three, top four, top seven, machine eight, machine nine | 0.0065 | 0.0022 |
| `lamp.snake-run-36.placement-1` | 0.634 | 0.133 | validated | underside one | top one, top three, top four, top seven | 0.0073 | 0.0134 |
| `lamp.spinner-3k-47.placement-1` | 0.353 | 0.133 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0093 | 0.0 |
| `lamp.spot-letter-63.placement-1` | 0.652 | 0.447 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0095 | 0.0086 |
| `lamp.spot-letter-a-10.placement-1` | 0.333 | 0.596 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0018 | 0.0022 |
| `lamp.spot-letter-a-14.placement-1` | 0.723 | 0.494 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0086 | 0.0032 |
| `lamp.spot-letter-c-13.placement-1` | 0.608 | 0.425 | validated | underside one | underside two, top one, top three, top four, top seven | 0.006 | 0.0153 |
| `lamp.spot-letter-d-11.placement-1` | 0.396 | 0.268 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0052 | 0.001 |
| `lamp.spot-letter-i-12.placement-1` | 0.491 | 0.3 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0079 | 0.0071 |
| `lamp.spot-letter-l-15.placement-1` | 0.826 | 0.43 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0062 | 0.0041 |
| `lamp.spot-letter-r-9.placement-1` | 0.22 | 0.601 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0097 | 0.0014 |
| `lamp.tail-slider-48.placement-1` | 0.685 | 0.523 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0115 | 0.0082 |
| `lamp.top-drop-tgt-left-32.placement-1` | 0.561 | 0.196 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0049 | 0.0078 |
| `lamp.top-drop-tgt-middle-31.placement-1` | 0.608 | 0.213 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0045 | 0.0072 |
| `lamp.top-drop-tgt-right-30.placement-1` | 0.654 | 0.232 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0043 | 0.0103 |
| `lamp.top-million-16.placement-1` | 0.491 | 0.333 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0031 | 0.0081 |
| `lamp.word-a-18.placement-1` | 0.406 | 0.75 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0048 | 0.001 |
| `lamp.word-a-22.placement-1` | 0.612 | 0.749 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0025 | 0.001 |
| `lamp.word-c-21.placement-1` | 0.56 | 0.749 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0041 | 0.0014 |
| `lamp.word-d-19.placement-1` | 0.458 | 0.749 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0036 | 0.0014 |
| `lamp.word-i-20.placement-1` | 0.509 | 0.749 | validated | underside one | underside two, top one, top three, top four, top seven | 0.006 | 0.0014 |
| `lamp.word-l-23.placement-1` | 0.662 | 0.749 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0087 | 0.0022 |
| `lamp.word-r-17.placement-1` | 0.355 | 0.75 | validated | underside one | underside two, top one, top three, top four, top seven | 0.0088 | 0.001 |
| `output.ball-diverter-7.placement-1` | 0.62 | 0.061 | validated | picture | underside one, top one, top two, top three, top four, top five, top six, top seven | 0.0101 | 0.0492 |
| `output.ball-locker-8.placement-1` | 0.063721 | 0.61392 | validated | machine eight | machine ten | 0.0087 | 0.0177 |
| `output.ball-shooter-lane-feeder-2.placement-1` | 0.89252 | 0.864287 | validated | underside one | underside two, top three, top four | 0.0109 | 0.0129 |
| `output.bottom-drop-target-bank-6.placement-1` | 0.703524 | 0.410741 | validated | picture | underside one | 0.0012 | 0.0037 |
| `output.bottom-jet-bumper-21.placement-1` | 0.270026 | 0.259989 | validated | picture | underside one, underside two | 0.0095 | 0.001 |
| `output.drop-hole-title-flasher-30.placement-1` | 0.516 | 0.089 | validated | picture | underside one, top one, top two, top three, top four, top five, top six, top seven | 0.0083 | 0.0671 |
| `output.left-curl-ramp-16.placement-1` | 0.27 | 0.48 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine nine, machine ten | 0.0086 | 0.001 |
| `output.left-jet-bumper-17.placement-1` | 0.244834 | 0.166166 | validated | picture | underside one, underside two | 0.0035 | 0.0012 |
| `output.left-kicker-sling-18.placement-1` | 0.270532 | 0.725298 | validated | picture | underside one, underside two, machine eight, machine nine, machine ten | 0.0069 | 0.0136 |
| `output.left-outlane-kicker-14.placement-1` | 0.055812 | 0.806505 | validated | machine eight | machine nine, picture | 0.0058 | 0.007 |
| `output.lwr-dr-bank-lt-face-flasher-9.placement-1` | 0.754562 | 0.354395 | validated | picture | underside one, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine ten | 0.007 | 0.003 |
| `output.outhole-1.placement-1` | 0.524 | 0.973 | validated | underside one | underside two, top three, top four | 0.0058 |  |
| `output.playfield-gnl-illum-relay-10.placement-1` | 0.051639 | 0.401235 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine ten | 0.0082 | 0.0007 |
| `output.playfield-gnl-illum-relay-10.placement-10` | 0.181113 | 0.402035 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine ten, machine three | 0.0098 | 0.001 |
| `output.playfield-gnl-illum-relay-10.placement-11` | 0.186195 | 0.237172 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven | 0.0094 | 0.0003 |
| `output.playfield-gnl-illum-relay-10.placement-12` | 0.199557 | 0.507705 | validated | picture | underside one, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine three | 0.0045 | 0.0017 |
| `output.playfield-gnl-illum-relay-10.placement-13` | 0.215971 | 0.12305 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven | 0.0057 | 0.0011 |
| `output.playfield-gnl-illum-relay-10.placement-14` | 0.220298 | 0.700047 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine nine, machine three | 0.0089 | 0.001 |
| `output.playfield-gnl-illum-relay-10.placement-15` | 0.24084 | 0.817575 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine nine | 0.008 | 0.001 |
| `output.playfield-gnl-illum-relay-10.placement-16` | 0.245243 | 0.163806 | validated | picture | underside one, underside two | 0.0035 | 0.0034 |
| `output.playfield-gnl-illum-relay-10.placement-18` | 0.269423 | 0.258429 | validated | picture | underside one, underside two | 0.0095 | 0.0016 |
| `output.playfield-gnl-illum-relay-10.placement-19` | 0.270718 | 0.761738 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine nine | 0.005 | 0.0008 |
| `output.playfield-gnl-illum-relay-10.placement-22` | 0.344892 | 0.489204 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine ten | 0.0058 | 0.0031 |
| `output.playfield-gnl-illum-relay-10.placement-23` | 0.352915 | 0.028988 | validated | underside one | underside two, top one, top three, top four, top five, top six, top seven, machine eight | 0.0079 | 0.0044 |
| `output.playfield-gnl-illum-relay-10.placement-24` | 0.449045 | 0.13482 | validated | picture | underside one, underside two | 0.0035 | 0.0016 |
| `output.playfield-gnl-illum-relay-10.placement-25` | 0.480824 | 0.227776 | validated | picture | underside one | 0.0034 | 0.0036 |
| `output.playfield-gnl-illum-relay-10.placement-26` | 0.705649 | 0.369414 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine ten, machine three | 0.0089 | 0.0014 |
| `output.playfield-gnl-illum-relay-10.placement-28` | 0.773987 | 0.761288 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine three | 0.0051 | 0.0003 |
| `output.playfield-gnl-illum-relay-10.placement-29` | 0.80013 | 0.697345 | validated | picture | top one, top two, top three, top four, top five, top six, top seven, machine ten, machine three | 0.011 | 0.0022 |
| `output.playfield-gnl-illum-relay-10.placement-3` | 0.055789 | 0.356005 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight | 0.01 | 0.0008 |
| `output.playfield-gnl-illum-relay-10.placement-30` | 0.800264 | 0.034992 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven | 0.0117 | 0.0012 |
| `output.playfield-gnl-illum-relay-10.placement-31` | 0.856287 | 0.091429 | validated | picture | underside one, top one, top two, top three, top four, top five, top six, top seven, machine ten | 0.0093 | 0.0008 |
| `output.playfield-gnl-illum-relay-10.placement-32` | 0.889589 | 0.444163 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven | 0.0046 | 0.0004 |
| `output.playfield-gnl-illum-relay-10.placement-33` | 0.903595 | 0.561691 | validated | picture | underside two, top one, top two, top three, top four, top five, top six, top seven, machine ten, machine three | 0.0068 | 0.0007 |
| `output.playfield-gnl-illum-relay-10.placement-34` | 0.908263 | 0.391028 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine three | 0.0049 | 0.0003 |
| `output.playfield-gnl-illum-relay-10.placement-35` | 0.923514 | 0.045799 | validated | underside one | underside two, top one, top two, top three, top four, top five, top six, top seven | 0.0126 | 0.0071 |
| `output.playfield-gnl-illum-relay-10.placement-36` | 0.923514 | 0.066213 | validated | picture | top one, top two, top three, top four, top five, top six, top seven | 0.0055 | 0.0009 |
| `output.playfield-gnl-illum-relay-10.placement-37` | 0.927249 | 0.120248 | validated | picture | underside one, top one, top two, top three, top four, top five, top six, top seven | 0.0082 | 0.0008 |
| `output.playfield-gnl-illum-relay-10.placement-40` | 0.108 | 0.265 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven | 0.0047 |  |
| `output.playfield-gnl-illum-relay-10.placement-41` | 0.111 | 0.585 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine three | 0.0073 |  |
| `output.playfield-gnl-illum-relay-10.placement-5` | 0.105587 | 0.175485 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine ten | 0.0107 | 0.0017 |
| `output.playfield-gnl-illum-relay-10.placement-7` | 0.136264 | 0.785604 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine nine | 0.0053 | 0.0005 |
| `output.playfield-gnl-illum-relay-10.placement-8` | 0.167834 | 0.097033 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine ten | 0.0107 | 0.0013 |
| `output.playfield-gnl-illum-relay-10.placement-9` | 0.178763 | 0.198799 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight | 0.004 | 0.0008 |
| `output.right-ball-gate-13.placement-1` | 0.954 | 0.329 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven | 0.0082 | 0.0589 |
| `output.right-jet-bumper-19.placement-1` | 0.480854 | 0.229214 | validated | picture | underside one | 0.0034 | 0.003 |
| `output.right-kicker-sling-20.placement-1` | 0.747329 | 0.722943 | validated | picture | underside one, underside two, machine nine, machine ten | 0.0055 | 0.0119 |
| `output.top-drop-target-bank-4.placement-1` | 0.616824 | 0.170857 | validated | picture | underside one | 0.0032 | 0.0062 |
| `output.top-jet-bumper-22.placement-1` | 0.447584 | 0.135781 | validated | picture | underside one, underside two | 0.0035 | 0.0005 |
| `switch.advance-bonus-43.placement-1` | 0.387807 | 0.49891 | validated | machine eight | machine three, machine ten | 0.0042 | 0.0137 |
| `switch.ball-diverter-20.placement-1` | 0.62 | 0.061 | validated | picture | underside one, top one, top two, top three, top four, top five, top six, top seven | 0.0101 | 0.0492 |
| `switch.bonus-increase-44.placement-1` | 0.370986 | 0.523871 | validated | machine eight | machine three, machine ten | 0.0037 | 0.0107 |
| `switch.bottom-drop-tgt-left-24.placement-1` | 0.649434 | 0.396082 | validated | picture | underside one | 0.0014 | 0.0033 |
| `switch.bottom-drop-tgt-middle-23.placement-1` | 0.703524 | 0.410741 | validated | picture | underside one | 0.0012 | 0.0037 |
| `switch.bottom-drop-tgt-right-22.placement-1` | 0.757136 | 0.424939 | validated | picture | underside one | 0.001 | 0.0041 |
| `switch.bottom-jet-54.placement-1` | 0.270026 | 0.259989 | validated | picture | underside one, underside two | 0.0095 | 0.001 |
| `switch.left-jet-52.placement-1` | 0.244834 | 0.166166 | validated | picture | underside one, underside two | 0.0035 | 0.0012 |
| `switch.left-outlane-51.placement-1` | 0.055812 | 0.806505 | validated | machine eight | machine nine, picture | 0.0058 | 0.007 |
| `switch.left-return-46.placement-1` | 0.164943 | 0.713828 | validated | picture | underside one, underside two | 0.0045 | 0.0024 |
| `switch.left-sling-55.placement-1` | 0.25 | 0.704 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine three | 0.0099 |  |
| `switch.left-sling-55.placement-2` | 0.284 | 0.746 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine eight, machine nine, machine ten | 0.0074 |  |
| `switch.lock-lane-38.placement-1` | 0.061094 | 0.461537 | validated | picture | underside one, underside two, machine eight, machine nine, machine ten, machine three | 0.0084 | 0.0027 |
| `switch.outhole-10.placement-1` | 0.55 | 0.963 | validated | machine eight | machine nine | 0.0113 |  |
| `switch.right-jet-53.placement-1` | 0.480854 | 0.229214 | validated | picture | underside one | 0.0034 | 0.003 |
| `switch.right-outlane-48.placement-1` | 0.893919 | 0.749729 | validated | picture | underside one, underside two, machine nine | 0.006 | 0.0023 |
| `switch.right-return-47.placement-1` | 0.824359 | 0.753112 | validated | picture | underside one, underside two, machine eight, machine nine, machine three | 0.0037 | 0.002 |
| `switch.right-sling-56.placement-1` | 0.769 | 0.703 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine ten | 0.0039 |  |
| `switch.right-sling-56.placement-2` | 0.733 | 0.745 | validated | picture | underside one, underside two, top one, top two, top three, top four, top five, top six, top seven, machine nine, machine ten | 0.0068 |  |
| `switch.shooter-lane-14.placement-1` | 0.960564 | 0.898383 | validated | underside one | underside two, top three, top four | 0.0071 | 0.0113 |
| `switch.snake-run-16.placement-1` | 0.527079 | 0.081462 | validated | picture | underside one, top one, top two, top three, top four, top five, top six, top seven | 0.0083 | 0.0134 |
| `switch.spot-letter-28.placement-1` | 0.72616 | 0.393766 | validated | picture | underside one, underside two | 0.0025 | 0.0033 |
| `switch.top-drop-tgt-left-32.placement-1` | 0.569753 | 0.152966 | validated | picture | underside one | 0.0035 | 0.0056 |
| `switch.top-drop-tgt-middle-31.placement-1` | 0.616824 | 0.170857 | validated | picture | underside one | 0.0032 | 0.0062 |
| `switch.top-drop-tgt-right-30.placement-1` | 0.666287 | 0.189364 | validated | picture | underside one | 0.004 | 0.0049 |
| `switch.top-jet-50.placement-1` | 0.447584 | 0.135781 | validated | picture | underside one, underside two | 0.0035 | 0.0005 |
| `switch.trough-1-right-11.placement-1` | 0.902 | 0.879 | validated | machine eight | machine nine | 0.0079 |  |
| `switch.trough-2-left-12.placement-1` | 0.847 | 0.885 | observed | trough drawing |  |  |  |

### Placements outside the controls

Each of these is accepted because photographs of two boards agree and because controls held out over at least twice the distance come out within the limit.

- `lamp.left-kickback-41.placement-1`: 0.0773 outside the controls on the photograph underside one (controls held out as far as 0.1716 from the rest come out within 0.0064) and 0.0773 outside the controls on the photograph underside two (controls held out as far as 0.1716 from the rest come out within 0.0083), where photographs of two boards differ by 0.0029.
- `lamp.left-special-37.placement-1`: 0.0662 outside the controls on the photograph underside one (controls held out as far as 0.1343 from the rest come out within 0.0055) and 0.0662 outside the controls on the photograph underside two (controls held out as far as 0.1343 from the rest come out within 0.0064), where photographs of two boards differ by 0.0022.
- `lamp.right-extra-ball-40.placement-1`: 0.0334 outside the controls on the photograph underside one (controls held out as far as 0.0771 from the rest come out within 0.0078) and 0.0334 outside the controls on the photograph underside two (controls held out as far as 0.0963 from the rest come out within 0.0071), where photographs of two boards differ by 0.0044.
- `lamp.shoot-again-1.placement-1`: 0.0187 outside the controls on the photograph underside one (controls held out as far as 0.0434 from the rest come out within 0.0054) and 0.0187 outside the controls on the photograph underside two (controls held out as far as 0.0434 from the rest come out within 0.0068), where photographs of two boards differ by 0.0017.
- `output.ball-shooter-lane-feeder-2.placement-1`: 0.0865 outside the controls on the photograph top four (controls held out as far as 0.1742 from the rest come out within 0.0083) and 0.0854 outside the controls on the photograph underside two (controls held out as far as 0.2072 from the rest come out within 0.0082), where photographs of two boards differ by 0.0052.
- `output.outhole-1.placement-1`: 0.1175 outside the controls on the photograph top four (controls held out as far as 0.2595 from the rest come out within 0.0107) and 0.1146 outside the controls on the photograph underside two (controls held out as far as 0.2295 from the rest come out within 0.0091), where photographs of two boards differ by 0.0063.
- `output.playfield-gnl-illum-relay-10.placement-23`: 0.0062 outside the controls on the photograph underside one (controls held out as far as 0.1212 from the rest come out within 0.0123) and 0.0539 outside the controls on the photograph underside two (controls held out as far as 0.1612 from the rest come out within 0.0096), where photographs of two boards differ by 0.0005.
- `output.playfield-gnl-illum-relay-10.placement-35`: 0.0647 outside the controls on the photograph underside one (controls held out as far as 0.143 from the rest come out within 0.0073) and 0.0875 outside the controls on the photograph underside two (controls held out as far as 0.1951 from the rest come out within 0.0063), where photographs of two boards differ by 0.0011.
- `switch.shooter-lane-14.placement-1`: 0.1328 outside the controls on the photograph top four (controls held out as far as 0.2799 from the rest come out within 0.0088) and 0.1328 outside the controls on the photograph underside two (controls held out as far as 0.2799 from the rest come out within 0.0098), where photographs of two boards differ by 0.0014.

## Decisions

- **Lamps 37, 39, 54, 55 and 56.** Earlier readings of the lamp drawing took a wrong mark: the number 37 instead of its circle, a hole without a number instead of the arrow of 39, and 54, 55 and 56 moved round by one. The drawing prints 54 at the front left circle, 55 at the front right one and 56 at the rear right one.
- **Switch 16.** The third B-11696-4 target of the parts list hangs in the drop hole.
- **Diverter 7 and 20, ball gate 13.** The drawings' leaders end at the shafts, which are measured; the table's walls stand for the parts that they move.
- **Flasher 30.** Its playfield bulb shines into the drop hole that names it; the table's dome is not used.
- **General illumination.** 32 sockets are counted. Eight table bulbs without a socket are gone, and two sockets that the table does not have are new (placements 40 and 41).
- **Slingshots.** The inventory lists two leaf switches under each number; both openings are recorded.
- **Trough switches 11 and 12.** Each microswitch works through a wire that reaches into the trough slot. The recorded place is the wire at the slot, where the ball presses it, and not the switch body or its lever.
- **Coil 1.** Its effect is recorded at the lower left end of the trough slot, where the drained ball lies.

## Observed placements

- Ramp switches 15, 18, 19 and 37, spinners 17 and 29 and the lock switches 39 and 40 keep their table objects; the lock objects are the ball kickers and not separate switch bodies.
- Middle Man 27 keeps the midpoint of its own horizontal blade on PDF 82, projected by that page's six-control fit and extrapolated.
- Flashers 25 to 29, 31 and 32 keep the callback-bound VPW dome bases, whose origins were checked against the exported world mesh.
- Exact objects, hashes, drawing pixels and transforms are retained in `tools/seeds/bally/radical-1990-spatial.json`.

## Remaining evidence

- Trough switch 12: the harness hides the end of its wire on both wired undersides, and on the factory drawing of the trough it lies .005 beyond the corners of the mounting plate that both photographs show. Resolution path: a straight photograph of the underside of a machine whose harness is pulled away from the trough's mounting plate.
- Switches 15, 18, 19 and 37 sit on the raised ramps, and no picture shows them or switch 27 from a measurable side. Resolution path: a straight photograph of each detached ramp with its switches and screw holes, and one of the side of the board where switch 27 sits.
- Spinners 17 and 29: the undersides show the lever of each spinner switch over an opening, but the coordinate stands for the spinner's axle above the board. Resolution path: a straight photograph from above of a complete machine that shows both spinner brackets.
- Lock switches 39 and 40 lie under the bracket of the ball locker coil on every wired underside. Resolution path: a photograph of the lock with that bracket removed, or one of its lane from above with the ramp off.
- Flashers 25, 26, 27, 28, 29, 31 and 32 stand under domes on ramps and posts and take their wires through openings of the board; the table's domes alone give their places. Resolution path: two photographs from above of a complete machine that show the domes from different sides.
- General illumination placement 27 and the lamp on the bracket at .676, .093: one machine has a socket at placement 27 and another has none, and the wires of the bracket lamp are half hidden. Resolution path: a photograph of the underside behind the lower drop targets and behind the upper right corner that shows both wires of each socket.

Remain partial: the places that the remaining evidence names are not measured.
