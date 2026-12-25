# South Park (Sega, 1999) spatial blockers

Status: partial. The machine record is `partial` at `machines/partial/sega/south-park-1999.json`.

The coordinates start from the retained table, SHA-256 `39075dcb6ca5fb8f164a9d48b6e4b393fef85eae3607892f19f28318a4f8d1a8`, whose embedded script (SHA-256 `63881ced8ea42097d1dee146ee2df7b752160dbd9f04bbfd826b90b513e408bf`) binds its objects to addresses. Bounds are `left=0 top=0 right=952 bottom=2162`; a table coordinate is x/952 and y/2162, rounded to at most six places. Every placement is then checked against the machine.

## Blockers

- The two #89 bulbs of Q30 behind the oblong window of the back panel (`device.q30-kenny-and-back-panel-flashers.emitter.2` and `.3`) are observed only. One machine photographed from behind has them at x 0.81 and 0.893, but its sockets hold replacement LEDs whose heads can be bent. A film of another machine shows the bright spots at 0.826 to 0.845 and 0.888 to 0.911, partly behind a post, and the manual's drawing of the flash lamps puts the bulbs at 0.774 and 0.828. The table's F6b, 0.002 from the left bulb, is no independent source. Resolution path: a photograph of the rear of a second machine's back panel that shows both sockets, the oblong window and the round red window or the panel's end.

## Evidence decisions

- A table coordinate stays when a measurement lies within 0.02 of it or its printed number confirms it; otherwise the measured position is recorded.
- The location drawings of the manual only check points that the table or a photograph gave. No placement rests on two drawings. A part on the back panel needs the photographs of one machine and a separate source within 0.02 along the panel; the table is not one.
- 19 placements moved away from the table: `device.q1-trough-up-kicker.effect` (0.0232), `device.q14-kenny-pivot-dead.effect` (0.056), `device.q19-kenny-left.effect` (0.11), `device.q2-auto-launch.effect` (0.1225), `device.q20-kenny-right.effect` (0.1793), `device.q21-left-outlane-ball-deflector-uk-only.effect` (0.0901), `device.q22-right-outlane-ball-deflector-uk-only.effect` (0.0957), `device.q23-up-down-post-uk-only.effect` (0.059), `device.q5-toilet-seat-lid.effect` (0.0251), `switch.10-5-ball-trough-1-left.sensor` (0.2416), `switch.11-5-ball-trough-2.sensor` (0.1884), `switch.12-5-ball-trough-3.sensor` (0.138), `switch.13-5-ball-trough-4.sensor` (0.0792), `switch.14-5-ball-trough-vuk-opto.sensor` (0.0361), `switch.15-5-ball-stacking-opto.sensor` (0.0361), `switch.43-under-trough-toilet.sensor` (0.0986), `switch.44-under-trough-kenny.sensor` (0.1005), `switch.45-super-vuk.sensor` (0.0538), `switch.48-under-trough-super-vuk.sensor` (0.0981).
- The table has no object for one of Q30's back-panel bulbs and for three G.I. sockets; those four placements are measured.
- The table's G.I. light Gis26 (0.019, 0.205) stands where the playfield picture and the photographs show neither hole nor socket. Its former placement `gi.relay.emitter.29` is withdrawn and the number is not used again.
- The trough switches 13 to 15, switch 45, Q14, Q19, Q23 and lamp 53 lie at the edge of the photographs' controls, and Q5, Q20 and switch 48 lie between the controls on one playfield only. Two photographs agree on each, and its printed number is the independent check.

## Photo register

| Page | Picture | Controls | Largest residual | Largest leave-one-out error |
| --- | --- | --- | --- | --- |
| board | the retained table's playfield picture: the artwork of a bare board, seen square on | 0 | frame | frame |
| under-old | the underside of a playfield taken out of a machine (board 1) | 146 | 0.0122 | 0.0124 |
| under-old-wired | the underside of the same playfield with its harness and assemblies (board 1) | 67 | 0.0157 | 0.0166 |
| under-new | the underside of the playfield that replaced it (board 2) | 117 | 0.0121 | 0.0128 |
| under-new-2 | the underside of the replacement playfield, another photograph (board 2) | 96 | 0.0117 | 0.0126 |
| bare-top | the top of a bare playfield (board 3) | 165 | 0.0088 | 0.01 |
| under-k | the rear half of the underside of another machine's playfield (board 4) | 38 | 0.0165 | 0.0253 |
| under-k-front | the front half of the same underside (board 4) | 18 | 0.0093 | 0.0125 |
| under-r | the rear half of the underside of a fifth machine's playfield (board 5) | 45 | 0.0164 | 0.0175 |
| under-r-front | the front half of the same underside (board 5) | 15 | 0.0119 | 0.015 |
| under-r-2 | the same underside, another photograph (board 5) | 47 | 0.0161 | 0.0171 |
| top-new | the top of the replacement playfield (board 2) | 80 | 0.0118 | 0.0121 |
| top-r | the top of the fifth machine's playfield (board 5) | 69 | 0.0118 | 0.0122 |

