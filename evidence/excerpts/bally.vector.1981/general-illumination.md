# Vector general illumination

Sources: manual PDF page 43 (W-1186-17c, power module), page 44 (W-1192-34c, playfield), page 46 (W-1187-34c, back box), page 48 (W-1207-13c, charts), page 49 (W-1253 revision b, G.I. flasher), page 50 (W-1261 revision b, triac lamp flasher); the photographs named in [the register](photo-register.md).

Wire colour code printed on page 46: 1 red, 2 blue, 3 yellow, 4 green, 5 white, 6 brown, 7 orange, 8 black, 9 gray, 0 no trace. The first digit is the body, the second the trace.

## Strings

| string | feed | return | switched by | bulbs |
| --- | --- | --- | --- | --- |
| lower panel | A2J1-4 (10) | A2J1-3 (50) | lamp output 33, through the G.I. flasher in the back box and the triac on the power module | 7 |
| top panel | A2J1-1 (70) | A2J1-6 (40) | lamp output 49, through the lamp flasher A19 under the playfield (bulbs on 83), and, as page 43 draws it, through the triac of the lower panel too | 7 |
| back box insert | A2J4-8 (10), A2J4-9 (70) | A2J4-1 (50), A2J4-4 (40) | nothing | 18 |
| centre ring of the back box insert | 10 | 83 | lamp output 1, through the lamp flasher in the back box | 8 |
| coin door | A2J2-6 (38) | A2J2-3 (41) | nothing | 3 |

The manual prints bulb counts for the back box only (page 48). The cabinet sheet draws three lamps at the door.

Plug J1 of the lamp flasher under the playfield (page 44):

| pin | wire | to |
| --- | --- | --- |
| 1 | 40 | A2J1-6 |
| 2 | 20 | A2J1-5 |
| 3 | 10 | A5J3-1 |
| 4 | (none) | [blank] |
| 5 | (none) | KEY |
| 6 | 83 | G.I. LAMPS (TOP PANEL) |

## The triac of the G.I. flasher

Page 43 draws it between the transformer's returns and the playfield plug J1 only. Page 46 draws the same triac, "MOUNTED ON POWER MODULE", in the return of the back box lamps, with the wires 40 and 50 named A2J1-6 and A2J1-3. But its own table of the plug A1J2 and the 24-pin plug take the back box returns from A2J4-1 and A2J4-4, which page 43 draws straight from the transformer. So the back box string is taken as not switched.

Page 43 joins both playfield returns, J1-3 (50) and J1-6 (40), behind this triac. Then the top panel could only light while output 33 is on. Two things speak against that. Paragraph I of the [rules](rules.md) has "upper panel G.I. flash" when a ball can be captured. The ROM turns output 33 off at that moment and flashes output 49 alone; it turns 33 on again when the ball is captured ([runs](../../runtime/by35/vector-1981-harness.json)). The retained script binds 33 to the lower and 49 to the upper lights, each on its own. So the top panel is taken as switched by 49 alone.

Both flasher boards (pages 49 and 50) couple the lamp driver's output through an opto coupler MOC 3011 to the triac, so the string is lit while the output is on.

## Sockets on the playfield

The photographs of the wired underside (new-board-wired-underside, original-underside-rear, original-underside-upper, original-underside-lower) show fourteen sockets that hang on these strings and on no lamp output:

- Lower panel, red and white wires: four at the left slingshot and the left front, two at the right slingshot, and one in the large hole at the curve of the shooter lane.
- Top panel, orange and black-yellow wires: one in each rear corner, one under each end of the X-Y-Z target bank, two in the triangle left of the upper saucers, and one between the upper and the middle saucer.

Their places are in [the register](photo-register.md).
