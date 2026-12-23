# Script bindings in the two retained tables

`archive-2020`: "Count Down" by JPSalas, script SHA-256
`7502b66aadae5c4609c3fb582f5aa25ccb34cd87c42819daa2f55bc08511cb52` (its header: "VPX - version by JPSalas
2018, version 1.0.0"). `vpw-1.0.0`: VPW's table, script SHA-256
`039bd641c4e130633fc49c1b27ef54fb5955ad86e9f6e1b7f05e0d5f576e7392`; its change log starts "v1 - version by
JPSalas 2024", so the two scripts share ancestry and are not independent.

Both run `cGameName = "countdwn"`, load `gts1.vbs` and set `HandleMechanics = 0`.

| Public address | JPSalas | VPW |
| --- | --- | --- |
| switch 4 | `vpmNudge.TiltSwitch = 4` | same |
| switches 10, 11, 13, 14 | wire rollover `swNN` sets the switch on Hit and clears it on UnHit | same |
| switches 40, 50, 43, 44 | trigger `swNN`, same pattern | same |
| switch 41 | `bsSaucer.InitSaucer sw41, 41, 172, 8`; the switch stays set while the ball sits in the hole | set in the kicker's Hit, cleared by solenoid 6 |
| switch 51 | `Bumper1` pulses it | same |
| switch 53 | the ten walls `sw53a` to `sw53j` pulse it | same, plus variants of i and j |
| switch 66 | `bsTrough.InitSw 0, 66`, one ball; set while the ball waits in the outhole | set by `Drain_Hit` and at start-up, cleared by solenoid 1 |
| switches 20, 21, 23, 24 | `dtbank1` | `DT20` to `DT24` |
| switches 30, 31, 33, 34 | `dtbank2` | `DT30` to `DT34` |
| switches 60, 61, 63, 64 | `dtbank3` | `DT60` to `DT64` |
| switches 70, 71, 73, 74 | `dtbank4` | `DT70` to `DT74` |
| solenoid 1 | `bsTrough.SolOut` | `SolBallRelease` |
| solenoid 2 | knocker sound | same |
| solenoids 3, 4, 5 | 10, 100 and 1000 point sounds | same |
| solenoid 6 | `bsSaucer.SolOut` | `SolSaucerRelease` |
| solenoid 7 | `dtbank2.SolDropUp`, comment "Green droptargets" | `ResetDropsGreen` |
| solenoid 8 | `dtbank1.SolDropUp`, comment "Red droptargets" | `ResetDropsRed` |
| solenoid 17 | `vpmNudge.SolGameOn` | same |
| `sLLFlipper`, `sLRFlipper` | the left pair and the right pair of flippers | lower flippers; the upper pair is on `sULFlipper` and `sURFlipper` |
| lamp 17 | a rising edge calls `dtbank3.DropSol_On`, comment "Yellow droptargets" | resets the yellow bank at every lamp change while the lamp is on: the remembered state `O1` is never updated |
| lamp 18 | a rising edge calls `dtbank4.DropSol_On`, comment "Blue droptargets" | the same for the blue bank, with `Q1` |
| lamps 5-16, 19-33, 35, 36 | light `liN` | light `LN`, bound through its timer interval by `vpmMapLights AllLamps` |
| lamp 1 | the backdrop lights Match (`lix1`) and Game Over (`lix2`) take the opposite of `li1` | backglass images |
| lamps 2, 3 | backdrop lights Tilt and High Game to Date | backglass images |
| lamp 4 | playfield light `li4` and two backdrop lights | playfield light and backglass |

`vpmMapLights` and the callback numbers of the four flippers come from `core.vbs` (VBS 3.61). VPW's table also
holds a `Lamp N, liN` helper, which it does not call.

The drop targets hold their switch on from the hit until the bank is raised.

The tables place the red bank in opposite orders: `sw20`, `sw21`, `sw23`, `sw24` run front to rear in
JPSalas's (y 1131, 1078, 1025, 973) and rear to front in VPW's (y 964, 1015, 1074, 1127). The other three
banks have the same order in both.

## Option form (`editDips`)

Headed "System 1 (3 tones) - DIP switches", "Added by Inkochnito"; both tables carry the same form, and its
comment lists Count Down among the 3-tone games.

| Switch | Entry | Off | On |
| --- | --- | --- | --- |
| 9 | Balls per game | 5 balls | 3 balls |
| 10 | Match feature | off | on |
| 11 | Game mode | extra ball | replay |
| 12 | Tilt effect | game over | ball in play only |
| 13 | Credits displayed | off | on |
| 14 | Play credit button tune | off | on |
| 17 & 18 | Maximum credits | both off 5; 18 only 8; 17 only 10; both on 15 | |
| 19 | Coin chute control | seperate [sic] | same |
| 20 | Play tones when scoring | off | on |
| 21 | High game to date displayed | off | on |
| 22 | High game to date awards | no award | 3 replays |
| 23 | Play coin switch tune | off | on |

## Rules text stored with the JPSalas table

"IN 3 BALL MODE COMPLETING A GROUP OF DROP TARGETS RESETS THAT GROUP FOR INCREASED VALUE AND SCORES 5000
POINTS. COMPLETING ANY GROUP LIGHTS 'EXTRA BALL' ROLLOVER. COMPLETING ANY TWO GROUPS LIGHTS 'SPECIAL'
ROLLOVER." In 5-ball mode the two lamps take two and three groups.
