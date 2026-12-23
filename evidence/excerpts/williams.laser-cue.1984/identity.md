# Laser Cue (Williams, 1984) — Identity

## IPDB machine 1414 (`ipdb-1414.html`, Wayback capture 20240911044329)

- Title: Laser Cue; IPD No. 1414; February, 1984; 4 players
- Manufacturer: Williams Electronics, Incorporated (1967-1985)
- Model Number: 520
- MPU: Williams System 7
- Type: Solid State Electronic (SS)
- Production: 2,800 units (confirmed)
- Theme: Billiards - Outer Space - Fantasy
- Notable Features: Flippers (4), Pop bumpers (3), Slingshot (1), Standup targets (10), 5-bank drop targets (1), Spinning target (1).
- Design by: Edward Tomaszewski; Art by: Pam Erickson
- Notes: Originally named 'World Hockey'. Reportedly, a prototype version of this game had all playfield inserts marked as playing cards instead of billiard balls and the accompanying game manual referred to these cards.
- Notes on the flyer: "For the first time ever, a minimum of 25 seconds is guaranteed for extra ball play! Any ball drained during the first 25 seconds is automatically returned to the shooter!" IPDB adds that this applies only to extra balls and that the operator can set 15 to 40 seconds.
- Documents: Game ROM L-2 (58 KB ZIP), English Manual (1009 KB PDF).

## OPDB snapshot (`latest-opdb.json`)

- Group `GRvJV`: Laser Cue.
- Machine `GRvJV-MJ4bR`: Laser Cue, Williams, manufactureDate `1984-02-01`, IPDB `1414`, 4 players, alphanumeric.

## Pinned PinMAME source (`src/wpc/s7games.c` at `46e1a01a`)

```c
/*---------------------------
/ Laser Cue - Sys.7 (Game #520)
/--------------------------*/
INITGAMEFULL(lsrcu,s7_dispS7,0,43,0, 41,19,18,17,0,0)
S7_ROMSTART8088(lsrcu,l2, "ic14.716",   CRC(39fc350d) SHA1(46e95f4016907c21c69472e6ef4a68a9adc3be77),
                          "ic17.532",   CRC(bb571a17) SHA1(fb0b7f247673dae0744d4188e1a03749a2237165),
                          "ic20.716",   CRC(dfb4b75a) SHA1(bcf017b01236f755cee419e398bbd8955ae3576a),
                          "ic26.716",   CRC(db4a09e7) SHA1(5ea454c852303e12cc606c2c1e403b72e0a99f25))
S67S_SOUNDROMS8(          "sound12.716",CRC(1888c635) SHA1(5dcdaee437a69c6027c24310f0cd2cae4e89fa05))
S7_ROMEND
#define input_ports_lsrcu input_ports_s7
CORE_GAMEDEF(lsrcu,l2,"Laser Cue (L-2)",1983,"Williams",s7_mS7S,0)

S7_ROMSTART8088(lsrcu,l3, "ic14-l3.716",CRC(6b0c8368) SHA1(ee98108696996d24e0d059b6fd5343aeee77e583),
                          "ic17.532",   CRC(bb571a17) SHA1(fb0b7f247673dae0744d4188e1a03749a2237165),
                          "ic20.716",   CRC(dfb4b75a) SHA1(bcf017b01236f755cee419e398bbd8955ae3576a),
                          "ic26.716",   CRC(db4a09e7) SHA1(5ea454c852303e12cc606c2c1e403b72e0a99f25))
S67S_SOUNDROMS8(          "sound12.716",CRC(1888c635) SHA1(5dcdaee437a69c6027c24310f0cd2cae4e89fa05))
S7_ROMEND
CORE_CLONEDEF(lsrcu,l3,l2,"Laser Cue (L-3)",2016,"Timmo (Neverending bell fix)",s7_mS7S,0)
```

## Retained Williams document

- Instruction Manual `16-520-103`, LASER CUE, March 16, 1984 (12 PDF pages). It contains no schematics and no playfield location drawings.
