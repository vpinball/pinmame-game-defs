# Jungle Lord (Williams 1981) spatial blockers

Coverage remains **partial**.

- Lamps 24, 32, 38, 47 and 48 light the six sockets of the mini-field row, 24 having two bulbs. The six sockets are measured, but no source shows which lamp number feeds which socket, so the five lamps' placements are `candidate`. The factory ROMs switch all five together, so the choice cannot be seen with them. The New Tricks ROM of 2013 lights 38, 47 and 48 on their own. The wire colours on each socket settle it: 24 YEL-ORN and RED-GRY, 32 YEL-BLK and RED-GRY, 38 YEL-GRN and RED-BLU, 47 YEL-BLU and RED-VIO, 48 YEL-BLU and RED-GRY.
- The other `observed` placements lie outside the controls of the pages that confirm them, although every reading agrees with them within the register's limit. A photograph with parts visible on all sides of them would settle them.
- Switches 9, 10, 41 and 42 with coils 1 and 2, and buzzer 6 are hidden below the board or the apron. They are estimates from the readings listed below, and `observed`.
- Switch 43 is placed on the table's own trigger. The callout of the booklet's Figure 3 ends .03 from it, outside that figure's controls.

38 switches, 57 lamps and 20 solenoids have 148 placements: 6 candidate, 59 observed, 83 validated.

## Method

The frame is the retained table's two playfield pictures, which it draws edge to edge. They are redrawn from the real boards and keep every drilled hole, slot and post. Each photograph or factory picture is fitted to them through parts visible in both. A position is measured on one page and checked on another; generation fails when a check lies more than 0.035 away. A table object supplies the coordinate only when the register confirms it. A position is `validated` only when it was measured on the frame or inside a page's controls and a page whose controls enclose the recorded coordinate confirms it.

Pixel reads by independent readers who were given the images and a list of parts to look for, and saw no table or definition data. Several readers shared the pages; the upper playfield's photographs were read twice, by different readers. The small screw holes of the two playfield pictures were found by size and shape.

Read by the curator: the four switches on the page owner-underside, which the curator identified by their wire colours.

| Page | Picture | Controls | Largest residual | Largest leave-one-out |
| --- | --- | ---: | ---: | ---: |
| `centre-ramps` | `ad9aa3cf1ba6.jpg` | 7 | 0.0024 | 0.0059 |
| `factory-underside` | `ps-002.jpg` | 32 | 0.009 | 0.0137 |
| `factory-upper` | `ps-000.jpg` | 52 | 0.0069 | 0.0085 |
| `figure-3` | `hb-12-000.png` | 12 | 0.0263 | 0.0438 |
| `left-centre-ramps` | `8206556878c3.jpg` | 7 | 0.0018 | 0.005 |
| `left-middle` | `3a54c8db4972.jpg` | 17 | 0.003 | 0.0035 |
| `lit-lower` | `image-25.jpg` | 47 | 0.0043 | 0.0064 |
| `lit-upper` | `image-25.jpg` | 30 | 0.0078 | 0.0093 |
| `owner-underside` | `a3ec2a8fae62.jpg` | 31 | 0.0274 | 0.0395 |
| `right-middle` | `e9a5bc20b3d6.jpg` | 22 | 0.0032 | 0.0061 |
| `slingshots` | `7f5dde935d7d.jpg` | 30 | 0.0032 | 0.0039 |
| `table-lower` | `Jungle_Lord_PF.png` | frame | - | - |
| `table-upper` | `Jungle_Lord_PF-Upper.jpg` | frame | - | - |
| `trough` | `8262422a1976.jpg` | 24 | 0.0019 | 0.0022 |
| `upper-five-bank` | `5348fe221489.jpg` | 25 | 0.0116 | 0.0144 |
| `upper-front` | `5b1c4d794464.jpg` | 13 | 0.0078 | 0.012 |
| `upper-mini-field` | `56cabb6476c3.jpg` | 17 | 0.006 | 0.0071 |
| `upper-right-front` | `cb38fd4b1fd1.jpg` | 20 | 0.0099 | 0.0125 |
| `upper-right-rear` | `9e0cb321e0f0.jpg` | 19 | 0.0113 | 0.0142 |
| `upper-triangles` | `6f09346b988c.jpg` | 24 | 0.0051 | 0.0071 |
| `whole-lower` | `image-26.jpg` | 47 | 0.0047 | 0.0069 |
| `whole-upper` | `image-26.jpg` | 18 | 0.0033 | 0.0056 |

## Estimates of hidden parts, and switch 43

