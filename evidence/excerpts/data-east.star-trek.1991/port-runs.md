# Public 40-44 in seven runs

Each run started from an empty CMOS state with three balls in the trough. The scenario put a coin on every chute, one of them twice, and pressed the credit button; one control run pressed the button without a coin. All events of 37-44 were recorded. Library SHA-256 `8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5`, PinMAME revision `46e1a01a0f73dc5ce163d98db1ae435883ecc450`.

| ROM set | Coins | Game started | 40-44 on | 40-44 off | Scenario | Run SHA-256 |
| --- | --- | --- | ---: | ---: | --- | --- |
| trek_11a | four | yes | 0.094 s | 0.110 s | `star-trek-11a-coins.json` | `ce50195477b849db0d643fd9e55efa3c1c0e8dcc86c7deae2770a1c5b792a7d9` |
| trek_110 | four | yes | 0.094 s | 0.109 s | `star-trek-110-coins.json` | `dee59e6ebe1f324b2848fa805368dd9dd2f2d52fcc1a89961149539bb97db8af` |
| trek_117 | four | yes | 0.094 s | 0.109 s | `star-trek-117-coins.json` | `318cb63da223ad2f3def4ddacb5b882409cdf123b22ed3407a99c6261a0295ae` |
| trek_120 | four | yes | 0.094 s | 0.109 s | `star-trek-120-coins.json` | `2fd724554b95edfa014404cc68f0c07215892ecec3e516824f695508e8d508da` |
| trek_200 | four | yes | 0.094 s | 0.109 s | `star-trek-200-coins.json` | `e361bcd6cc71460f6ee5433ea61d989a7f198918ac69e87153a69b370a481e88` |
| trek_201 | four | yes | 0.094 s | 0.110 s | `star-trek-201-coins.json` | `347525f88800df10a505ec456691a640be5d6e93de98a10e0c13c6789b5a9162` |
| trek_201 | none | no | 0.094 s | 0.109 s | `star-trek-201-no-coin.json` | `340ebca3ffba4812a99eb1d73fb697a01747d33fdaf025e0ca38816155615ff4` |

In every run 37-44 and the copies 51-53 come on together, and 40-44 go off again 15 ms later, before the first switch is touched. They never move again, neither on a coin nor at the game start. So this is the pulse that the emulator's inversion of the port produces while the firmware sets the port up. The chaser board has no input for these five lines, see [the chase firmware and board evidence](chase-rom.md).

The runs and their manifest lie under `external:pinmame-review-artifacts/data-east-star-trek-1991/session-20261226/`. Sets 300 and 301 were not run; their port writes are part of the static comparison.
