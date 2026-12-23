# Austin Powers (Stern, 2001) spatial blockers

Retained VPX SHA-256 `e590de940b46c12da36008518ed16df4f9b088dc373bf59643a42df881b9bfbf`; script `06c326502baef4d61e62b0b81d7aaa24ec3e70a935000300560167dd0bf463bc`; 856-file extraction manifest `7ddbc4a55cb80d4c146db07dc51932aca1ddc07bd84700cd75d786ac5ec9061e`; world-space OBJ SHA-256 `7d16f8a635142d27a87ef4e6b4c1d9d025d3c00aa9608935f69e80468105ec95`; manual `43b880eb23248d78eaddb8682100135df120150ba3fae3c2b83ccd4ed212e861`.

Bounds: `left=0 top=0 right=952 bottom=2115`. Normalized coordinates use `x/952` and `y/2115` rounded to 6 decimal places.

## Placement status

- `validated`: 0 devices
- `observed`: 141 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 66
- used/optional devices with no placement record: 8
  - `device.aux1-uk-left-up-down-post`
  - `device.aux2-uk-center-up-down-post`
  - `device.aux3-uk-right-up-down-post`
  - `device.q27-flash-left-ramp`
  - `device.q31-flash-pops-x2`
  - `device.q5-flash-time-machine`
  - `gi.relay`
  - `lamp.54-dr-evil-spotlight-x2`

## Projection classes

- **switch:** Direct VPX object centers (triggers, walls, hit targets, bumpers, kickers, spinner). Trough 11-15 projected onto Ballrelease; Dr. Evil limit switches 22-23 onto Sw24P world OBJ center; Laser Beam 43-44 onto PCannon world OBJ center; Dancing Austin 52 onto AustinDancerP world OBJ center; EOS 81/83 onto RightFlipper/LeftFlipper.
- **solenoid:** Direct VPX kickers, plunger, bumpers, slingshots, flippers, magnet, gate, and modelled #906 flasher domes (Primitive68/10/9/11) and #89 flasher lights (FlasherLight25/26/28/29/30). Mechanisms Q7/Q19/Q20/Q21/Q22 projected onto world-space OBJ bounds centers of AustinDancerP, Sw24P, TimeMachineP, PCannon, and Primitive_RampDiverter.
- **lamp:** Direct script-bound Light centers for 68 of 69 playfield lamps (pop bumper lamps 13-15 use smaller-radius Bumper*_Flasher_a). Lamp 53 (Fire Button) is cabinet not_applicable; Lamp 54 (Dr. Evil Spotlight X2) is withheld.

## Unresolved physical geometry

- Flasher Q5 (Time Machine, manual qty 1) is withheld because the retained 1.01 table drives two flanking lights F105/F105a.
- Flasher Q27 (Left Ramp, manual qty 1) is withheld because the retained 1.01 table places FlasherLight27/F127a on the right side (776.1, 734.1) opposite to manual PDF p. 33.
- Flasher Q31 (Pops X2, manual qty 2) is withheld because the retained 1.01 table models only a single FlasherLight31.
- Lamp 54 (Dr. Evil Spotlight X2, manual qty 2 flanking Dr. Evil on PDF p. 37) is withheld because the retained 1.01 table models only a single Light54 in the pop bumpers.
- Optional UK-only Aux coils 33-35 (Post Save Up/Down Posts) are absent from the US-layout table and PDF p. 33.
- General Illumination channel 0 (49 physical bulbs: 37 playfield, 10 backbox light board, 2 coin door on PDF p. 107) is withheld because the retained 1.01 table models only 27 playfield GILights.
- All retained-table placements remain observed pending an independent drawing-callout fit (tools/drawing_callouts.py) or second independent factory-layout table.

## Promotion decision

partial: 15 of 16 coverage requirements are validated (zero unresolved conflicts); spatial_placement remains in coverage.missing due to unlocated Q5/Q27/Q31 flashers, Lamp 54, UK Aux 33-35, GI channel 0, and single-table observed status.
