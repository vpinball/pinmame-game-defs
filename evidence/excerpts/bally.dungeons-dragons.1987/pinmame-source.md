# Dungeons & Dragons - PinMAME driver

`src/wpc/by6803games.c` at `46e1a01a0f73dc5ce163d98db1ae435883ecc450`.

```c
/* 4 x 7 digit 9 Segment Display */
static core_tLCDLayout dispBy104[] = {
  {0, 0, 9,7,CORE_SEG98}, {0,16, 2,7,CORE_SEG98},
  {0,32,28,7,CORE_SEG98}, {0,48,35,1,CORE_SEG10}, {0,50,22,6,CORE_SEG98}, {0}
};

/ Dungeons & Dragons (6803-0H06: 10/87)
INITGAME6803(dungdrag,GEN_BY6803,dispBy104,FLIP_SW(FLIP_L),4,SNDBRD_BYSD, BY6803_DISPALPHA)
CORE_GAMEDEFNV(dungdrag,"Dungeons & Dragons",1987,"Bally",by_mBY6803_SDS,0)

// Games below don't use a keypad anymore
```

`dungdrag` is the only driver; nothing clones it. `FLIP_SW(FLIP_L)` names no matrix positions, unlike `FLIP6803` (`FLIP_SWNO(5,7)`) of the later games, so PinMAME leaves public 5 and 7 to the host and takes the flipper buttons from 84 and 82.

`src/wpc/by35snd.c`, the Sounds Deluxe board: `sd_diag(int button)` drives interrupt 3 of the sound CPU, which is what the sound diagnostic at public -6 reaches.
