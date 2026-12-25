# Xenon spatial audit

Status: **partial**. 139 placements for 105 devices; 132 devices are elsewhere in the machine, internal or unused.

A table object's position is its raw x / 952 and raw y / 1974, rounded to six decimals: the centre of a trigger, kicker, bumper, light or wall. A tube bulb is the centre of the world-space bounds of its glass body. A measured opening is its pixel on the table's playfield picture divided by the picture's size, 1975 by 4096 pixels.

## Openings of the board

Every opening is read on the playfield picture of the table and again on photographs of bare or wired boards. A photograph is fitted to the picture over the holes and inserts seen on both. A position counts when each photograph and the table object, where there is one, agree within the limit, and when controls surround it on the picture and on at least one photograph.

| Page | Controls | Largest offset | Largest offset when left out |
| --- | ---: | ---: | ---: |
| a-top | 119 | 0.0132 | 0.0148 |
| b-underside | 38 | 0.0139 | 0.015 |
| b-underside-rear | 36 | 0.0117 | 0.0149 |
| a-underside-front | 29 | 0.0099 | 0.02 |
| a-underside | 44 | 0.0125 | 0.0164 |
| b-top-bare-front | 136 | 0.0149 | 0.0158 |
| b-front-end-open | 76 | 0.0099 | 0.0102 |

