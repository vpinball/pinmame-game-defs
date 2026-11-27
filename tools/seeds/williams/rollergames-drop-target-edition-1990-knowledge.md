# Rollergames (Drop Target Edition) (Williams, 1990)

Coverage: **partial: identity, the driver and the System 11C platform only. No input, output, display or mechanism inventory is recorded yet.**

This record holds `rollr_d2`, PinMAME's Rollergames (AD-2 Prototype), the Williams AD-2 "American Drops" program. It was split from the production record `williams.rollergames.1990` because AD-2 is the program for a playfield the production machine does not have. `tools/curate_rollergames.py` writes and checks both records.

## Why the drop-target edition is its own record

- IPDB 2006 pictures a prototype, serial number 576X360003, with five drop targets instead of the five standup targets. IPDB reports that a few production games were built with these drop targets before standups replaced them for the rest of the run. Its Files Section holds the original ROMs for the drop targets from Williams as `Rollergames_AD2_AMERICAN_DROPS_2.zip`, "AD2, for American Drops".
- The Williams addendum removes the C-13457 5 Bank Drop Target Assembly, five posts, rollover A-13508 and two rubber rings from the playfield. It replaces them with five B-11696-1 standup target assemblies, one post and rollover A-12688.
- The Williams Parts & Service memo of 23 May 1990 says switch 15 served the pre-production games that had drop targets. It says the drop targets were replaced with standup targets on switches 25-29, and that switch 15 was deleted.
- The operations manual predates the addendum. Its switch matrix, lamp matrix and location lists name switches and lamps 25-29 as the five-bank drop target (`5-Bank Dr Tgt`), and its Unique Parts List still lists C-13457. Its Solenoid Table names no reset coil for that bank: 03A and 05A print Not Used.
- The production record describes the standup machine. Its VPX table and service-test evidence come from the revised playfield: LA-2's Switch Levels names 25-29 SKATE 'S' to SKATE 'E'. Nothing retained shows how the drop bank is reset, what switch 15 sensed, or how AD-2 scores the bank.

The excerpts this record cites are transcribed with the production record's evidence under `evidence/excerpts/williams.rollergames.1990/` (`identity.md`, `addendum.md`, `switch-matrix.md`, `lamp-matrix.md`, `location-lists.md`, `solenoid-table.md` and `factory-mechanisms.md`).

## What a curator must establish next

- Obtain the AD-2 ROM (`Rollergames_AD2_AMERICAN_DROPS_2.zip` on IPDB, supplied by the contributor), then run its Coil Test, Single Lamps and Switch Levels the way the production record's runtime evidence does. Compare the result with LA-2 address by address: which solenoid resets the drop bank, whether switch 15 is read, and what the 25-29 positions are called.
- The full input, output and display inventory. The production record's addresses are a starting point only, and each one has to be confirmed against this firmware.
- The drop-target bank: its assembly C-13457 (the production manual's Unique Parts List still lists it), its switches and its reset, from a parts page, photographs or an owner.
- Wiring, polarity, mechanism behaviour and normalized placements.