Two pictures must agree within 0.035.

## Location drawings

| Drawing | Controls | Largest leave-one-out control error | Callouts that agree |
| --- | --- | --- | --- |
| manual PDF page 4: the lamp location drawing (DR. 5, right half) | 8 | 0.0109 | 60 |
| manual PDF page 4: the switch location drawing (DR. 5, left half) | 15 | 0.0115 | 35 |
| manual PDF page 5: the coil location drawing (DR. 7, left half) | 12 | 0.0068 | 14 |
| manual PDF page 5: the flash lamp location drawing (DR. 7, right half) | 15 | 0.0135 | 8 |
| manual PDF page 5: the coil location drawing again, for the two grey UK assemblies at the outlanes, which its controls enclose | 14 | 0.0048 | 0 |

A number must stand within 0.07 of its placement. Placements that no number checks:

- `switch.81-right-flipper-end-of-stroke.sensor`, `switch.83-left-flipper-end-of-stroke.sensor`: DR. 5 draws no number for the end-of-stroke switches; the flipper's pivot is measured instead.
- `device.q15-left-flipper.effect`, `device.q16-right-flipper.effect`: The printed number stands on the coil, away from the pivot at which a flipper is recorded; the pivot is measured instead.
- `device.q6-mr-hankey-latch.effect`: The printed number stands on the trip coil at the front left of the Mr. Hankey assembly, 0.07 to 0.09 from the figure at which both of that assembly's coils are recorded.
- `device.q1-trough-up-kicker.effect`: The printed number stands on the trough's long black bar, 0.2 from its right-hand end, so it does not mark the up-kicker; the opening is measured instead.
- `switch.49-left-turbo-bumper.sensor`, `switch.50-right-turbo-bumper.sensor`, `switch.51-bottom-turbo-bumper.sensor`: The printed number stands on the switch's body beside the bumper, 0.1 to its right on all three; the bumper itself is measured instead.
- `device.q25-stan-flashers-x2.emitter.1`, `device.q25-stan-flashers-x2.emitter.2`, `device.q26-chef-flashers-x2.emitter.1`, `device.q26-chef-flashers-x2.emitter.2`, `device.q27-kenny-flashers-x2.emitter.1`, `device.q27-kenny-flashers-x2.emitter.2`, `device.q28-kyle-flashers-x2.emitter.1`, `device.q28-kyle-flashers-x2.emitter.2`, `device.q29-cartman-flashers-x2.emitter.1`, `device.q29-cartman-flashers-x2.emitter.2`: The printed number stands on the flasher's drawn body, 0.03 to 0.09 from the insert that the flasher lights; the insert is measured instead.
- `device.q18-top-vuk-flasher.emitter`, `device.q30-kenny-and-back-panel-flashers.emitter.2`, `device.q30-kenny-and-back-panel-flashers.emitter.3`: Drawn behind the bar that stands for the back panel, seen from above; compared along the panel instead (see the back panel).
- `device.q21-left-outlane-ball-deflector-uk-only.effect`, `device.q22-right-outlane-ball-deflector-uk-only.effect`: The assembly itself is measured on this drawing, so its number on it is no check.

## Back panel