| Position | x | y | Readings and their offsets |
| --- | ---: | ---: | --- |
| `buzzer` | 0.2 | 0.36 | factory-underside 0.0047 |
| `gi.left-side-rear` | 0.07 | 0.29 | lit-upper 0.0065, table gi25 0.0391 |
| `outhole` | 0.52 | 0.94 | trough 0.0151, owner-underside 0.0843, figure-3 0.0793, table Drain 0.0782 |
| `playfield-tilt` | 0.19 | 0.87 | owner-underside 0.0326, figure-3 0.0346 |
| `ramp-exit` | 0.85 | 0.87 | trough 0.032, owner-underside 0.0613, figure-3 0.0396, table BallRelease 0.02 |
| `ramp-second` | 0.76 | 0.89 | trough 0.0479, owner-underside 0.0381, figure-3 0.0806 |
| `sw43` | 0.938984 | 0.899207 | figure-3 0.0305 |

## General illumination

The 29 playfield bulbs that the photographs show are emitters of solenoid 3, whose relay cuts them. No factory source prints a count. Bulbs clipped sideways to the rear wall and the plastics' posts lie up to about .04 outside some photographs' controls. The screw holes of their brackets confirm them.

| Bulb | x | y | Status | Basis | Largest offset |
| --- | ---: | ---: | --- | --- | ---: |
| `gi1` | 0.19925 | 0.742363 | validated | table object, confirmed by the photo register | 0.0099 |
| `gi2` | 0.165563 | 0.677375 | validated | table object, confirmed by the photo register | 0.0025 |
| `gi3` | 0.687344 | 0.744496 | validated | table object, confirmed by the photo register | 0.009 |
| `gi4` | 0.723187 | 0.679078 | validated | table object, confirmed by the photo register | 0.0027 |
| `gi5` | 0.026969 | 0.513148 | observed | table object, confirmed by the photo register | 0.0033 |
| `gi6` | 0.859 | 0.59359 | observed | table object, confirmed by the photo register | 0.0099 |
| `gi7` | 0.870125 | 0.496266 | observed | table object, confirmed by the photo register | 0.0048 |
| `gi8` | 0.877719 | 0.429152 | observed | table object, confirmed by the photo register | 0.005 |
| `gi9` | 0.47475 | 0.443937 | validated | table object, confirmed by the photo register | 0.0045 |
| `gi10` | 0.447094 | 0.38616 | observed | table object, confirmed by the photo register | 0.0073 |
| `gi11` | 0.67725 | 0.406703 | observed | table object, confirmed by the photo register | 0.0091 |
| `gi12` | 0.623969 | 0.381332 | observed | table object, confirmed by the photo register | 0.0054 |
| `gi26` | 0.049996 | 0.46949 | observed | table object, confirmed by the photo register | 0.0167 |
| `gi.ramp-front` | 0.619 | 0.463 | validated | measured in the photo register | 0.0039 |
| `gi13` | 0.35 | 0.325016 | observed | table object, confirmed by the photo register | 0.015 |
| `gi14` | 0.7 | 0.324988 | validated | table object, confirmed by the photo register | 0.0334 |
| `gi15` | 0.952812 | 0.326684 | observed | table object, confirmed by the photo register | 0.0209 |
| `gi16` | 0.057125 | 0.233805 | validated | table object, confirmed by the photo register | 0.0065 |
| `gi17` | 0.183188 | 0.233348 | validated | table object, confirmed by the photo register | 0.0052 |
| `gi19` | 0.7955 | 0.164762 | validated | table object, confirmed by the photo register | 0.009 |
| `gi20` | 0.852031 | 0.113875 | validated | table object, confirmed by the photo register | 0.0042 |
| `gi22` | 0.416125 | 0.023184 | observed | table object, confirmed by the photo register | 0.0133 |
| `gi23` | 0.5325 | 0.022391 | observed | table object, confirmed by the photo register | 0.0127 |
| `gi24` | 0.753906 | 0.023457 | observed | table object, confirmed by the photo register | 0.017 |
| `gi.left-side-rear` | 0.07 | 0.29 | observed | estimate from several readings | 0.0391 |
| `gi.left-side-front` | 0.041 | 0.322 | observed | measured in the photo register | 0.0071 |
| `gi.left-triangle-front` | 0.391 | 0.36 | observed | measured in the photo register | 0.018 |
| `gi.right-wall-middle` | 0.959 | 0.249 | observed | measured in the photo register | 0.0102 |
| `gi.right-wall-rear` | 0.965 | 0.164 | observed | measured in the photo register | 0.0331 |

Left out: `gi18` stands on the wire hole of a rear-wall socket; no photograph shows a bulb there; `gi21` stands on a hole in the rear left corner that is dark in 56cabb6476c3.jpg, where the bulbs around it are lit; `gi25` stands .04 from the bulb the photographs show; the estimate gi.left-side-rear replaces it.