| Opening | x | y | Checks |
| --- | ---: | ---: | --- |
| insert-blue-x | 0.363 | 0.736 | a-top 0.0011, b-underside 0.0045, a-underside-front 0.0034, a-underside 0.0016, b-top-bare-front 0.0009, b-front-end-open 0.0014, l2 0.0024 |
| insert-blue-n-2 | 0.549 | 0.736 | a-top 0.0017, b-underside 0.0056, a-underside-front 0.0047, a-underside 0.0023, b-top-bare-front 0.0026, b-front-end-open 0.0045, l3 0.0028 |
| insert-red-o | 0.512 | 0.79 | a-top 0.0015, b-underside 0.0053, a-underside-front 0.003, a-underside 0.0016, b-top-bare-front 0.0013, b-front-end-open 0.0032, l4 0.0032 |
| insert-outlane-left | 0.088 | 0.622 | a-top 0.0025, b-underside 0.0133, b-underside-rear 0.0095, a-underside-front 0.0093, b-top-bare-front 0.0022, l6 0.0101 |
| insert-exit-5 | 0.245 | 0.584 | a-top 0.0003, b-underside 0.0005, b-underside-rear 0.0026, a-underside-front 0.0118, a-underside 0.0021, b-top-bare-front 0.0007, b-front-end-open 0.0, l7 0.0032 |
| insert-exit-25 | 0.317 | 0.52 | a-top 0.002, b-underside 0.0104, b-underside-rear 0.0015, a-underside 0.0016, b-top-bare-front 0.0024, b-front-end-open 0.0021, l8 0.0025 |
| insert-exit-50 | 0.294 | 0.593 | a-top 0.0023, b-underside 0.014, b-underside-rear 0.0012, a-underside 0.0062, b-top-bare-front 0.0043, b-front-end-open 0.0016, l9 0.0027 |
| insert-shoot-again | 0.456 | 0.751 | a-top 0.0018, b-underside 0.0118, a-underside-front 0.0017, a-underside 0.0055, b-top-bare-front 0.0015, b-front-end-open 0.0003, l11 0.0033 |
| insert-x-front | 0.455 | 0.538 | a-top 0.0009, b-underside 0.0053, b-underside-rear 0.0089, a-underside 0.0063, b-top-bare-front 0.001, b-front-end-open 0.0009, l12 0.0031 |
| insert-drop-2x | 0.597 | 0.56 | a-top 0.0014, b-underside 0.0095, b-underside-rear 0.0142, a-underside 0.0028, b-top-bare-front 0.0012, b-front-end-open 0.0035, l15 0.0035 |
| insert-drop-special | 0.581 | 0.456 | a-top 0.0023, b-underside-rear 0.0149, a-underside 0.0052, b-top-bare-front 0.0009, b-front-end-open 0.0011, l17 0.0031 |
| insert-blue-e | 0.398 | 0.713 | a-top 0.0014, b-underside 0.0081, a-underside-front 0.0066, a-underside 0.0086, b-top-bare-front 0.0008, b-front-end-open 0.0006, l18 0.0026 |
| insert-red-x | 0.364 | 0.766 | a-top 0.0027, b-underside 0.0069, a-underside-front 0.0034, a-underside 0.0039, b-top-bare-front 0.001, b-front-end-open 0.003, l19 0.0027 |
| insert-red-n-2 | 0.547 | 0.766 | a-top 0.0018, b-underside 0.0044, a-underside-front 0.0022, a-underside 0.0022, b-top-bare-front 0.0015, b-front-end-open 0.0025, l20 0.003 |
| insert-feed-left | 0.159 | 0.622 | a-top 0.0012, b-underside-rear 0.0123, a-underside-front 0.0086, a-underside 0.0143, b-top-bare-front 0.0008, l22 0.0093 |
| insert-exit-10 | 0.219 | 0.564 | a-top 0.0006, b-underside 0.0052, b-underside-rear 0.0022, a-underside 0.0025, b-top-bare-front 0.0017, b-front-end-open 0.0004, l23 0.003 |
| insert-exit-30 | 0.36 | 0.537 | a-top 0.0029, b-underside 0.0025, b-underside-rear 0.0021, a-underside 0.0018, b-top-bare-front 0.0032, b-front-end-open 0.0021, l24 0.0026 |
| insert-arrow-target-upper | 0.242 | 0.41 | a-top 0.0033, b-underside 0.015, b-underside-rear 0.0116, a-underside 0.0044, b-front-end-open 0.0013, l25 0.0086 |
| insert-tube-entrance | 0.713 | 0.367 | a-top 0.0007, a-underside 0.0077, l26 0.0028 |
| insert-x-middle | 0.455 | 0.512 | a-top 0.0012, b-underside 0.0075, b-underside-rear 0.0124, a-underside 0.0067, b-top-bare-front 0.0008, b-front-end-open 0.0008, l28 0.0031 |
| insert-drop-4x | 0.592 | 0.534 | a-top 0.0006, a-underside 0.004, b-top-bare-front 0.0012, b-front-end-open 0.0033, l31 0.0032 |
| insert-bonus-2x | 0.404 | 0.677 | a-top 0.001, b-underside 0.004, b-underside-rear 0.0091, a-underside-front 0.0017, a-underside 0.0014, b-top-bare-front 0.0001, b-front-end-open 0.0011, l33 0.0025 |
| insert-blue-n-1 | 0.456 | 0.705 | a-top 0.0011, b-underside 0.0005, a-underside-front 0.0021, a-underside 0.0029, b-top-bare-front 0.0013, b-front-end-open 0.0014, l34 0.0023 |
| insert-red-e | 0.398 | 0.788 | a-top 0.0012, b-underside 0.006, a-underside-front 0.005, a-underside 0.0069, b-top-bare-front 0.0007, b-front-end-open 0.0027, l35 0.0026 |
| insert-20000 | 0.379 | 0.641 | a-top 0.0004, b-underside 0.0054, b-underside-rear 0.0021, a-underside-front 0.0015, a-underside 0.0052, b-top-bare-front 0.0009, b-front-end-open 0.0024, l36 0.0028 |
| insert-feed-right | 0.751 | 0.62 | a-top 0.0008, a-underside-front 0.0066, b-top-bare-front 0.0026, l38 0.0097 |
| insert-exit-15 | 0.227 | 0.536 | a-top 0.0007, b-underside 0.0113, b-underside-rear 0.0025, a-underside 0.003, b-top-bare-front 0.0005, b-front-end-open 0.0009, l39 0.0035 |
| insert-exit-35 | 0.371 | 0.562 | a-top 0.0018, b-underside-rear 0.0005, a-underside 0.0029, b-top-bare-front 0.001, b-front-end-open 0.001, l40 0.0024 |
| insert-drop-arrow | 0.635 | 0.585 | a-top 0.0004, b-underside 0.0081, b-underside-rear 0.006, a-underside-front 0.0075, b-top-bare-front 0.0015, l41 0.0107 |
| insert-exit-special | 0.295 | 0.555 | a-top 0.0007, b-underside 0.0047, b-underside-rear 0.0015, a-underside 0.002, b-top-bare-front 0.0013, b-front-end-open 0.0023, l42 0.003 |
| insert-x-rear | 0.455 | 0.485 | a-top 0.0022, b-underside 0.007, b-underside-rear 0.0088, a-underside 0.0039, b-top-bare-front 0.0011, b-front-end-open 0.0017, l44 0.0029 |
| insert-bonus-4x | 0.507 | 0.677 | a-top 0.0014, a-underside-front 0.006, b-top-bare-front 0.0008, b-front-end-open 0.0002, l49 0.0029 |
| insert-blue-o | 0.513 | 0.713 | a-top 0.0025, a-underside-front 0.0064, b-top-bare-front 0.0023, b-front-end-open 0.0032, l50 0.0028 |
| insert-red-n-1 | 0.455 | 0.799 | a-top 0.0014, b-underside 0.0049, a-underside-front 0.0084, a-underside 0.0056, b-top-bare-front 0.0021, b-front-end-open 0.0033, l51 0.003 |
| insert-xenon | 0.456 | 0.635 | a-top 0.003, b-underside 0.0081, b-underside-rear 0.0077, a-underside-front 0.002, a-underside 0.0108, b-top-bare-front 0.0019, b-front-end-open 0.002, l52 0.0025 |
| insert-outlane-right | 0.821 | 0.62 | a-top 0.0022, a-underside-front 0.0123, b-top-bare-front 0.0024, l54 0.0099 |
| insert-exit-20 | 0.268 | 0.52 | a-top 0.0004, b-underside 0.0142, b-underside-rear 0.0024, a-underside 0.0043, b-top-bare-front 0.0008, b-front-end-open 0.0016, l55 0.0031 |
| insert-exit-40 | 0.345 | 0.584 | a-top 0.0013, b-underside 0.0032, b-underside-rear 0.006, a-underside-front 0.0021, a-underside 0.0039, b-top-bare-front 0.002, b-front-end-open 0.0023, l56 0.0032 |
| insert-arrow-target-lower | 0.241 | 0.469 | a-top 0.0021, b-underside 0.0106, b-underside-rear 0.0013, a-underside 0.0016, b-top-bare-front 0.001, b-front-end-open 0.002, l57 0.0126 |
| insert-spinner | 0.225 | 0.357 | a-top 0.0022, b-underside 0.0065, b-underside-rear 0.0042, a-underside 0.0134, l58 0.0027 |
| insert-captive-ball | 0.454 | 0.459 | a-top 0.001, b-underside 0.0047, b-underside-rear 0.0065, a-underside 0.005, b-top-bare-front 0.0009, b-front-end-open 0.0008, l60 0.0031 |
| insert-drop-extra-ball | 0.585 | 0.482 | a-top 0.0008, a-underside 0.0037, b-top-bare-front 0.0007, b-front-end-open 0.0011, l63 0.0028 |
| insert-drop-25 | 0.589 | 0.508 | a-top 0.0011, b-underside 0.0091, a-underside 0.0019, b-top-bare-front 0.001, b-front-end-open 0.0019, l47 0.0032 |
| insert-40000 | 0.532 | 0.641 | a-top 0.0007, b-underside 0.0086, b-underside-rear 0.0061, a-underside-front 0.0074, a-underside 0.0095, b-top-bare-front 0.0007, b-front-end-open 0.0102, l52b 0.0028 |
| hole-left-lane | 0.121 | 0.37 | a-top 0.0033, b-underside-rear 0.0054, l26a 0.0009 |
| insert-top-4 | 0.601 | 0.067 | a-top 0.0033, a-underside 0.0015, l5 0.0001 |
| hole-drop-4 | 0.839 | 0.526 | a-top 0.0016, b-top-bare-front 0.0015, l5b 0.0094 |
| insert-top-3 | 0.515 | 0.044 | a-top 0.0019, l21 0.0004 |
| hole-drop-3 | 0.836 | 0.501 | a-top 0.0015, l21b 0.0101 |
| insert-top-2 | 0.388 | 0.044 | a-top 0.002, a-underside 0.0051, l37 0.0002 |
| hole-drop-2 | 0.831 | 0.475 | a-top 0.0013, b-top-bare-front 0.0017, l37b 0.0087 |
| insert-top-1 | 0.301 | 0.068 | a-top 0.0023, a-underside 0.0017, l53 0.0005 |
| hole-drop-1 | 0.827 | 0.451 | a-top 0.001, b-top-bare-front 0.0023, l53b 0.009 |
| hole-saucer-rear | 0.106 | 0.41 | a-top 0.002, b-underside-rear 0.0043 |
| hole-saucer-front | 0.1 | 0.575 | a-top 0.0017, b-underside 0.0081, b-underside-rear 0.0074, b-top-bare-front 0.0015 |
| hole-tube-end-rear | 0.054 | 0.258 | a-top 0.0021, b-underside 0.0088, b-underside-rear 0.0123 |
| hole-tube-end-front | 0.084 | 0.303 | a-top 0.0011, b-underside 0.003, b-underside-rear 0.0042 |
| hole-credit | 0.17 | 0.885 | a-top 0.0025, b-top-bare-front 0.0006 |
| slot-tube-lane | 0.056 | 0.438 | a-top 0.0009, sw1 0.0016 |
| hole-rebound-left | 0.309 | 0.135 | a-top 0.0037, sw26 0.002 |
| hole-rebound-right | 0.627 | 0.126 | a-top 0.0021, sw26a 0.0036 |
| slot-release-leaf | 0.842 | 0.876 | b-front-end-open 0.0006 |
| hole-release-shaft | 0.826 | 0.856 | a-top 0.0034, b-top-bare-front 0.0016 |
| hole-sling-leaf-left | 0.256 | 0.731 | a-top 0.0017, a-underside-front 0.0018, b-top-bare-front 0.0019 |
| slot-gi-left-end-r | 0.213 | 0.681 | a-top 0.0006, b-top-bare-front 0.0035 |
| hole-sling-leaf-right | 0.658 | 0.73 | a-top 0.0019, a-underside-front 0.0061, b-top-bare-front 0.0006 |
| slot-gi-right-end-l | 0.698 | 0.679 | a-top 0.0017, b-top-bare-front 0.0028 |
| hole-rear-left-outer | 0.07 | 0.076 | a-top 0.0069, b-underside-rear 0.0039, gi10 0.0016 |
| hole-rear-left-inner | 0.179 | 0.04 | a-top 0.0041, b-underside-rear 0.0088, gi11 0.0018 |
| hole-rear-right | 0.817 | 0.036 | a-top 0.0019, gi7 0.0055 |
| hole-corner-right | 0.902 | 0.072 | a-top 0.0013 |
| hole-bumper-left-rear-left | 0.22 | 0.156 | a-top 0.0023, b-underside-rear 0.0034, gi15 0.0003 |
| hole-bumper-left-rear-right | 0.326 | 0.154 | a-top 0.0014, b-underside-rear 0.0055, gi16 0.0009 |
| hole-ramp-left | 0.649 | 0.305 | a-top 0.0011, gi5 0.0008 |
| hole-ramp-right | 0.847 | 0.356 | a-top 0.0029, a-underside 0.0139, gi14 0.0012 |
| hole-bank-rear | 0.858 | 0.416 | a-top 0.0027, a-underside 0.0164, gi13 0.0013 |
| hole-bank-front | 0.866 | 0.552 | a-top 0.0031, b-top-bare-front 0.0021, gi8 0.0012 |
| hole-sling-gi-left | 0.227 | 0.74 | a-top 0.0025, a-underside-front 0.0076, b-top-bare-front 0.0014, gi1 0.0008 |
| hole-sling-gi-right | 0.685 | 0.74 | a-top 0.0007, a-underside-front 0.0067, b-top-bare-front 0.0012, gi3 0.0064 |
| slot-gi-left-end-l | 0.186 | 0.681 | a-top 0.0022, a-underside-front 0.0043, b-top-bare-front 0.004, gi2 0.0021 |
| slot-gi-right-end-r | 0.728 | 0.679 | a-top 0.0034, a-underside-front 0.0086, b-top-bare-front 0.0036, gi4 0.0016 |
| bumper-left | 0.255 | 0.2 | a-top 0.0012, bumper1l1 0.0039, Bumper1 0.0024 |
| bumper-right | 0.658 | 0.242 | a-top 0.0012, bumper2l1 0.0037, Bumper2 0.0008 |
| bumper-middle | 0.451 | 0.283 | a-top 0.005, bumper3l1 0.0038, Bumper3 0.0005 |
| bumper-lower | 0.454 | 0.392 | a-top 0.0047, bumper4l1 0.004, Bumper4 0.0014 |
| hole-button-1 | 0.335 | 0.082 | a-top 0.002, sw20 0.0004 |
| hole-button-2 | 0.402 | 0.065 | a-top 0.0022, sw19 0.0003 |
| hole-button-3 | 0.501 | 0.065 | a-top 0.0019, sw18 0.0009 |
| hole-button-4 | 0.568 | 0.081 | a-top 0.0018, sw17 0.0007 |
| slot-shooter-lane | 0.946 | 0.678 | a-top 0.0065, b-front-end-open 0.0016, sw25 0.0014 |
| slot-feed-left | 0.129 | 0.68 | a-top 0.0023, b-top-bare-front 0.0005, sw30 0.0024 |
| slot-feed-right | 0.783 | 0.679 | a-top 0.0005, b-top-bare-front 0.0018, sw31 0.0015 |
| slot-outlane-right | 0.853 | 0.679 | a-top 0.0021, b-top-bare-front 0.0011, sw32 0.0015 |
| saucer-side | 0.084 | 0.515 | a-top 0.0048, b-top-bare-front 0.001, sw33 0.0004 |
| saucer-top | 0.452 | 0.112 | a-top 0.0031, sw34 0.001 |
| hole-flipper-left | 0.284 | 0.826 | a-top 0.001, b-top-bare-front 0.0007, LeftFlipper 0.0012 |
| hole-flipper-right | 0.63 | 0.825 | a-top 0.0015, b-top-bare-front 0.0033, RightFlipper 0.0024 |
| slot-target-upper | 0.137 | 0.409 | a-top 0.0025, sw3 0.0036 |
| slot-target-lower | 0.134 | 0.468 | a-top 0.0026, b-top-bare-front 0.0033, sw4 0.0037 |

