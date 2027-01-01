# Baby Pac-Man service bulletins

## April 1983, Bally Midway newsletter, second page of the retained file

Subject: wiring of the flipper E.O.S. switch. "Due to a slight production error, some of the right flipper end-of-stroke switches were mis-wired on the normally open switch. This condition results in the following symptoms: 1. Occasionally the ball will not kick out of the outhole. 2. When the right drop target is down it is possible for the game to re-enter the video maze while the ball is still in motion on the playfield."

Figure 1 gives the right wiring: top lug, cathode side of the diode; bottom lug, 54 wire (white with green trace); middle lug, anode side of the diode and 51 wire (white with red trace).

Subject: typographical error on schematic. "Where the Left Inside Outlane is shown on I5 and ST2, that switch should be labeled FRUITS OUTLANE. Additionally, where the FRUITS OUTLANE is shown on I7 and ST2, that switch should be labeled LEFT INSIDE OUTLANE."

## July 11, 1983: Memory combinations for Vidiot and MPU boards

| MPU module AS-2518-133, U2 | U6 |
| --- | --- |
| E891-01 | E891-02 |
| E891-8 | E891-9 |
| E891-8 | E891-14 |
| E891-8 | E891-15 |

| Vidiot module AS-2518-121, U9 | U10 | U11 | U12 | U29 |
| --- | --- | --- | --- | --- |
| E891-3 | E891-4 | E891-5 | E891-6 | E891-7 |
| E891-10 | E891-11 | E891-5 | E891-6 | E891-12 |
| E891-13 | E891-11 | E891-5 | E891-6 | E891-12 |
| E891-16 | E891-11 | E891-5 | E891-6 | E891-12 |

The jumpers are the same for all combinations of a board. So every program ran on the same hardware. `babypac` has the last MPU pair and the third Vidiot set, `babypaca` the fourth.
