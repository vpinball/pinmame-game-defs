# Back to the Future (Data East 1990): flipper keys through the VPinMAME script library

Sources: the table script `script.vbs` (SHA-256 `33819082569953cec4239379cbd2e565086df737f1591004a88ccfee69a0c784`) and the script library that it loads, `de.vbs` (SHA-256 `8858b4509a600f77a8a5844f138ed1c71f19b023550660efd62e308588e84d04`) and `core.vbs` (SHA-256 `a228644ec9714e32c5c6764254b151dc3ec9df2c438dd5a7ce9e9f324cc56f69`). Read from the files.

Script line 168 loads the library: `LoadVPM "01560000", "DE.VBS", 3.26`. Lines 330 and 345 hand the keys to it (`vpmKeyDown`, `KeyUpHandler`).

`de.vbs` lines 33-36: `swLRFlip = 82`, `swLLFlip = 84`, `swURFlip = 86`, `swULFlip = 88`. Its `vpmKeyDown` (line 62) and `vpmKeyUp` (line 94) set and clear 84 with the left flipper key and 82 with the right one:

```vbscript
				.Switch(swLLFlip) = True : vpmKeyDown = False : vpmFlips.FlipL True
```

They write 88 and 86 only from staged flipper keys, and only while the table has a solenoid number for the upper flippers.

`core.vbs` lines 2862-2865: `sLRFlipper = 46`, `sLLFlipper = 48`. Script lines 1966-1967 move the flippers from these two callbacks.

The script itself never writes 15 or 16. PinMAME copies 84 and 82 to them at every update.