## Raised and hanging parts

A part above or below the board is located from the sight lines of two or more photographs, each solved from twelve or more holes of the board. Where the part stands over holes or a table object of its own, the point must agree with them within the limit.

| Photograph | Controls | RMS (pixels) | Largest (pixels) |
| --- | ---: | ---: | ---: |
| b-front-end-open | 78 | 3.4 | 12.0 |
| b-front-end-open-2 | 57 | 2.7 | 7.7 |
| d-apron-right | 17 | 4.0 | 11.4 |
| h-light-strip | 18 | 2.0 | 6.4 |
| i-light-strip | 93 | 0.9 | 2.6 |
| b-rear-assembled | 25 | 2.5 | 5.7 |
| g-top-assembled | 56 | 1.5 | 4.4 |
| b-underside | 18 | 3.7 | 6.6 |
| a-underside-front | 28 | 5.1 | 10.1 |
| e-underside | 46 | 6.7 | 15.4 |

| Part | x | y | Height | Photographs | Largest miss (pixels) | Compared with | Offset |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| strip-1 | 0.496 | 0.168 | 82 | 2 | 6.8 | Primitive92 | 0.012 |
| strip-2 | 0.453 | 0.177 | 76 | 2 | 6.6 | Primitive91 | 0.012 |
| strip-3 | 0.41 | 0.195 | 83 | 2 | 6.2 | Primitive90 | 0.01 |
| strip-4 | 0.367 | 0.201 | 73 | 2 | 4.9 | Primitive89 | 0.003 |
| strip-5 | 0.321 | 0.211 | 69 | 2 | 3.2 | Primitive88 | 0.004 |
| strip-6 | 0.276 | 0.222 | 68 | 2 | 2.0 | Primitive87 | 0.003 |
| strip-8 | 0.187 | 0.243 | 59 | 2 | 0.2 | Primitive85 | 0.006 |
| strip-9 | 0.142 | 0.256 | 59 | 2 | 1.6 | Primitive84 | 0.007 |
| strip-10 | 0.092 | 0.261 | 48 | 2 | 5.0 | Primitive1 | 0.008 |
| shooter-1 | 0.93 | 0.925 | 58 | 3 | 8.2 |  |  |
| shooter-2 | 0.932 | 0.95 | 59 | 2 | 1.3 |  |  |
| release-shaft | 0.832 | 0.852 | 28 | 3 | 11.3 | picture:hole-release-shaft | 0.008 |
| trough-switch | 0.788 | 0.918 | 37 | 2 | 1.1 | middle:trough-switch | 0.001 |
| tube-switch-cover | 0.671 | 0.132 | 103 | 2 | 0.8 | middle:tube-switch-cover | 0.007 |
| panel-tilt | 0.767 | 0.736 | -66 | 3 | 4.1 |  |  |

