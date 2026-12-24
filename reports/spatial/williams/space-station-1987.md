# Space Station (Williams, 1987) spatial review

Status: validated. The machine record is `author_ready` at `machines/author-ready/williams/space-station-1987.json`.

The geometry source is VPW's retained `Space Station (Williams 1987) VPW v1.0.vpx`, SHA-256 `3d595e21bc52cf39ba2741902526a0bcbce45de101490d24e3127dcefa4d1d25`, whose embedded script (SHA-256 `075c55dd8ef256266c58cf6033433f84cef231823704af8136b9414d593cb6ff`) is the pinned known-working v1.0.1 script (SHA-256 `0d47d55e2f5cbf6208ace2b01a1beaf30ff0e6e94d51c6712adc17eb282ae9e9`) apart from whitespace and one trailing changelog comment, so every cited script line is the same in both. Bounds are `left=0 top=0 right=952.941 bottom=1976.471`; every coordinate is x/952.941 and y/1976.471, rounded to at most six places.

## Evidence decisions

- A placement is the centre of the table object the script binds to the address: a trigger, kicker, hit target, bumper or drop-target wall for a switch, the `lN` light vpmMapLights binds for each lamp, the script-driven `fN` lights for each flasher, the bulb lights of the GI and gi_green collections for the playfield G.I., and the slingshot walls, bumpers and kickback for their coils.
- 119 of the 119 placements that the manual's numbered drawings check land within 0.07 normalized of their own callout under both fits (rule below).
- Photographs of playfields from above and below check the G.I. and the flash lamps, which the manual does not draw, and place the bulbs that the table lacks: the second lamp of output 42 and the mini-playfield's G.I. (below).
- Sensors and coils with no table object of their own (the Space Station optos and motor, the outhole, feeder, popper, drop-reset and dock coils) are documented projections onto their own mechanism's object.
- Backbox and cabinet devices take controlled `not_applicable` records: the insert-board lamps 37, 41, 46-49 and 57, the backbox flashers 30 and 31, the insert G.I. (11), the knocker, the A/C relay, the cabinet, lane-change and diagnostic switches, the Country jumper and the four displays.

## Callout check

Rule: A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it.

- pdf-54 (Space Station manual PDF 54, printed page 50: switch locations drawing): 9 controls, control RMS 0.0028, control leave-one-out max 0.0066; 48 callout pairs, 48 in the callout fit, leave-one-out max 0.0682.
- pdf-57 (Space Station manual PDF 57, printed page 53: lamp locations drawing): 9 controls, control RMS 0.0026, control leave-one-out max 0.0076; 57 callout pairs, 57 in the callout fit, leave-one-out max 0.0259.
- pdf-58 (Space Station manual PDF 58, printed page 54: solenoid locations drawing): 9 controls, control RMS 0.0031, control leave-one-out max 0.0097; 14 callout pairs, 14 in the callout fit, leave-one-out max 0.047.

Checked 119, validated 119.

## Photographs

Seeds `tools/seeds/williams/space-station-1987-photos.json` SHA-256 `89a531369a678b2d6d63177c329361684eb5f94d03fa34781a0c54b0b9c7b35a` and `tools/seeds/williams/space-station-1987-cameras.json` SHA-256 `fac49381612ecbd4d721a7b8d56da0f5c6c538753904219bf9bbee93c96de423`; files `williams.space-station.1987/playfield-photos`, manifest SHA-256 `a808061908f89f0420a40914b210898d19ccff672ae022f516cfc28ec75b45f2`.

