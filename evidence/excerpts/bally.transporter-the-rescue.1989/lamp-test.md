# All Lamps test

Manual PDF 38, printed 1-35, section LAMP TESTS, first test. Method: read on the rendered page.

> **1. All Lamps**
>
> (From Sound Test) To initiate the first Lamps Test, press ADVANCE. Observe that the Player 1 and 2 displays show the message, ALL LAMPS, and that the Player 3 display shows 03 (All LampsTest identifier) and that all feature lamps (playfield and backbox) blink on and off. (Note, however, that the General Illumination lamps remain lighted steadily.) To locate the wiring associated with a particular feature lamp, refer to the Lamp-Matrix Table. CPU Board connections at jacks 1J6 (columns) and 1J7 (rows) are also listed in the table.

What two retained runs of the ROM (`tsptr_l3`) publish while this test is on the displays:

| Run | ALL LAMPS shown from | SINGLE LAMPS shown from | Solenoid outputs that change between 18.45 s and 27.8 s | Outputs 9 and 22 in that time |
| --- | --- | --- | --- | --- |
| coil-repeat | 24.34 s | 26.0 s | none | both released |
| lamps | 24.34 s | 26.0 s | none | both released |

In the coil-repeat run output 22 is energized only at its own step of the coil test, output 9 only at power-on and at its own step. The manual says that the General Illumination lamps stay lit during the All Lamps test, so both relays leave their lamps lit while they are released and turn them off when energized.