### The lamps of the light strip

Two photographs show Bally's own strip on two machines: `h-light-strip` from outside the tube and `i-light-strip` through it. Each lamp's place is the table's; the figures say how far the photographs can put the lamp from it. The strict figure moves all reads the worst way at once by the largest difference between the two readers, or by at least one pixel. The realistic figure takes the readers' own points in every mixture. Both try every lens. The limit is 0.02, and a lamp counts here when its realistic figure stays within it.

The focal lengths tried, in lengths of each photograph's long side: `h-light-strip` 1.327 to 1.53; `i-light-strip` 1.134 to 1.238; `b-rear-assembled` 0.762 to 0.829. A range ends where the residual of the controls has grown by 10 %.

| Lamp of the strip | Strict | Realistic | Result |
| --- | ---: | ---: | --- |
| strip-1 | 0.023 | 0.016 | holds the realistic figure only |
| strip-2 | 0.015 | 0.014 | holds both |
| strip-3 | 0.015 | 0.013 | holds both |
| strip-4 | 0.006 | 0.005 | holds both |
| strip-5 | 0.007 | 0.006 | holds both |
| strip-6 | 0.007 | 0.006 | holds both |
| strip-8 | 0.01 | 0.009 | holds both |
| strip-9 | 0.01 | 0.01 | holds both |
| strip-10 | 0.015 | 0.012 | holds both |

