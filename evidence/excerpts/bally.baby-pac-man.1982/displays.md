# Baby Pac-Man monitor

Sources: manual PDF pages 6 and 41 to 44; the cabinet pictures of IPDB 125.

- "All test and bookkeeping information is displayed on the video monitor as is all scoring." (printed page 2)
- W-1282: the plug VJ4 of the Vidiot carries the MONITOR SIGNALS red (pin 11, wire 10), green (pin 5, wire 40), blue (pin 7, wire 20), sync (pin 3, wire 70) and ground (pin 2, wire 80) to the monitor M.
- W-1283: the picture comes from a TMS 9928 video display processor (U16) with 16K of video RAM.
- W-1281: the monitor has its own winding, 120 VAC on W-1284.

The game has no score displays. In the pictures (ipdb-125-image-14.png, ipdb-125-image-3.jpg) the monitor stands upright above the rear end of the playfield behind a printed glass, where other machines have their back box. Above it is the lit sign of the upright cabinet.

PinMAME has one video area, 192 x 256 in the driver and turned by 90 degrees. LibPinMAME reports it as 256 wide and 192 high and delivers 256 rows of 192 pixels: an upright picture, as on the machine ([driver source](driver-source.md)).
