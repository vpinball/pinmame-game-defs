# Joker Poker 1.1: bindings of the pinned corpus script

Source: `Joker Poker (Gottlieb 1978) 1.1.vbs` of sverrewl/vpxtable_scripts at revision
`0c036bb61b4b4e8c778c37559f6795df8cd1521e`, SHA-256
`a4bf078fa9428dc00909a03271b6db9d05abc6ba9cd780e494ac0f22fb146fb9`. Line numbers are those of that file. Transcribed
by a curator on 2026-12-23. `vpx-runtime.md` holds the same bindings of the script inside the retained table.

| Lines | Binding |
| --- | --- |
| 9, 12 | `cGameName="jokrpokr"`, UseSolenoids=1, UseLamps=1, UseGI=0; loads GTS1.VBS |
| 51-52 | solenoid 1 `bsTrough.SolOut`, 2 `SolKnocker` |
| 55-63 | solenoids 3, 4 and 5: the sounds `10`, `100` and `1000` if `ChimeSound = 1`, otherwise `10_pf`, `100_pf` and `1000_pf` |
| 65-67 | solenoid 6 `dtjj.SolDropUp`, 7 `dtqq.SolDropUp`, 8 `dtaa.SolDropUp` |
| 68 | solenoid 17 `vpmNudge.SolGameOn` |
| 70, 94-105 | `sLRFlipper` (46): RightFlipper and RightFlipper1 turn together |
| 71, 75-86 | `sLLFlipper` (48): LeftFlipper turns |
| 205-206 | `bsTrough.initnotrough ballrelease, 66, 90, 10`: the outhole on switch 66, the ball leaves at `ballrelease` |
| 211 | `dtjj`: sw21, sw22, sw23 on switches 21, 22, 23 |
| 215 | `dtqq`: sw31, sw32, sw33 on switches 31, 32, 33 |
| 219 | `dtkk`: sw41, sw42, sw43, sw44 on switches 41, 42, 43, 44 |
| 223 | `dtaa`: sw50 to sw54 on switches 50 to 54 |
| 296 | `Drain_Hit` puts the ball into `bsTrough`, which holds switch 66 closed |
| 300-301 | Bumper1 and Bumper2 pulse switch 10 |
| 304-320 | lanes: 11 (sw11, sw11b), 12 (sw12, sw12b, sw12d), 13 (sw13, sw13b), 30 (sw30), on at Hit and off at UnHit |
| 323-332 | sw40a to sw40j pulse switch 40 |
| 384 | sw20 pulses switch 20 |
| 391-398 | `LampCallback=UpdateMultipleLamps`, which reads `Controller.Lamp(17)` and calls `dtkk.DropSol_On` when it comes on |
| 401-421 | lamps 4, 8-16 and 18-28, each to the light of its number |
| 514 | the kicking rubber pulses switch 40 |
