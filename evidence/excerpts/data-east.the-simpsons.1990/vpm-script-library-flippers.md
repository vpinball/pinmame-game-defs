# The Simpsons (Data East 1990): flipper keys through the VPinMAME script library

Sources: the table script `script.vbs` (SHA-256 `3cf05b3db2ce7c5470032cb28f7382750796f61aaa3ce425794011c39c3940c5`) and the script library that it loads, `de.vbs` (SHA-256 `8858b4509a600f77a8a5844f138ed1c71f19b023550660efd62e308588e84d04`) and `core.vbs` (SHA-256 `a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69`). Read from the files.

Script line 11 loads the library: `LoadVPM "01000200", "DE.VBS", 3.36`. Lines 156 and 164 hand every key to it first (`KeyDownHandler`, `KeyUpHandler`).

`de.vbs` lines 33-36: `swLRFlip = 82`, `swLLFlip = 84`, `swURFlip = 86`, `swULFlip = 88`. Its `vpmKeyDown` (line 62) and `vpmKeyUp` (line 94) set and clear 84 with the left flipper key and 82 with the right one:

```vbscript
				.Switch(swLLFlip) = True : vpmKeyDown = False : vpmFlips.FlipL True
```

They write 88 and 86 only from staged flipper keys, and only while the table has a solenoid number for the upper flippers.

`core.vbs` lines 2862-2865: `sLRFlipper = 46`, `sLLFlipper = 48`. Script lines 51-52 move the flippers from these two callbacks.

Script lines 158-159 and 166-167 also write 15 and 16, and the wrong way round: `False` when the key goes down and `True` when it comes up. PinMAME overwrites both addresses with 84 and 82 at every update, so that the lines have no effect.