- Playfield G.I. (9, 10): a bare factory playfield, seen from below, is fitted to the table through 48 inserts, switch slots and rear corners; worst leave-one-out 0.0156. The inserts alone lead to the slots and corners within 0.0148, and the score ladder's fourteen arrows, not in the fit, lie at most 0.0124 from the table's. Each of the 51 table lights stands over a hole or opening of its own, at most 0.0085 away. The letter beside 25 of the holes can be read, and it is W at every white light and G at every green one.
- Relaunch flash lamps (25): their sockets on a wired playfield are 0.0065 (left) and 0.004 (right) from the table's lights; worst leave-one-out 0.0265.
- Relaunch lamp (42): the 5C board's two sockets are at (0.452, 0.784) and (0.448, 0.82); worst leave-one-out 0.0186. The front one is partly hidden and lies beyond the board's other sockets, so it has a second check: the middle of the two is 0.0037 from the centre of their round insert.
- Mini-playfield G.I. (9): the assembly drawing R-11780 is to scale; its three lane slots fit switches 14-16 within 0.0037 and give the bulbs (0.167, 0.105), (0.284, 0.113), (0.377, 0.112), (0.5, 0.094).
- Raised parts, each located from the sight lines of two to four photographs whose cameras are fitted to 49-51 inserts (offset from the placement's own object): dome centre 0.006; dome left front 0.002; dome left rear 0.003; dome right front 0.005; dome right rear 0.008; mini 1 0.013; mini 2 0.017; mini 3 0.019; mini 4 0.006; panel 1 0.005; panel 2 0.016; panel 3 0.013; panel 4 0.013; panel 5 0.03; window 1 0.021; window 2 0.018; window 3 0.005; window top left 0.017.
- Which dome is which on the top panel: stickers beside the sockets on the back of an owner's panel read #1251, #89, #1251, #89, #1251, so 15 has the outer and middle domes and 29 the two between.
- Jet-bumper G.I. (9): one bulb in each bumper, placed at the bumper's centre.

## Explicit projections

- Switch 52: Projected onto the Space Station's rotation centre (the pivot of Primitive BM_SS_01, which the script turns about its own position): the C-11872 opto board sits on the station's shaft under the playfield, and the script writes 52 from its modelled angle rather than from an object.
- Switch 53: Projected onto the Space Station's rotation centre; see switch 52.
- Solenoid 1: Projected onto the drain kicker sw10 the script kicks from; the outhole kicker coil has no object of its own.
- Solenoid 2: Projected onto the trough kicker sw11 the script releases from; the C-9638-3 feeder has no object of its own.
- Solenoid 3: Projected onto the left popper's switch trigger sw41, whose ball the script lifts; the D-11335-1 popper coil has no object of its own.
- Solenoid 4: Projected onto the right popper's switch trigger sw42, whose ball the script lifts; the popper coil has no object of its own.
- Solenoid 6: Projected onto the bank's middle drop target sw58; the reset coil sits below the bank and has no object of its own.
- Solenoid 8: Projected onto the single drop target sw33; its reset coil sits below it and has no object of its own.
- Solenoid 16: Projected onto the Space Station's rotation centre (the pivot of Primitive BM_SS_01); the motor sits below the station on its shaft.
- Solenoid 17: Projected onto the right lock's switch trigger sw45, whose ball the script kicks; the dock kicker has no object of its own.
- Solenoid 32: Projected onto the left lock's switch trigger sw47, whose ball the script kicks; the kickbig has no object of its own.

## Clamped placements

- Solenoid 15, f15: raw y -12.5083 clamped to 0.0
- Solenoid 15, f15b: raw y -12.8071 clamped to 0.0
- Solenoid 15, f15c: raw y -12.8071 clamped to 0.0
- Solenoid 29, f29: raw y -12.7503 clamped to 0.0
- Solenoid 29, f29b: raw y -12.1875 clamped to 0.0

## Counts

- Placements: 217 (validated 217)
- Located input addresses: 48
- Located output bindings: 80
- Inputs with an omitted spatial key: 0
- Outputs with an omitted spatial key: 0
- Inputs with a controlled `cabinet_or_service` record: 16
- Inputs with a controlled `dip_switch` record: 1
- Inputs with a controlled `unused` record: 12
- Outputs with a controlled `cabinet_or_service` record: 11
- Outputs with a controlled `internal_nonvisual` record: 1
- Outputs with a controlled `unused` record: 2
- Outputs with a controlled `virtual` record: 20

## Promotion decision

Every controller address is enumerated with a semantic disposition, every printed wiring detail is recorded, the mechanisms and both production insert boards are covered, polarity is settled by the ROM's Switch Levels test and every placement is validated, so the record is `author_ready`.
