# Viking Figure V and the rebound switch

Factory manual PDF page 22, printed 18: circles are switch-identification numbers; squares are solenoid self-test numbers. The switch 33 circle marks the rebound behind the right bank. This is a coarse location symbol, not a measured contact.

Full retained render is 2550 x 3300 at source-native 300 dpi, SHA256 a30214afc6dffdeb0349c660ef08f25df00d45b940fe3bd955615c44c43e3055.

Manual reads, rounded to about 5 pixels with about 10 pixel reading uncertainty:

| Feature | Pixel x | Pixel y |
| --- | ---: | ---: |
| sw40 | 665 | 660 |
| sw39 | 985 | 660 |
| sw38 | 365 | 1620 |
| sw37 | 1290 | 1620 |
| LeftFlipper | 630 | 2250 |
| RightFlipper | 1030 | 2250 |

Switch 33 circle center: (1240,945). Independent least-squares lines for x and y through these six readings put the circle at (0.781,0.354), with control residuals up to 0.019 horizontally and 0.012 vertically. The [photo register](photo-register.md) measures the switch itself at (0.768,0.365), 0.017 from the circle and within the drawing's own uncertainty. The placement uses the measurement.

The figure prints 07, the panel tilt, on both sides of the apron.