Until now `b-rear-assembled` stood in place of `i-light-strip`. That machine carries an aftermarket strip of LEDs. Such a strip brings its own board and spacing, so it says nothing about where Bally's lamps stand, and it is left out for all ten lamps, whatever figure it gives. The choice was made after the figures of lamps 1 and 2 were known, so all four combinations are printed:

| Lamp and photographs | Strict | Realistic | Result |
| --- | ---: | ---: | --- |
| strip-1: h-light-strip and b-rear-assembled | 0.024 | 0.021 | fails both |
| strip-1: h-light-strip and i-light-strip | 0.023 | 0.016 | holds the realistic figure only |
| strip-1: h-light-strip and i-light-strip and b-rear-assembled | 0.024 | 0.021 | fails both |
| strip-1: i-light-strip and b-rear-assembled | 0.031 | 0.028 | fails both |
| strip-2: h-light-strip and b-rear-assembled | 0.021 | 0.02 | holds the realistic figure only |
| strip-2: h-light-strip and i-light-strip | 0.015 | 0.014 | holds both |
| strip-2: h-light-strip and i-light-strip and b-rear-assembled | 0.021 | 0.02 | holds the realistic figure only |
| strip-2: i-light-strip and b-rear-assembled | 0.029 | 0.028 | fails both |

