# Earthshaker! with the sinking building (Williams, 1989)

Coverage: **partial**. This record holds the first Earthshaker machines, whose Earthquake Institute building is moved by a motor. The production machine is `williams.earthshaker.1989`; its note, `earthshaker-1989.md`, describes everything the two share: controller, inputs, mechanisms, lamps, flashers and illumination. Both definitions come from `tools/curate_earthshaker.py`.

## Identity

The record has two drivers:

- **PA-1** (`esha_pa1`): its coil test names solenoid 9 BUILDING MOTOR and its switch table names 25 and 26 BLDNG HEIGHT 1 and 2. Production ROMs print UNUSED for all three.
- **PA-4** (`esha_pa4`): PinMAME comments that it "supports collapsable building". Its ROM is not in the local collection, so nothing here was read from it.

IPDB lists the machine under the production entry, 753. OPDB has no record of its own for it, so `identity` stays missing and the production OPDB number is not copied here.

## The building

The production manual still lists the parts of this building:

| Item | Part | Where printed |
| --- | --- | --- |
| Building motor | 14-7941-1 | Solenoids/Flashers list, item 9 |
| Building motor relay | 5580-12145-01 | Solenoids/Flashers list, item 9 |
| Building height 1 and 2 | p/o C-12406, optotransistors on the "Bldg Positioner Bd" | Switches list, items 25 and 26 |

Solenoid 9 (Q17) drives the relay's coil, and the relay switches the motor. The Solenoid Table prints 9 "Not Used" and the switch matrix leaves 25 and 26 blank.

One photograph shows the assembly from below (advertisement 145380, rear part of the underside). A bracket under the building carries the motor, which has two yellow supply wires, and a green board. A flat dark disc turns on the motor's shaft between slotted optos on that board; one of them is printed OPTO 2, and the disc hides the other.

## How the ROM runs it

`esha_pa1` and the production ROM `esha_la3` both energize 9 when they enter Game-Over mode. With 25 and 26 held still in any of the four combinations, they release it after about 5.9 s. The runs with a modelled building used `esha_la3` only:

- The ROM ignored the first change of 25 or 26 after energizing 9, whatever it was.
- It then released 9 within about 0.1 s of the next fall of 25 or rise of 26, never on a rise of 25 or a fall of 26.
- No time threshold explains this. A fall of 25 stopped the motor 0.73 s after it started when a rise of 25 had come first. A fall of 25 at 2.50 s did not stop it when it was the first change.
- In that second run 9 stayed on for 10.08 s, with changes 2.5 and 5.0 s apart. The timeout may run from the last change; the runs do not settle that.

A table for this machine must drive the building from solenoid 9 and answer with 25 and 26. The travel, the rest position, the time of a stroke and the height each opto marks are not known, so those are the table author's choice until someone measures a machine.

## What stays open

- **Identity:** no OPDB record for this edition.
- **Polarity:** which level of 25 and 26 is the rest state. An underside photograph with the disc's slot visible, or a switch test on a machine, would settle it.
- **Mechanism behavior:** the building's travel and the meaning of the two optos. A video of the building moving, with the switch display, would settle it.
- **Spatial placement:** every position was measured on production machines and is taken over as observed. The optos were read on the one photograph; 25, hidden by the disc, stands at the disc's shaft. A photograph of a whole playfield of this edition would confirm the rest.
