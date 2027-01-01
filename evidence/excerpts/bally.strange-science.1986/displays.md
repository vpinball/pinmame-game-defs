# Strange Science displays

Sources: operating manual PDF page 43 (dual display module A084-91851-F000, M051-00365-F034), parts manual PDF pages 12 and 13, the pinned driver source, and the runs.

- Each module is a "9 SEGMENT 14 DIGIT DISPLAY": seven digits LEFT DISPLAY and seven digits RIGHT DISPLAY on one glass.
- The back cabinet has two of them (B084-91851-E000, 2 REQ'D.), side by side at the bottom of the back box behind the backglass.
- PinMAME publishes one row of 28 characters in five pieces:

| index | first digit | digits | place |
| --- | --- | --- | --- |
| 0 | 9 | 7 | left module, characters 1-7 |
| 1 | 2 | 7 | left module, characters 8-14 |
| 2 | 28 | 7 | right module, characters 1-7 |
| 3 | 35 | 1 | right module, character 8 |
| 4 | 22 | 6 | right module, characters 9-14 |

The names of the switch test read correctly across these pieces in this order, for instance RETURN LANES. The font has one shape for 0 and O and one for 5 and S.
