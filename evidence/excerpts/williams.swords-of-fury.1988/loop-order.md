# Swords of Fury - which way the two loop switches face

LibPinMAME harness run on `swrds_l2`, library SHA-256 `dfcd9f9407dcb4e107d6ea066ceaccdb07333b552cd30fc1bfc491a385a4dead`. The raw run
(`runtime-research/runs/l2-loop-order.json`, SHA-256 `cf1c24f415c65e9d77f51ba89a121c2b96fd59e8b20d61ff364b53919fedbb83`) and its scenario
(`runtime-research/scenarios/loop-order.json`, SHA-256 `3bb53cb229c202eded8f811dce1bb17685cdb32080f52c3eaeca77027dbb3e05`) stay external.

After the ball is served, the top loop is passed seven times by pulsing 61 and 62 a quarter of a second apart. All the while lamps
53 (Top Loop Left Advance) and 56 (Top Loop Right Collect) are lit; 54 and 55 are not.

| Pass | First switch | Second switch | Score displays show the word OGRES |
| --- | --- | --- | --- |
| 1 | 61 | 62 | no |
| 2 | 61 | 62 | no |
| 3 | 62 | 61 | yes |
| 4 | 62 | 61 | yes |
| 5 | 62 | 61 | yes |
| 6 | 61 | 62 | no |
| 7 | 61 | 62 | no |

Only a pass that meets 62 first collects, and only the right COLLECT lamp is lit. So 62 is the switch that a ball coming from the
right closes first, and 61 that of a ball from the left, as the manual's matrix names them. `loop-single-closures.md` shows that the
first closure alone decides.
