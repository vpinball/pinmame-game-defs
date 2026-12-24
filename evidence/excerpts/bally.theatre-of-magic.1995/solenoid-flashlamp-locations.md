# Theatre of Magic — Solenoid/Flashlamp Locations (parts list)

Transcribed from `Theatre_of_Magic_OPS.pdf`, PDF pages 120-121, printed pages 2-44/2-45, the
Solenoid/Flashlamp Locations parts list. The retained PDF carries a Paper Capture OCR text layer, but
per project policy every table was verified against a 300 dpi render of the page regardless of the
text layer's presence.

The page is a parts list beside a playfield drawing with numbered circles. The list as printed; `---` is
printed, and a second line under an item number is a further bulb type of the same item:

| Item No. | Coil/Flasher No. | Assy. Number | Description |
| --- | --- | --- | --- |
| 01 | AE-26-1500 | A-19963 | Ball Trough |
| 02 | 20-10179 | A-19778 | Magnet Diverter |
| 03 | A-20099 | A-19939 | Trap Door Up |
| 04 | AE-26-1200 | A-19939 | Subway Popper |
| 05 | 20-10197 | --- | Right Drain Magnet |
| 06 | AE-27-1200 | A-17932 | Center Loop Post |
| 07 | AE-23-800 | B-10686-1 | *Knocker |
| 08 | AE-27-1200 | A-17932 | Top Diverter Post |
| 09 | AE-27-1200 | B-9362-L-3 | Left Sling |
| 10 | AE-27-1200 | B-9362-R-4 | Right Sling |
| 11 | AE-26-1200 | A-9415-2 | Bottom Jet |
| 12 | AE-26-1200 | A-9415-2 | Middle Jet |
| 13 | AE-26-1200 | A-9415-2 | Top Jet |
| 14 | A-20099 | A-19939 | Trap Door Hold |
| 15 | A-14406 | A-17796 | Left Up/Down Gate |
| 16 | A-14406 | A-17796 | Right Up/Down Gate |
| 17 | 14-8018 | A-19782 | Box Clockwise |
| 18 | 14-8018 | A-19782 | Box Counter Clockwise |
| 19 | --- | --- | Not Used |
| 20 | 24-8704 | A-17983 | Return Lane Flasher (2) |
| 21 | AE-27-1200 | A-20003 | Top Kickout |
| 22 | --- | --- | Not Used |
| 23 | 24-8704 | A-17803 | Save Post Flasher |
| 24 | 24-8704 | A-17983 | Trap Door Flasher |
| 24 (second line) | 24-8704 | A-17803 | |
| 25 | 24-8802 | --- | Spirit Ring Flasher |
| 25 (second line) | 24-8704 | A-17983 | |
| 26 | 24-8802 | --- | Saw Flasher |
| 26 (second line) | 24-8704 (2) | A-17903 | |
| 27 | 24-8802 | --- | Jet Flasher |
| 27 (second line) | 24-8704 (2) | A-17803 | |
| 28 | 24-8802 (2) | --- | Box Flasher |
| 28 (second line) | 24-8704 | A-17983 | |
| 33 | 20-10197 | A-19778 | Cube Magnet |
| 34 | AE-27-1200 | A-19934 | Sub Ball Release |
| 35 | 20-10197 | --- | Left Drain Magnet |

`*Not Shown`

General Illumination Circuits:

| Item No. | Description | Bulb No. | |
| --- | --- | --- | --- |
| 01 | String 1 | #555 | G.I. String 1 |
| 02 | String 2 | #555 | G.I. String 2 |
| 03 | String 3 | #44 | G.I. String 3 |
| 04 | String 4 | #44 | G.I. String 4 |
| 05 | String 5 | #44 | G.I. String 5 |

Flipper Coils:

| Coil No. | Color | Assy. No. | Description |
| --- | --- | --- | --- |
| FL-11629 | (blue) | A-15849-R-2 | Lower Right Flipper |
| FL-11629 | (blue) | A-15849-L-2 | Lower Left Flipper |

Bulb key, as printed: `24-6549 = #44 bulb`, `24-8704 = #89 bulb`, `24-8768 = #555 bulb`, `24-8802 = #906 bulb`.

## Bulb counts of solenoid 28

This page and the Solenoid/Flasher Table (`solenoid-flasher-wiring.md`) disagree on the bulb types of the Box
Flasher (28). This page prints two `24-8802` (#906) and one `24-8704` (#89). The table prints one #906 and two #89
under Playfield, and one more #906 under Backbox. Both give three bulbs for the playfield. The
drawing's leaders for 28 end at the dome right of the trunk, at the bare bulb beside it, and in blank space by the
right rail at the rear; the drawing itself does not show what sits there. An owner's photograph (`gi-lit-photographs`)
shows a red dome on the back panel at that corner, which fits this page's two #906. For 25, 26 and 27 the two pages give
the same playfield bulbs.

## Item 23 self-contradiction

Unlike the Solenoid/Flasher Table (which marks item 23 `NOT USED`, with dashes only for the part
number while the voltage/drive connections through Q34/J126-7 remain populated — a wired but
unpopulated position per the "blank voltage AND blank drive connections" test), this Locations page
assigns item 23 a real bulb and assembly: `24-8704` (#89) / `A-17803`, "Save Post Flasher". The
retained known-working script resolves this by implementing `SolCallback(23)` only when a
table-author toggle `CenterPost` is enabled (`CenterPost = 0 'default off`, comment "Magic Post
Flasher (\*\*\*)"), and the same toggle also gates solenoid 36 (`SolCallback(36) = "SolMagicPost"`,
"Magic Post Up/Down (\*\*\*)"). Since the toggle defaults off in the retained table and the
Solenoid/Flasher Table's own printed fitment (dashes) agrees, this definition treats solenoids 23 and
36 as `unused` on the production machine and documents the disagreement in those devices' notes.
