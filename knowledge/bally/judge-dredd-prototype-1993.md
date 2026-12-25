# Judge Dredd (Prototype and Sample Games) (Bally, 1993)

Coverage: **partial - identity, driver grouping and the names that the L-1 ROM gives its switches. No input, output, display or mechanism inventory is recorded yet.**

This record holds `jd_l1` and its LED ghost fix `jd_d1`, and the two aftermarket modifications of that program, `jd_l1at` and `jd_l1d`. They were split from the production record
`bally.judge-dredd.1993` because their program plays with a part that a production machine does not have. `tools/curate_judge_dredd.py` writes and checks the record.

## Why these games are their own record

The Deadworld ring of the prototype and sample games had three closed holes. It turned slowly with the locked balls on it, and when the third ball was locked the crane lifted all three off for multiball. Designer
John Trudeau says that the original ring and program were only used on the prototypes and sample games (`evidence/excerpts/bally.judge-dredd.1993/ipdb-page.md`). Williams' change list has the lock removed in
L-2 (`evidence/excerpts/bally.judge-dredd.1993/rom-revision-history.md`). The production ring has its holes cut open and cannot hold a ball.

According to the same account, the prototypes were refitted with the new ring and program, and conversion kits went to the distributors for the sample games. A machine with the original ring today may also carry an aftermarket reproduction.

## What the L-1 ROM names

The ROM's T.1 SWITCH EDGES test (`evidence/runtime/wpc-dcs/judge-dredd-jd-l1-switch-edges-fitment.json`):

| Switch | Name | On a production machine |
| --- | --- | --- |
| 28 | BALL ON MAGNET | not used |
| 32 | LEFT RMP ENTER | not used |
| 67 | NOT USED | Left Ramp Enter |
| 65 | NOT USED | not used |

The other positions tested, 43, 45 to 48, 61, 62, 71, 72, 75 to 78 and 81 to 88, have the names that L-7 gives them. The production manual's location diagram still draws callouts for 28 at the crane, 32 at the foot of the left ramp and 65 on the
right ramp. An owner in the retained topic noticed that the optos of an original ramp and a replacement were in different places (`evidence/excerpts/bally.judge-dredd.1993/owner-topic-52456.md`).

The V-Pin Workshop table binds `jd_l1` and plays the ring lock, so its script is the best lead for the lock's behavior. It asserts 28 while the magnet holds a ball and pulses 32 at the ramp's entrance.

## What a curator must establish next

- Where the left ramp's opto and the switch at the magnet sat, from photographs of a machine with the original parts.
- Whether 65 was ever fitted; no ROM examined reads it.
- Which left-ramp switch `jd_l1at` reads. Its ROM is not among those examined.
- The full input, output and display inventory, wiring, mechanism behavior and positions. The production record is a starting point only.