- Windows on the panel face on: red x 0.487 to 0.567, oblong x 0.759 to 0.948.
- The photograph from behind puts the panel's right-hand edge 0.0074 from where it is; the film's largest leave-one-out error along the panel is 0.0156.
- Two separate sources check these photographs: the film (YouTube 4LZqsTBkW9Y), which shows the machine of its maker and is fitted to nine features of that machine's panel, and the flash lamp drawing of DR. 7, which shows the panel from above as a bar with the bulbs behind it, so that x is the distance along the bar.
- The film's check for Q18 is the middle of the red window, predicted by a fit that leaves this window out. For Q30's bulbs it is the farthest of five frames; a post stands between the two bright spots and may hide part of each.
- A placement is settled when one of the two lies within 0.02 of the photographs and neither misses them by more than 0.035. The right bulb of Q30 is therefore not settled: the film is close enough, but the drawing contradicts it by 0.065, and the same film misses the left bulb by 0.035.

| Placement | x on the photographs | Film | Drawing | Table object | Status |
| --- | --- | --- | --- | --- | --- |
| `device.q18-top-vuk-flasher.emitter` | 0.527 | 0.0156 away | x 0.533, 0.0055 away | F18, 0.0067 away | validated |
| `device.q30-kenny-and-back-panel-flashers.emitter.2` | 0.81 | 0.035 away | x 0.774, 0.0361 away | F6b, 0.0018 away | observed |
| `device.q30-kenny-and-back-panel-flashers.emitter.3` | 0.893 | 0.0176 away | x 0.828, 0.065 away | none | observed |

## Projections

- **Flippers.** The flipper coils and the end-of-stroke contacts are recorded at the pivot of their flipper.
- **Turbo bumpers.** The coil and the switch of a bumper are recorded at its middle. DR. 5 prints the switch numbers 0.1 to the right of the bumpers.
- **Mr. Hankey.** The coils Q6 and Q13 sit on one assembly below the toilet and act on one figure, at which both are recorded. DR. 7 prints 13 within 0.05 of it and 6 0.07 to 0.09 away, on the front left of the assembly, where the trip coil is mounted. No photograph shows either coil.
- **Kenny.** The coils Q14, Q19 and Q20 are recorded where they hang below the playfield; the #906 bulb of Q30 and the lamp 30 at the figure.
- **Trough optos.** Switches 14 and 15 are the two beams of one opto board pair at the up-kicker; both are recorded at the middle of the board.
- **Trough up-kicker.** Q1 is recorded at the opening through which the trough serves a ball.
- **Auto launch.** Q2 is recorded at its coil; the table's Plunger object stands 0.12 in front of it.
- **UK equipment.** Q21 and Q22 are recorded at the middle of the four screw holes for the brackets of the outlane ball deflectors. The undersides of boards 1 and 2 show all four at each outlane, although only UK machines were fitted with the parts, and the coil location drawing (DR. 7) draws the assemblies there. The short slots about 0.03 away, at (0.041, 0.646) and (0.858, 0.645), hold the adjustable outlane posts, fixed posts with a rubber, as on the photographed boards 2 and 5. Q23 is recorded at the hole between the flippers, 0.014 from the middle of its drawn assembly.
- **Inserts.** A lamp or flasher under the playfield is recorded at the insert it lights. The two bulbs of Q25 to Q29 share their inserts with the lamps of the same face and arrow.
- **Back panel.** Q18 and two bulbs of Q30 are on the back panel; their y is that of the panel. Their height on the panel is not recorded.

## Counts

- Placements: 172 (observed 2, validated 170)
- Located input addresses: 40
- Located output bindings: 91
- Outputs with an omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 17
- Inputs with a controlled `dip_switch` record: 8
- Inputs with a controlled `unused` record: 19
- Outputs with a controlled `cabinet_or_service` record: 2
- Outputs with a controlled `unused` record: 20
- Outputs with a controlled `virtual` record: 18

## Retained evidence

- Table extraction: 884 files, manifest SHA-256 `aae0b1258026105af3e02909e77dbf9d258be8138705ea40968e68acbb2e512c`.
- Manual SHA-256 `c25723bfc9bb8726c12b1fc3f9a6d74df60ebe8ce7da1937e06a38ace1b59f0a`; committed excerpts under `evidence/excerpts/sega.south-park.1999/`.
- `external:pinmame-review-artifacts/south-park-1999/photographs/`, manifest SHA-256 `92159b6bf47679ecc879a4470e730bef178ca63b0d521f62fcc5e465de2ac88a`.
- `external:pinmame-review-artifacts/south-park-1999/placement-reads/`, manifest SHA-256 `52693b771e586b4f5c119c7e3ee8af68dd4a14e86b40c3353cc2348906912295`.
