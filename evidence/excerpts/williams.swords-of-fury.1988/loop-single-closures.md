# Swords of Fury - one closure is enough to tell the direction of a loop pass

LibPinMAME harness run on `swrds_l2`, with the library and the initialized NVRAM of the loop-order run. The raw run
(`loop-single-closures/l2-loop-single-closures.json`, SHA-256 `7a1742d527dd9aa8c853a670fe86231ee4187f729f3b3a97f1d251cf4eda7ad4`)
and its scenario (`loop-single-closures/loop-single-closures.scenario.json`, SHA-256
`ccbb12a0f02ed4b4157c8b3d7e154a8fb711220b1f128fa6fa196e6e4b8c9fa9`) stay external, under
`review-artifacts/williams.swords-of-fury.1988/`.

The ball is served and the top loop passed eight times, with lamps 53 (Top Loop Left Advance) and 56 (Top Loop Right Collect) lit.
In the first six passes one switch closes alone for 60 ms. In the last two both close, about 0.1 s apart.

| Pass | Switches closed, in order | Score displays show the word OGRES |
| --- | --- | --- |
| 1 | 61 | no |
| 2 | 62 | yes |
| 3 | 61 | no |
| 4 | 62 | yes |
| 5 | 62 | yes |
| 6 | 61 | no |
| 7 | 62, 61 | yes |
| 8 | 61, 62 | no |

So 62 alone collects the lit right award and 61 alone does not. The ROM waits for no second closure.