The clear tube could shift what `i-light-strip` shows. Each photograph alone was projected onto one common height, and the places of `i-light-strip` were compared with those of `h-light-strip`, in table units along and across the strip:

| Height | Mean shift, normalized | Along, lamps 1 to 10 | Across, lamps 1 to 10 |
| ---: | ---: | --- | --- |
| 68 | 0.0051 | -14.0, -14.2, -11.6, -9.5, -5.9, -3.7, -1.2, 0.8, 3.3 | -0.2, 2.4, -6.0, 0.3, 1.8, 1.5, 7.6, 7.6, 18.2 |
| 95 | 0.0142 | -12.7, -13.5, -11.7, -10.2, -7.4, -6.0, -4.8, -3.5, -1.7 | 21.9, 24.4, 16.4, 22.4, 23.9, 23.7, 29.6, 29.7, 39.9 |

Lamp 7, which `i-light-strip` does not show, is missing from both lists. The first height is the mean of what the two photographs give together; at 95, near what the earlier pair gave, more of the difference shows. The mean stays within the limit at both. The shift is not constant, so refraction, camera error and a different mounting cannot be told apart, and part of a shift can hide in the height.

- `lamp-4-tube-lites-tube-4-2`: The seventh lamp of the strip from the right stands where the table models it. Of the two photographs of Bally's own strip, h-light-strip shows it and i-light-strip does not, because a white ring round the tube hides it, so no second sight line gives its place. Resolution path: a photograph of a machine with Bally's own strip in which no ring covers the seventh lamp, solved from the playfield's artwork like the other two.

