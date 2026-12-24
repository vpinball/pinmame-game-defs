# Sorcerer - the lamps behind the Sorcerer's eyes in play, and the insert panel, 2026-12-24

Used for two counts the manual leaves open or draws differently: which output switches the three small lamps beside the
eye flashers, and how many flash lamps solenoid 5 has.

The frames, the brightness table and the photograph stay external, under the working root's
`review-artifacts/williams.sorcerer.1985/eye-lamp-footage-and-insert-panel/`, pinned by that folder's canonical manifest
(`manifest.json`, SHA-256 `86b29ff53c2cbca47e0728ce1a17ddb5afe446c5a912b9842e175dc8a8db6e9b`). `footage.txt` there states how the
frames were read and `urls.tsv` where each file comes from. Copyright stays with the makers; rights and license are
`NOASSERTION`.

## The eyes in play

Video "Sorcerer Pinball Walkthrough", `https://www.youtube.com/watch?v=Lpk7lGMvYik`, channel kyle5574, January 5th 2015. The
member of that name counted this eye panel's bulbs in post 1730938 of June 2014, "3x 47/44 and 2x 63. The 47s blink", and
says in the video at 27:50 that the flash bulbs behind the eyes must be 63s.

From 42.0 to 53.0 s the camera stands still and shows the eyes, the jet bumpers and the lamps around them.
`brightness.csv` has the mean luma of each region (0-255) for every thirtieth of a second:

| Seconds | Playfield G.I. | Left eye | Right eye | Jet bumpers | Playfield front |
| --- | --- | --- | --- | --- | --- |
| 42.07-42.97 | on | 69-70 | 62-63 | 177-179 | 51 |
| 43.10-44.03 | off | 19-25 | 12-17 | 73-90 | 44-58 |
| 47.00-49.13 | off | 23-28 | 16-27 | 85-101 | 54-64 |
| 50.60-51.57 | on | 70-76 | 61-67 | 178-187 | 50-57 |
| 52.67-53.00 | on | 67-68 | 60 | 177-178 | 49-50 |

- With the illumination on and no flash, both eyes glow a steady orange with the iris visible. The same steady glow is in
  the closer view at 27 to 32 s, in each of the four frames kept.
- When the illumination goes off at 43.03 s, that glow fades within the same tenth of a second, and it stays out for as long
  as the illumination does. It returns with it at 50.2 and 52.6 s and goes with it at 51.6 s. The front of the playfield
  goes from 51 to 44 and then up to 58 while the eyes stay at a third of their light, so this is not the camera's exposure.
- Between 44.07 and 46.9 s, with the illumination still off, the eyes flash white and pink in short bursts, up to 179. Those
  are the #63 pair on solenoid 8.

So the steady lamps are on the general illumination, which solenoid 11 switches, and not on solenoid 8: they are dark at
43.5 s and at 47.2 s, when neither lights them, and they glow for seconds when nothing flashes. In the gameplay runs the ROM
drives 8 only in bursts. The power wiring agrees: the game's one 6.3 V supply, which #44 and #47 bulbs need, is all behind the
contact of solenoid 11's relay (excerpt `power-wiring`).

The two eyes show the lamps at the left and the right. The middle lamp cannot be told apart in the video; it is the same
bulb on the same bracket, the owner's "The 47s blink" covers all three, and the two wires seen at it are yellow and white or
tan, like the illumination's YEL and WHT-YEL (excerpt `playfield-photographs`).

## The insert panel

`insert-panel.jpg` (SHA-256 `d6d0728635217e886ab7f36e3b2fe484cdebd3c0622cd6dd9080920e5ac6803d`): Pinside post 6819108, March 9th
2022, rockwell, "Still need to put the bulbs in the display panel". The panel behind the backglass from the front, with its
factory label STD.657 and an inspection sticker. The displays are replacements.

- Small lamp sockets with a metal rim stand in small holes all over it.
- Two larger openings lie side by side at the right, with a dark metal part behind each. No other opening looks like them.
- A smaller plain hole at the right edge and two plain holes at the left edge, half under display connectors, show a bare
  light surface behind them and no socket. The cable slots of the displays are the only other openings.

One pair of large openings fits the owners' posts: one flasher board in this panel for the Demon's eyes, two #63 lamps on
Q39. The drawing's four lamps (excerpt `insert-panel-wiring`) would need four.
