# Class of 1812 (Gottlieb, 1991): how the placements were measured

Sources:

- The retained NZ&TT 1.0 table (SHA-256 `27e1842e63714b2507aa828c1f8751a0324f756259b453ddc8c8d95583cc1500`, bounds 952 x 1974). Its image `1812 PFhole` is a photograph of a stripped board, 1944 x 4029 pixels, that the table
  draws edge to edge. It is the common frame.
- The photographs of `owner-photographs.md`. The seeds name each file with its digest.
- The pictures given to the readers, their readings and the traced outlines: `review-artifacts/gottlieb.class-of-1812.1991/photo-reads-2026-12-25/`, manifest SHA-256 `e89eb7d98e519f3930403e6e5c53b85c9c25547ea2f03fd3f84a701bb694e630`.

No factory drawing of the playfield has been found. The names come from the ROM's service tests and, for the switches and part of the lamps, from the factory schematics in `factory-pages.md`.

## Flat parts

`tools/seeds/gottlieb/class-of-1812-1991-photo-register.json` holds the reads, controls and checks. The boards of topics 3730032 and 7288110 and the underside of advertisement 31625 are three more machines. Each is fitted to the
playfield picture through parts visible in both. Inserts and drilled holes were traced by program. Slots, targets, blades and coils were read by an independent reader on cropped pictures with neutral names. A part is
measured on one page and has to come out within 0.02 on another one; `tools/playfield_register.py` leaves every control near the part out of the fit that checks it.

| Public address | Part measured |
|---|---|
| lamps 0, 3-7, 15-17, 20-23, 25-27, 30-35, 40-45, 50-57, 60-66, 70-77, 80-86, 90-97, 100-107, 110-117 | the insert |
| switches 23-25, 33-35, 43, 45, 55 | the slot of the rollover |
| switches 16, 26, 36, 46, 17, 27, 37, 47 | the top edge of the drop target's plate |
| switches 20, 30, 40, 22, 32, 42; 21, 31, 41 | the face of the round target; the plate of the spot target |
| switches 13, 14; solenoids 4, 5 | the slot of the kicker arm |
| switch 15 | the hole for the wire of the spinner's switch |
| switches 52, 53; solenoids 6, 7 | the kicker's hole |
| switch 54 | the blade in the front end of the ball trough's slot |
| solenoids 8, 9 | the middle one of the round targets above the reset coil of the bank |
| solenoid 10 | the hole of the gate's shaft |
| solenoids 28, 29 | the body of the coil |
| solenoid 31 | 21 drilled holes with a socket |

The table picks the insert for each lamp number, and its light lies on it. The controls of the two photographs do not reach the three general-illumination holes behind the top lanes, the shooter lane's slot and the ball release: those five
places are extrapolated on both photographs, and the report gives the distance between them.

## Raised parts

`tools/seeds/gottlieb/class-of-1812-1991-photo-cameras.json` holds the cameras of two machines, 139403 (photographs B and C) and 208996 (D, F and G). A second reader read every raised part again without the first readings. Both machines have to keep
a part within 0.02 of the table's place for every lens that the controls allow and for the reader's error. The pop bumpers and the left bulb on the left ramp's sign pass. The other three sign bulbs, the five flasher domes and the Bat-O-Meter do not.

## Not shown

The parts on the rear shelf (heart, teeth), the two ramp switches and the bulb behind the TO CRYPT sign show on no usable photograph. The trough switch 44 is measured on one board only.