## Factory drawing

The numbered playfield drawing of the manual agrees with 38 of the 39 placements it numbers, within 0.07.

## Projections

- Coil placements stand at the part the coil moves: the target, saucer, bumper, slingshot or flipper shaft. The reset coil of the drop targets is placed at target 22 of its bank. The release coil 8 is placed at the hole of its arm's shaft.
- The bulb of a thumper bumper is placed at the bumper's centre, where its cap stands.
- The outhole switch 8 and its kicker 7 are placed at the table's drain object, which the factory drawing confirms; the switch sits below the apron.
- Tube bulbs, shooter lane bulbs, the switch at the tube entrance and the panel tilt are above or below the board; their positions are vertical projections onto it.

## Table objects that are not used

- sw27: the table's trigger for the tube entrance stands in the ball's path; the switch itself is on top of the ramp.
- BallRelease: the table serves both release switches and the coil from one object.
- LeftSlingshot and RightSlingshot: walls, used for the coils and not for the leaf contacts.
- l69 and l69a: the table drives a bulb at the tube's exit and one at the saucer from address 69. The first stands at a socket of lamp 85.
- gi6: a general illumination light at the rear side saucer socket, which belongs to lamp 69.
- gi9: 0.029 from the corner hole at the rear right; the measured hole is used.
- Diode1 to Diode10: the glow in front of the tube's bulbs. Light4 to Light10, Light18 and bumper1l2 to bumper4l2: overlays and halos.

## Reads left out

- insert-tube-entrance on b-underside-rear: 0.0246 from the playfield picture, beyond the limit of 0.02, so it is neither a check nor a control there.
- insert-drop-4x on b-underside-rear: 0.0243 from the playfield picture, beyond the limit of 0.02, so it is neither a check nor a control there.
- insert-drop-25 on b-underside-rear: 0.0203 from the playfield picture, beyond the limit of 0.02, so it is neither a check nor a control there.
- hole-ramp-left on b-underside-rear: 0.0203 from the playfield picture, beyond the limit of 0.02, so it is neither a check nor a control there.
- insert-drop-extra-ball on b-underside-rear: 0.0203 from the playfield picture, beyond the limit of 0.02, so it is neither a check nor a control there.
- insert-feed-left on b-underside: 0.0221 from the playfield picture, beyond the limit of 0.02, so it is neither a check nor a control there.
- On b-rear-assembled the nine outer inserts of the Exit Value dial were numbered one place on: each read lies within 0.004 of the next insert. They were not renumbered but left out, with a screw at the rear that matches no hole.
- On e-underside the shoot again insert (0.044), a print (0.024) and the shooter lane slot (18 pixels) were read off their places and are not controls.
- The left outlane slot is read on several pages but the controls do not surround it; switch 29 rests on the factory drawing.
- gallery-12747, an assembled machine from above, puts the ten tube bulbs within 0.017 of the table, but its sight lines pass up to 35 pixels from those of h-light-strip and b-rear-assembled, so it is not a check.
- The body of the switch at the tube entrance was read on two gallery photographs. It comes out 0.011 from the screws of its cover, but the sight lines miss each other by 34 pixels, so the cover screws give the position.
- b-rear-assembled shows an aftermarket strip of LEDs in the tube. Its reads of the ten lamps are kept for the comparison, but they place none of Bally's lamps.

## What the evidence cannot show

- Lamp 1 of the strip holds only on the realistic of the two figures; on the strict one the photographs could put it beyond the limit.
- A white ring on the tube hides lamp 7 on i-light-strip, so its place is observed.
- The photographs do not show the slingshot blades entering the wood; which of the two openings belongs to which contact stack follows from their order along the rubber.
- No sheet prints the number of back box lamps for the general illumination.

## Decision

Partial. One lamp is open: the seventh of the tube's light strip stands where the table has it, but only one photograph of Bally's own strip shows it. Every other lamp, switch, coil and general illumination socket on the playfield has a position that photographs, the factory drawing or both could have refuted. The three crossed pairs of lamp addresses were corrected from the lamp driver sheet; the program confirms them. The four addresses of the unfitted decoder output are explained by the program's own scan loop.
