# Batman: The Dark Knight Pro (Stern, 2008) spatial audit

Table 1.0.5 of the Pro (SHA-256 `7bcb72629dea94436275bcd9f9de2a882e39fb9aae62d9f3c0f29c51a16513de`, playfield 952 by 2115 units) sets the frame. 169 devices have 227 placements; 66 devices have a `not_applicable` record.

## The fits

- Board scan: 26 slots, inserts and sockets of the table; each is predicted within 0.0057 when it is left out. All 70 inserts of the scan lie within 0.0074 of the table's light for that lamp (limit 0.012).
- Lighting drawing, PDF page 121: 21 controls, 0.0248 at most when one is left out.
- Photograph of the underside: 27 controls, 0.0166 at most when one is left out.

## Drawing callout check

A placement is validated when its own callout on the factory location drawing (each callout paired with at most one placement of its label, nearest first) lands within 0.07 normalized of it under two least-squares fits of that page: one on independently read controls (jet-bumper caps and flipper pivots, or another crisp mechanism feature where balloons hide a pivot), and one, measured leave-one-out, on the page's other callout reads, from which any read beyond the limit is dropped. Placements without such a read keep their table status. Placements measured on a drawing are never checked against it. It validates 39 of the 39 placements it checks ([seed](../../../tools/seeds/stern/batman-the-dark-knight-pro-2008-callouts.json)).

A label in a box, or one that stands clear of any part, confirms nothing by itself. Each of those placements needs the check named here:

| Placement | Why the callout does not settle it | Check | Against | Offset |
| --- | --- | --- | --- | --- |
| `switch.1-batman-b-target.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 1 | 0.015 |
| `switch.2-batman-a-target.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 2 | 0.015 |
| `switch.3-batman-t-target.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 3 | 0.014 |
| `switch.4-batman-m-target.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 4 | 0.015 |
| `switch.5-batman-a2-target.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 5 | 0.016 |
| `switch.6-batman-n-target.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 6 | 0.018 |
| `switch.7-left-top-lane.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 7 | 0.001 |
| `switch.8-middle-top-lane.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 8 | 0.001 |
| `switch.9-right-top-lane.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 9 | 0.001 |
| `switch.11-alfred-target.sensor` | Its label marks no part; a second source shows the part itself. | place | board opening.right-small-opening | 0.012 |
| `switch.12-scarecrow-vuk.sensor` | Its label marks no part; a second source shows the part itself. | place | drawn scarecrow-kicker | 0.006 |
| `switch.13-center-ramp-entrance.sensor` | Its label marks no part; a second source shows the part itself. | place | drawn centre-ramp-gate | 0.003 |
| `switch.35-left-loop.sensor` | Its label marks no part; a second source shows the part itself. | place | drawn left-loop-gate | 0.003 |
| `switch.36-left-joker-target.sensor` | Its label marks no part; a second source shows the part itself. | place | table sw36 | 0.004 |
| `switch.37-center-joker-target.sensor` | Its label marks no part; a second source shows the part itself. | place | table sw37 | 0.007 |
| `switch.48-right-joker-target.sensor` | Its label marks no part; a second source shows the part itself. | place | table sw48 | 0.006 |
| `switch.38-pop-bumper-target.sensor` | Its label marks no part; a second source shows the part itself. | place | board opening.bumper-opening-a | 0.005 |
| `switch.41-right-loop.sensor` | Its label marks no part; a second source shows the part itself. | place | drawn right-loop-gate | 0.001 |
| `switch.42-scarecrow-vuk-exit.sensor` | Its label marks no part; a second source shows the part itself. | place | drawn vuk-exit-gate | 0.005 |
| `switch.44-top-right-eject.sensor` | Its label marks no part; a second source shows the part itself. | place | board opening.rear-right-opening | 0.022 |
| `switch.46-joker-lockup.sensor` | Its label marks no part; a second source shows the part itself. | place | board opening.lock-opening | 0.013 |
| `switch.47-batmobile-crash-target.sensor` | Its label marks no part; a second source shows the part itself. | place | board opening.left-opening-3 | 0.006 |
| `switch.53-mini-playfield-top-left.sensor` | Its label marks no part; a second source shows the part itself. | place | drawn mini-slot-rear-left | 0.001 |
| `switch.54-mini-playfield-top-right.sensor` | Its label marks no part; a second source shows the part itself. | place | drawn mini-slot-rear-right | 0.002 |
| `switch.55-mini-playfield-bottom-left.sensor` | Its label marks no part; a second source shows the part itself. | place | drawn mini-slot-front-left | 0.001 |
| `switch.63-mini-playfield-bottom-right.sensor` | Its label marks no part; a second source shows the part itself. | place | drawn mini-slot-front-right | 0.002 |
| `switch.26-left-slingshot.sensor.upper` | Its label marks no part; a second source shows the part itself. | place | board opening.sling-left-upper | 0.032 |
| `switch.26-left-slingshot.sensor.lower` | Its label marks no part; a second source shows the part itself. | place | board opening.sling-left-lower | 0.017 |
| `switch.27-right-slingshot.sensor.upper` | Its label marks no part; a second source shows the part itself. | place | board opening.sling-right-upper | 0.009 |
| `switch.27-right-slingshot.sensor.lower` | Its label marks no part; a second source shows the part itself. | place | board opening.sling-right-lower | 0.018 |
| `switch.50-joker-position-1-home.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 50 | 0.034 |
| `switch.51-joker-position-2-middle.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 51 | 0.031 |
| `switch.64-batmobile-ramp-eject.sensor` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p7 label 64 | 0.007 |
| `switch.14-right-standup-target.sensor` | Its label is a box in free space or beside another part. | photographs | sw14, 7 photographs | 0.014 |
| `switch.34-left-loop-spinner.sensor` | Its label is a box in free space or beside another part. | photographs | sw34, 6 photographs | 0.007 |
| `switch.39-pop-bumper-spinner.sensor` | Its label is a box in free space or beside another part. | photographs | sw39, 6 photographs | 0.006 |
| `switch.45-joker-drop-target.sensor` | Its label is a box in free space or beside another part. | photographs | psw45, 5 photographs | 0.009 |
| `switch.49-left-standup-target.sensor` | Its label is a box in free space or beside another part. | photographs | tsw49, 6 photographs | 0.01 |
| `switch.d16-scarecrow-crane-hit.sensor` | Its label is a box in free space or beside another part. | photographs | wallcrane1, 3 photographs | 0.032 |
| `device.21-back-panel-flasher.emitter` | Its label is a box in free space or beside another part. | photographs | 2 photographs |  |
| `device.27-left-slingshot-flasher.emitter` | Its label is a box in free space or beside another part. | photographs | Flasherbase1, 4 photographs | 0.005 |
| `device.29-right-slingshot-flasher.emitter` | Its label is a box in free space or beside another part. | photographs | Flasherbase2, 5 photographs | 0.009 |
| `lamp.59-mini-playfield-bottom-left.emitter` | Its label is a box in free space or beside another part. | photographs | 2 photographs |  |
| `lamp.62-mini-playfield-top-left.emitter` | Its label is a box in free space or beside another part. | photographs | 2 photographs |  |
| `lamp.68-mini-playfield-bottom-right.emitter` | Its label is a box in free space or beside another part. | photographs | 2 photographs |  |
| `lamp.75-mini-playfield-top-right.emitter` | Its label is a box in free space or beside another part. | photographs | 2 photographs |  |
| `lamp.78-batmobile-illumination.emitter` | Its label is a box in free space or beside another part. | photographs | L78a, 3 photographs | 0.027 |
| `lamp.79-joker-illumination.emitter` | Its label is a box in free space or beside another part. | photographs | L79a, 3 photographs | 0.025 |
| `lamp.80-scarecrow-illumination.emitter` | Its label is a box in free space or beside another part. | photographs | L80a, 2 photographs | 0.044 |
| `switch.56-crane-position-6-away.sensor` | One box serves the six optos of the crane's board; the board's own layout places them. | crane | board 520-5290-00 under the inserts of lamps 86 to 88 | 0.005 |
| `switch.57-crane-position-5.sensor` | One box serves the six optos of the crane's board; the board's own layout places them. | crane | board 520-5290-00 under the inserts of lamps 86 to 88 | 0.005 |
| `switch.58-crane-position-4.sensor` | One box serves the six optos of the crane's board; the board's own layout places them. | crane | board 520-5290-00 under the inserts of lamps 86 to 88 | 0.005 |
| `switch.59-crane-position-3.sensor` | One box serves the six optos of the crane's board; the board's own layout places them. | crane | board 520-5290-00 under the inserts of lamps 86 to 88 | 0.005 |
| `switch.60-crane-position-2.sensor` | One box serves the six optos of the crane's board; the board's own layout places them. | crane | board 520-5290-00 under the inserts of lamps 86 to 88 | 0.005 |
| `switch.61-crane-position-1-home.sensor` | One box serves the six optos of the crane's board; the board's own layout places them. | crane | board 520-5290-00 under the inserts of lamps 86 to 88 | 0.005 |
| `switch.18-trough-4-left.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.19-trough-3.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.20-trough-2.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.21-trough-1-right.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.22-trough-jam.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.52-joker-position-3-away.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.d10-left-flipper-end-of-stroke.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `switch.d12-right-flipper-end-of-stroke.sensor` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.15-left-flipper.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.16-right-flipper.effect` | No source gives the exact place of the part; the note of its device discloses the projection. | projection |  |  |
| `device.2-auto-launch.effect` | Its label marks no part; a second source shows the part itself. | place | point drawn.auto-launch | 0.011 |
| `device.3-top-right-eject.effect` | Its label marks no part; a second source shows the part itself. | place | board opening.rear-right-opening | 0.022 |
| `device.9-left-pop-bumper.effect` | Its label marks no part; a second source shows the part itself. | place | table sw30 | 0.004 |
| `device.12-left-control-gate.effect` | Its callout stands on the part, but the view of the top has only three of those, too few for a fit of their own; its distance is taken by the view's controls. | callout | p11-top label 12 | 0.022 |
| `device.14-batmobile-ramp-control-gate.effect` | Its callout stands on the part, but the view of the top has only three of those, too few for a fit of their own; its distance is taken by the view's controls. | callout | p11-top label 14 | 0.016 |
| `device.23-scarecrow-flasher.emitter` | Its callout stands on the part, but the view of the top has only three of those, too few for a fit of their own; its distance is taken by the view's controls. | callout | p11-top label 23 | 0.004 |
| `device.17-left-slingshot.effect` | Its label marks no part; a second source shows the part itself. | place | point drawn.left-slingshot-coil | 0.032 |
| `device.18-right-slingshot.effect` | Its label marks no part; a second source shows the part itself. | place | point drawn.right-slingshot-coil | 0.033 |
| `device.19-scarecrow-home-flasher.emitter` | Its label marks no part; a second source shows the part itself. | place | table F19a | 0.006 |
| `device.22-joker-flasher-x3.emitter.left` | Its label marks no part; a second source shows the part itself. | place | table F22c | 0.003 |
| `device.22-joker-flasher-x3.emitter.right` | Its label marks no part; a second source shows the part itself. | place | table F22b | 0.002 |
| `device.22-joker-flasher-x3.emitter.front` | Its label marks no part; a second source shows the part itself. | place | table F22a | 0.008 |
| `device.25-pop-bumpers-flasher-x3.emitter.left` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p11-top label 25 | 0.013 |
| `device.25-pop-bumpers-flasher-x3.emitter.rear` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p11-top label 25 | 0.025 |
| `device.25-pop-bumpers-flasher-x3.emitter.right` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p11-top label 25 | 0.016 |
| `device.32-batmobile-crash-flasher-x2.emitter.rear` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p11-bottom label 32 | 0.004 |
| `device.32-batmobile-crash-flasher-x2.emitter.front` | Its label is a box, or stands clear of the part, so it shows the neighbourhood only. | label | p11-bottom label 32 | 0.012 |
| `lamp.76-bat-symbol.emitter.left` | Its label marks no part; a second source shows the part itself. | place | table L76 | 0.045 |
| `lamp.76-bat-symbol.emitter.right` | Its label marks no part; a second source shows the part itself. | place | table L76 | 0.047 |
| `lamp.3-shoot-again.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 3, light l3 | 0.002 |
| `lamp.4-left-outlane.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 4, light l4 | 0.002 |
| `lamp.5-left-return-lane.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 5, light l5 | 0.004 |
| `lamp.9-joker-multiplier.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 9, light l9 | 0.005 |
| `lamp.10-right-return-lane.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 10, light l10 | 0.006 |
| `lamp.11-right-outlane.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 11, light l11 | 0.001 |
| `lamp.12-bruce-wayne.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 12, light l12 | 0.004 |
| `lamp.13-commissioner-gordon.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 13, light l13 | 0.005 |
| `lamp.14-rachel-dawes.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 14, light l14 | 0.003 |
| `lamp.15-the-scarecrow.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 15, light l15 | 0.003 |
| `lamp.16-the-joker.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 16, light l16 | 0.003 |
| `lamp.17-harvey-dent.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 17, light l17 | 0.004 |
| `lamp.18-lucius-fox.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 18, light l18 | 0.005 |
| `lamp.19-alfred-pennyworth.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 19, light l19 | 0.003 |
| `lamp.20-batman-b.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 20, light L20 | 0.004 |
| `lamp.21-batman-a.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 21, light L21 | 0.002 |
| `lamp.22-batman-t.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 22, light L22 | 0.005 |
| `lamp.23-batman-m.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 23, light L23 | 0.003 |
| `lamp.24-batman-a2.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 24, light L24 | 0.003 |
| `lamp.25-batman-n.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 25, light L25 | 0.002 |
| `lamp.26-impostors.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 26, light l26 | 0.005 |
| `lamp.27-extricate-lau.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 27, light l27 | 0.004 |
| `lamp.28-rescue-rachel.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 28, light l28 | 0.004 |
| `lamp.29-locate-the-joker.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 29, light l29 | 0.007 |
| `lamp.31-left-loop-multiplier.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 31, light l31 | 0.004 |
| `lamp.32-crane-position-6-away.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 32, light l32 | 0.004 |
| `lamp.33-bat-missions.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 33, light L33 | 0.005 |
| `lamp.34-mystery.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 34, light L34 | 0.007 |
| `lamp.39-left-gordon-target.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 39, light L39 | 0.002 |
| `lamp.40-left-multiplier-target.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 40, light l40 | 0.006 |
| `lamp.42-crane-position-5.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 42, light l42 | 0.002 |
| `lamp.43-crane-position-4.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 43, light l43 | 0.002 |
| `lamp.44-crane-position-3.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 44, light l44 | 0.002 |
| `lamp.45-crane-position-2.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 45, light l45 | 0.007 |
| `lamp.50-center-ramp-multiplier.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 50, light l50 | 0.003 |
| `lamp.51-scarecrow-vuk-multiplier.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 51, light l51 | 0.004 |
| `lamp.52-right-loop-multiplier.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 52, light l52 | 0.006 |
| `lamp.53-right-multiplier-target.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 53, light l53 | 0.003 |
| `lamp.55-super-jackpot.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 55, light L55 | 0.001 |
| `lamp.56-scarecrow.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 56, light L56 | 0.002 |
| `lamp.57-extra-ball.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 57, light l57 | 0.002 |
| `lamp.63-right-loop-arrow.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 63, light L63 | 0.005 |
| `lamp.64-bat-pod.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 64, light L64 | 0.004 |
| `lamp.65-grappling-hook.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 65, light L65 | 0.002 |
| `lamp.66-machine-gun.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 66, light L66 | 0.005 |
| `lamp.67-cannon.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 67, light L67 | 0.001 |
| `lamp.69-scarecrow-skill-shot.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 69, light L69 | 0.003 |
| `lamp.70-batmobile-skill-shot.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 70, light L70 | 0.002 |
| `lamp.71-joker-skill-shot.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 71, light L71 | 0.002 |
| `lamp.72-left-top-lane.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 72, light L72 | 0.008 |
| `lamp.73-middle-top-lane.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 73, light L73 | 0.005 |
| `lamp.74-right-top-lane.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 74, light L74 | 0.005 |
| `lamp.87-scarecrow-crane-board-white-led-1.emitter` | Its label covers the insert and hides its outline; the label and the table's light for the lamp both lie on the insert that the scan shows. | insert | p9 label 87, light L87 | 0.009 |

Three lamps stand on an object that the table's script does not tie to them: lamp 24, `L24`: the script ties lamps 24 and 25 to the object of lamp 20; the lamp drawing prints 24 at this insert; lamp 25, `L25`: the script ties lamps 24 and 25 to the object of lamp 20; the lamp drawing prints 25 at this insert; lamp 77, `L77`: the script assigns no object to lamp 77; the lamp drawing prints 77 inside this lens.

## Parts above the playfield

The controls of each camera are points of the playfield artwork that the photograph shares with the scan of the board. Parts with an object of the table check the fit, with a limit of 0.05; the others are measured inside the ground that those cover.

| Photograph | Controls | Largest control error in pixels |
| --- | --- | --- |
| I3 | 34 | 2.4 |
| I7 | 34 | 2.7 |
| I8 | 34 | 3.1 |
| I9 | 34 | 2.1 |
| P1 | 34 | 4.9 |
| P2 | 34 | 3.7 |
| P3 | 34 | 5.9 |
| P5 | 34 | 5.4 |
| P6 | 34 | 4.0 |

| Part | x, y | Height above the playfield | Photographs | Largest distance between the reads and the part, pixels | Compared with | Offset |
| --- | --- | --- | --- | --- | --- | --- |
| back-panel-bulb-1 | 0.082, 0.0 | 361 | 2 | 5.9 | rear edge | 0.005 |
| back-panel-bulb-2 | 0.173, 0.0 | 359 | 2 | 4.7 | rear edge | 0.003 |
| back-panel-bulb-3 | 0.266, 0.0 | 362 | 2 | 5.7 | rear edge | 0.011 |
| back-panel-bulb-4 | 0.354, 0.0 | 360 | 2 | 3.1 | rear edge | 0.006 |
| back-panel-bulb-5 | 0.444, 0.0 | 363 | 2 | 3.5 | rear edge | 0.008 |
| back-panel-bulb-6 | 0.535, 0.0 | 359 | 2 | 3.4 | rear edge | 0.002 |
| back-panel-bulb-7 | 0.625, 0.0 | 362 | 2 | 0.8 | rear edge | 0.01 |
| back-panel-bulb-8 | 0.719, 0.0 | 361 | 2 | 1.7 | rear edge | 0.006 |
| back-panel-lamp-59 | 0.802, 0.0 | 278 | 2 | 6.5 | rear edge | 0.017 |
| back-panel-lamp-62 | 0.797, 0.0 | 327 | 2 | 6.1 | rear edge | 0.006 |
| back-panel-lamp-68 | 0.879, 0.0 | 284 | 2 | 1.9 | rear edge | 0.007 |
| back-panel-lamp-75 | 0.881, 0.0 | 326 | 2 | 5.1 | rear edge | 0.01 |
| back-panel-window | 0.696, 0.0 | 297 | 2 | 4.7 | rear edge | 0.007 |
| bumper-reflector | 0.822, 0.21 | 121 | 2 | 0.2 | L80a4 | 0.014 |
| bumper-spinner | 0.618, 0.295 | 61 | 6 | 3.4 | sw39 | 0.006 |
| corner-post-reflector-lower | 0.858, 0.362 | 273 | 2 | 7.3 | L80a | 0.019 |
| corner-post-reflector-upper | 0.909, 0.349 | 304 | 2 | 1.8 | L80a | 0.044 |
| crane-front | 0.841, 0.538 | 208 | 3 | 8.2 | wallcrane1 | 0.032 |
| joker-drop-target | 0.4, 0.251 | 37 | 5 | 6.7 | psw45 | 0.009 |
| left-dome | 0.212, 0.749 | 149 | 4 | 9.8 | Flasherbase1 | 0.005 |
| left-drum-reflector | 0.207, 0.159 | 147 | 3 | 11.7 | L78a | 0.027 |
| left-loop-spinner | 0.18, 0.28 | 70 | 6 | 6.1 | sw34 | 0.007 |
| left-slingshot-reflector-inner | 0.236, 0.665 | 106 | 2 | 4.5 | L80a2 | 0.013 |
| left-slingshot-reflector-outer | 0.152, 0.666 | 167 | 2 | 0.2 | L80a3 | 0.022 |
| left-standup-target | 0.319, 0.364 | 31 | 6 | 9.5 | tsw49 | 0.01 |
| right-dome | 0.7, 0.746 | 135 | 5 | 8.2 | Flasherbase2 | 0.009 |
| right-drum-reflector | 0.421, 0.208 | 142 | 3 | 4.4 | L79a | 0.025 |
| right-slingshot-reflector | 0.694, 0.665 | 123 | 5 | 13.5 | L80a1 | 0.03 |
| right-standup-target | 0.675, 0.338 | 34 | 7 | 8.2 | sw14 | 0.014 |

P2 and P3 show one machine; P1, P5 and P6 show three more, and the photographs I3, I7, I8 and I9 from IPDB another. The chrome reflectors stand on brackets that are bent by hand, so the same reflector can lie up to about 0.03 apart on two machines. Reads that the reader called uncertain place nothing: the two drum reflectors on I3, and the left one on P1, where a lit bulb behind it was read, and on P3. The front of the crane was also read on P3, up to 20 pixels, or 0.01, from the place that the three others give; it is left out.

## The crane's board

The layout of board 520-5290-00 (PDF page 159) is turned over and scaled so that its three diodes stand under the inserts of lamps 86 to 88; they fit within 0.0046. The six optos then lie between 0.0954 and 0.1009 playfield widths from the crane's pivot in the table, which the fit does not use.

## Back panel

Photographs place the eight bulbs of the upper row; the lighting drawing predicts each within 0.0039 from the other seven. The same line carries the six bulbs of the lower row over: x 0.097, 0.196, 0.296, 0.401, 0.499, 0.6.

## General-illumination sockets

The limit is 0.04. The drilled holes of the board place the sockets, or the table where a socket stands in a slingshot opening, and the lighting drawing shows a lettered disc at each.

| Socket | x, y | Placed by | Lighting drawing offset | Table light offset | Underside offset | Beyond the controls |
| --- | --- | --- | --- | --- | --- | --- |
| b1 | 0.51, 0.21 | board hole | 0.007 | 0.005 |  |  |
| b2 | 0.51, 0.183 | board hole | 0.008 | 0.004 | 0.011 |  |
| b3 | 0.51, 0.156 | board hole | 0.009 | 0.005 |  |  |
| b4 | 0.54, 0.135 | board hole | 0.008 |  |  |  |
| b5 | 0.569, 0.083 | board hole | 0.006 | 0.003 |  |  |
| b6 | 0.658, 0.093 | board hole | 0.006 | 0.003 |  |  |
| b7 | 0.745, 0.103 | board hole | 0.006 | 0.0 |  |  |
| b8 | 0.834, 0.113 | board hole | 0.006 | 0.002 | 0.025 | underside 0.031 |
| b9 | 0.24, 0.1 | board hole | 0.007 | 0.005 |  |  |
| b10 | 0.073, 0.057 | board hole | 0.009 |  | 0.008 | board 0.013, underside 0.014 |
| b11 | 0.133, 0.054 | board hole | 0.006 | 0.001 |  |  |
| b12 | 0.093, 0.013 | board hole | 0.007 |  |  |  |
| b13 | 0.926, 0.034 | board hole | 0.007 |  |  |  |
| y1 | 0.154, 0.799 | board hole | 0.002 | 0.003 |  | board 0.018 |
| y2 | 0.208, 0.756 | table object Light10 | 0.023 |  |  |  |
| y3 | 0.186, 0.718 | table object Light9 | 0.013 |  |  |  |
| y4 | 0.068, 0.479 | board hole | 0.004 | 0.004 |  |  |
| y5 | 0.068, 0.431 | board hole | 0.003 | 0.004 |  |  |
| y6 | 0.127, 0.34 | board hole | 0.011 | 0.003 |  |  |
| y7 | 0.069, 0.244 | board hole | 0.006 |  |  | board 0.002 |
| y8 | 0.069, 0.197 | board hole | 0.006 | 0.004 |  | board 0.005 |
| v1 | 0.756, 0.798 | board hole | 0.016 | 0.001 |  | board 0.019 |
| v2 | 0.893, 0.757 | board hole | 0.012 | 0.002 | 0.011 | board 0.037, underside 0.174 |
| v3 | 0.698, 0.756 | table object Light7 | 0.01 |  |  |  |
| v4 | 0.72, 0.719 | table object Light8 | 0.007 |  |  |  |
| v5 | 0.892, 0.711 | board hole | 0.003 | 0.001 | 0.011 | board 0.015, underside 0.135 |
| v6 | 0.892, 0.663 | board hole | 0.003 | 0.0 |  |  |
| v7 | 0.891, 0.616 | board hole | 0.005 | 0.002 |  |  |
| v8 | 0.89, 0.582 | board hole | 0.007 | 0.003 |  |  |
| v9 | 0.889, 0.529 | board hole | 0.006 | 0.001 |  |  |
| v10 | 0.889, 0.474 | board hole | 0.007 | 0.004 |  |  |
| v11 | 0.886, 0.433 | board hole | 0.007 | 0.002 |  |  |

## What places each device

| Placement | Read |
| --- | --- |
| `switch.1-batman-b-target.sensor` | table tsw1 |
| `switch.2-batman-a-target.sensor` | table tsw2 |
| `switch.3-batman-t-target.sensor` | table tsw3 |
| `switch.4-batman-m-target.sensor` | table tsw4 |
| `switch.5-batman-a2-target.sensor` | table tsw5 |
| `switch.6-batman-n-target.sensor` | table tsw6 |
| `switch.7-left-top-lane.sensor` | board slot-7 |
| `switch.8-middle-top-lane.sensor` | board slot-8 |
| `switch.9-right-top-lane.sensor` | board slot-9 |
| `switch.11-alfred-target.sensor` | table tsw11 |
| `switch.12-scarecrow-vuk.sensor` | table sw12 |
| `switch.13-center-ramp-entrance.sensor` | table sw13 |
| `switch.14-right-standup-target.sensor` | photo right-standup-target |
| `switch.18-trough-4-left.sensor` | measured switch.18-trough-4-left.sensor |
| `switch.19-trough-3.sensor` | measured switch.19-trough-3.sensor |
| `switch.20-trough-2.sensor` | measured switch.20-trough-2.sensor |
| `switch.21-trough-1-right.sensor` | measured switch.21-trough-1-right.sensor |
| `switch.22-trough-jam.sensor` | measured switch.22-trough-jam.sensor |
| `switch.23-shooter-lane.sensor` | table sw23 |
| `switch.24-left-outlane.sensor` | board slot-24 |
| `switch.25-left-return-lane.sensor` | board slot-25 |
| `switch.26-left-slingshot.sensor.upper` | measured switch.26-left-slingshot.sensor.upper |
| `switch.26-left-slingshot.sensor.lower` | measured switch.26-left-slingshot.sensor.lower |
| `switch.27-right-slingshot.sensor.upper` | measured switch.27-right-slingshot.sensor.upper |
| `switch.27-right-slingshot.sensor.lower` | measured switch.27-right-slingshot.sensor.lower |
| `switch.28-right-return-lane.sensor` | board slot-28 |
| `switch.29-right-outlane.sensor` | board slot-29 |
| `switch.30-left-pop-bumper.sensor` | board opening.pop-left |
| `switch.31-right-pop-bumper.sensor` | board opening.pop-right |
| `switch.32-bottom-pop-bumper.sensor` | board opening.pop-front |
| `switch.33-skill-shot.sensor` | board slot-33 |
| `switch.34-left-loop-spinner.sensor` | photo left-loop-spinner |
| `switch.35-left-loop.sensor` | table sw35 |
| `switch.36-left-joker-target.sensor` | board opening.joker-opening-left |
| `switch.37-center-joker-target.sensor` | board opening.joker-opening-rear |
| `switch.38-pop-bumper-target.sensor` | table tsw38 |
| `switch.39-pop-bumper-spinner.sensor` | photo bumper-spinner |
| `switch.41-right-loop.sensor` | table sw41 |
| `switch.42-scarecrow-vuk-exit.sensor` | table sw42 |
| `switch.44-top-right-eject.sensor` | table sw44 |
| `switch.45-joker-drop-target.sensor` | photo joker-drop-target |
| `switch.46-joker-lockup.sensor` | table sw46 |
| `switch.47-batmobile-crash-target.sensor` | table BallDestroy |
| `switch.48-right-joker-target.sensor` | board opening.joker-opening-right |
| `switch.49-left-standup-target.sensor` | photo left-standup-target |
| `switch.50-joker-position-1-home.sensor` | point joker-opto-50 |
| `switch.51-joker-position-2-middle.sensor` | point joker-opto-51 |
| `switch.52-joker-position-3-away.sensor` | measured switch.52-joker-position-3-away.sensor |
| `switch.53-mini-playfield-top-left.sensor` | table Sw53 |
| `switch.54-mini-playfield-top-right.sensor` | table Sw54 |
| `switch.55-mini-playfield-bottom-left.sensor` | table Sw55 |
| `switch.56-crane-position-6-away.sensor` | crane 56 |
| `switch.57-crane-position-5.sensor` | crane 57 |
| `switch.58-crane-position-4.sensor` | crane 58 |
| `switch.59-crane-position-3.sensor` | crane 59 |
| `switch.60-crane-position-2.sensor` | crane 60 |
| `switch.61-crane-position-1-home.sensor` | crane 61 |
| `switch.63-mini-playfield-bottom-right.sensor` | table Sw63 |
| `switch.64-batmobile-ramp-eject.sensor` | table sw64 |
| `switch.d10-left-flipper-end-of-stroke.sensor` | board opening.flipper-hole-left |
| `switch.d12-right-flipper-end-of-stroke.sensor` | board opening.flipper-hole-right |
| `switch.d16-scarecrow-crane-hit.sensor` | photo crane-front |
| `device.1-trough-up-kicker.effect` | table sw21 |
| `device.2-auto-launch.effect` | measured device.2-auto-launch.effect |
| `device.3-top-right-eject.effect` | table sw44 |
| `device.4-joker-lockup.effect` | board opening.lock-opening |
| `device.5-joker-drop-target-up.effect` | board opening.joker-opening-front |
| `device.6-scarecrow-vuk.effect` | board opening.scarecrow-opening |
| `device.7-joker-drop-target-down.effect` | board opening.joker-opening-front |
| `device.9-left-pop-bumper.effect` | board opening.pop-left |
| `device.10-right-pop-bumper.effect` | board opening.pop-right |
| `device.11-bottom-pop-bumper.effect` | board opening.pop-front |
| `device.12-left-control-gate.effect` | table LGate |
| `device.13-batmobile-ramp-down.effect` | board opening.left-opening-2 |
| `device.14-batmobile-ramp-control-gate.effect` | table RGate |
| `device.15-left-flipper.effect` | board opening.flipper-hole-left |
| `device.16-right-flipper.effect` | board opening.flipper-hole-right |
| `device.17-left-slingshot.effect` | measured device.17-left-slingshot.effect |
| `device.18-right-slingshot.effect` | measured device.18-right-slingshot.effect |
| `device.19-scarecrow-home-flasher.emitter` | board arc-end |
| `device.21-back-panel-flasher.emitter` | photo back-panel-window |
| `device.22-joker-flasher-x3.emitter.left` | board hole-11 |
| `device.22-joker-flasher-x3.emitter.right` | board hole-12 |
| `device.22-joker-flasher-x3.emitter.front` | board joker-round |
| `device.23-scarecrow-flasher.emitter` | table F23 |
| `device.25-pop-bumpers-flasher-x3.emitter.left` | measured device.25-pop-bumpers-flasher-x3.emitter.left |
| `device.25-pop-bumpers-flasher-x3.emitter.rear` | measured device.25-pop-bumpers-flasher-x3.emitter.rear |
| `device.25-pop-bumpers-flasher-x3.emitter.right` | measured device.25-pop-bumpers-flasher-x3.emitter.right |
| `device.26-joker-motor.effect` | point joker-motor |
| `device.27-left-slingshot-flasher.emitter` | photo left-dome |
| `device.28-scarecrow-motor-relay.effect` | point crane-motor |
| `device.29-right-slingshot-flasher.emitter` | photo right-dome |
| `device.30-joker-motor-relay.effect` | point joker-motor |
| `device.31-scarecrow-motor.effect` | point crane-motor |
| `device.32-batmobile-crash-flasher-x2.emitter.rear` | board hole-31 |
| `device.32-batmobile-crash-flasher-x2.emitter.front` | board hole-32 |
| `lamp.3-shoot-again.emitter` | board insert-3 |
| `lamp.4-left-outlane.emitter` | board insert-4 |
| `lamp.5-left-return-lane.emitter` | board insert-5 |
| `lamp.6-joker-played.emitter` | board insert-6 |
| `lamp.7-batmobile-played.emitter` | board insert-7 |
| `lamp.8-scarecrow-played.emitter` | board insert-8 |
| `lamp.9-joker-multiplier.emitter` | board insert-9 |
| `lamp.10-right-return-lane.emitter` | board insert-10 |
| `lamp.11-right-outlane.emitter` | board insert-11 |
| `lamp.12-bruce-wayne.emitter` | board insert-12 |
| `lamp.13-commissioner-gordon.emitter` | board insert-13 |
| `lamp.14-rachel-dawes.emitter` | board insert-14 |
| `lamp.15-the-scarecrow.emitter` | board insert-15 |
| `lamp.16-the-joker.emitter` | board insert-16 |
| `lamp.17-harvey-dent.emitter` | board insert-17 |
| `lamp.18-lucius-fox.emitter` | board insert-18 |
| `lamp.19-alfred-pennyworth.emitter` | board insert-19 |
| `lamp.20-batman-b.emitter` | board insert-20 |
| `lamp.21-batman-a.emitter` | board insert-21 |
| `lamp.22-batman-t.emitter` | board insert-22 |
| `lamp.23-batman-m.emitter` | board insert-23 |
| `lamp.24-batman-a2.emitter` | board insert-24 |
| `lamp.25-batman-n.emitter` | board insert-25 |
| `lamp.26-impostors.emitter` | board insert-26 |
| `lamp.27-extricate-lau.emitter` | board insert-27 |
| `lamp.28-rescue-rachel.emitter` | board insert-28 |
| `lamp.29-locate-the-joker.emitter` | board insert-29 |
| `lamp.31-left-loop-multiplier.emitter` | board insert-31 |
| `lamp.32-crane-position-6-away.emitter` | board insert-32 |
| `lamp.33-bat-missions.emitter` | board insert-33 |
| `lamp.34-mystery.emitter` | board insert-34 |
| `lamp.35-left-loop-arrow.emitter` | board insert-35 |
| `lamp.36-joker-arrow.emitter` | board insert-36 |
| `lamp.37-joker-lock-3.emitter` | board insert-37 |
| `lamp.38-joker-lock-2.emitter` | board insert-38 |
| `lamp.39-left-gordon-target.emitter` | board insert-39 |
| `lamp.40-left-multiplier-target.emitter` | board insert-40 |
| `lamp.41-joker-lock-1.emitter` | board insert-41 |
| `lamp.42-crane-position-5.emitter` | board insert-42 |
| `lamp.43-crane-position-4.emitter` | board insert-43 |
| `lamp.44-crane-position-3.emitter` | board insert-44 |
| `lamp.45-crane-position-2.emitter` | board insert-45 |
| `lamp.47-batmobile-3.emitter` | board insert-47 |
| `lamp.48-batmobile-2.emitter` | board insert-48 |
| `lamp.49-batmobile-1.emitter` | board insert-49 |
| `lamp.50-center-ramp-multiplier.emitter` | board insert-50 |
| `lamp.51-scarecrow-vuk-multiplier.emitter` | board insert-51 |
| `lamp.52-right-loop-multiplier.emitter` | board insert-52 |
| `lamp.53-right-multiplier-target.emitter` | board insert-53 |
| `lamp.54-scarecrow-vuk-arrow.emitter` | board insert-54 |
| `lamp.55-super-jackpot.emitter` | board insert-55 |
| `lamp.56-scarecrow.emitter` | board insert-56 |
| `lamp.57-extra-ball.emitter` | board insert-57 |
| `lamp.58-alfred-target.emitter` | board insert-58 |
| `lamp.59-mini-playfield-bottom-left.emitter` | photo back-panel-lamp-59 |
| `lamp.60-left-pop-bumper.emitter` | board opening.pop-left |
| `lamp.61-right-pop-bumper.emitter` | board opening.pop-right |
| `lamp.62-mini-playfield-top-left.emitter` | photo back-panel-lamp-62 |
| `lamp.63-right-loop-arrow.emitter` | board insert-63 |
| `lamp.64-bat-pod.emitter` | board insert-64 |
| `lamp.65-grappling-hook.emitter` | board insert-65 |
| `lamp.66-machine-gun.emitter` | board insert-66 |
| `lamp.67-cannon.emitter` | board insert-67 |
| `lamp.68-mini-playfield-bottom-right.emitter` | photo back-panel-lamp-68 |
| `lamp.69-scarecrow-skill-shot.emitter` | board insert-69 |
| `lamp.70-batmobile-skill-shot.emitter` | board insert-70 |
| `lamp.71-joker-skill-shot.emitter` | board insert-71 |
| `lamp.72-left-top-lane.emitter` | board insert-72 |
| `lamp.73-middle-top-lane.emitter` | board insert-73 |
| `lamp.74-right-top-lane.emitter` | board insert-74 |
| `lamp.75-mini-playfield-top-right.emitter` | photo back-panel-lamp-75 |
| `lamp.76-bat-symbol.emitter.left` | point bat-symbol-left |
| `lamp.76-bat-symbol.emitter.right` | point bat-symbol-right |
| `lamp.77-pop-bumpers-illumination.emitter` | board insert-77 |
| `lamp.78-batmobile-illumination.emitter` | photo left-drum-reflector |
| `lamp.79-joker-illumination.emitter` | photo right-drum-reflector |
| `lamp.80-scarecrow-illumination.emitter` | photo corner-post-reflector-upper |
| `lamp.86-scarecrow-crane-board-red-led.emitter` | board insert-86 |
| `lamp.87-scarecrow-crane-board-white-led-1.emitter` | board insert-87 |
| `lamp.88-scarecrow-crane-board-white-led-2.emitter` | board insert-88 |

## Projections

The published position of each of these devices stands for something else than the part itself:

- `switch.18-trough-4-left`: The official service-manual grid supplies the physical switch assembly and location; the proven table supplies controller-facing pulse or sustained behavior. The position is the switch drawing's own box beside the trough: a projection, since the trough hangs under the apron and no drawing or photograph shows its contacts; uncertainty about 0.03.
- `switch.19-trough-3`: The official service-manual grid supplies the physical switch assembly and location; the proven table supplies controller-facing pulse or sustained behavior. The position is the switch drawing's own box beside the trough: a projection, since the trough hangs under the apron and no drawing or photograph shows its contacts; uncertainty about 0.03.
- `switch.20-trough-2`: The official service-manual grid supplies the physical switch assembly and location; the proven table supplies controller-facing pulse or sustained behavior. The position is the switch drawing's own box beside the trough: a projection, since the trough hangs under the apron and no drawing or photograph shows its contacts; uncertainty about 0.03.
- `switch.21-trough-1-right`: The official service-manual grid supplies the physical switch assembly and location; the proven table supplies controller-facing pulse or sustained behavior. The switch drawing prints this number twice, once on each side of the trough, for the transmitter and the receiver of the beam. The position is the middle between the two: a projection, with an uncertainty of about 0.03.
- `switch.22-trough-jam`: The official service-manual grid supplies the physical switch assembly and location; the proven table supplies controller-facing pulse or sustained behavior. The switch drawing prints this number twice, once on each side of the trough, for the transmitter and the receiver of the beam. The position is the middle between the two: a projection, with an uncertainty of about 0.03.
- `switch.52-joker-position-3-away`: The official service-manual grid supplies the physical switch assembly and location; the proven table supplies controller-facing pulse or sustained behavior. The opto sits on the idler-disc board 520-5292-00 (PDF page 160), beside the Joker's other disc. The position is the switch drawing's own label: a projection, with an uncertainty of about 0.04.
- `switch.d10-left-flipper-end-of-stroke`: The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.
- `switch.d12-right-flipper-end-of-stroke`: The contact sits on the flipper mechanism; the position is a projection onto the bat's pivot.
- `device.15-left-flipper`: The position is a projection onto the bat's pivot, where the coil acts. The coil drawing shows the coil assembly under the playfield beside it, at about 0.15, 0.84.
- `device.16-right-flipper`: The position is a projection onto the bat's pivot, where the coil acts. The coil drawing shows the coil assembly under the playfield beside it, at about 0.71, 0.81.
- `device.25-pop-bumpers-flasher-x3`: Three flashers under the round lens between the pop bumpers share the output. Both views of the coil drawing print the number three times around the lens, within 0.02 of each other, and no source shows the bulbs. The positions are the labels of the bottom view: a projection, with an uncertainty of about 0.03.
- `device.28-scarecrow-motor-relay`: The coil drawing prints one box for the crane's motor and its relay. The position is a projection onto the motor, on a photograph of the underside.
- `device.30-joker-motor-relay`: The coil drawing prints one box for the Joker's motor and its relay. The position is a projection onto the motor, on a photograph of the underside.

## Promotion decision

author_ready: every used or optional playfield device has a position from the Pro's own table, board, drawings or photographs that a second source checks, or a disclosed projection onto its own assembly; every other device has a controlled not-applicable record.
