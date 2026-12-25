# Orbitor 1 runs

Eleven runs of the root program `orbitor1` on the pinned LibPinMAME build, each from a new state directory. The scenarios are in `tools/harness-scenarios/stern/orbitor-1-*.json`. Host readback of switches is not used as evidence.

## Self test

- `solenoid-test`: the display shows the Q number while the output fires. Q1 to Q19 reach the public solenoids 2, 1, 6, 7, 3, 4, 5, 8, 11, 12, 14, 13, 9, 10, 19, 15, 17, 20 and 18. Q15 is therefore public 19 and Q18 public 20.
- `switch-test`: closing public switches 1 to 40 shows the same number.
- `lamp-test`: all 60 lamp outputs flash, among them those without a bulb.

## Play

| Action | Response | Run |
| --- | --- | --- |
| Credit button | Solenoids 1, 2, 3 and 4 fire; 19 and 20 stay on for the whole game; lamp 29 flashes | `gameplay` |
| Switch 18 closes | Lamp 29 goes out | `gameplay` |
| First seconds of each ball | Lamp 11 flashes, until about three seconds after switch 18 | `end-of-game`, `multiplier` |
| Stand-ups 16, 15, 14, 13, 12, 11, 10 | Lamps 1, 17, 33, 49, 2, 18, 34 light; 5,000 points each at 1X | `gameplay` |
| Drop targets 26 to 32 | 500 points each | `gameplay` |
| Side gates 8, seven times | 10 points; solenoids 9, 10, 11, 12, 13, 14, 15 fire in turn, for the leftmost standing target first | `gates` |
| All seven targets down | Solenoid 1; solenoid 5 when a ball waits on switch 35 | `gameplay`, `gates` |
| Left bank 19, 20, 21 | Lamps 35, 51, 4, then solenoid 3 | `gameplay` |
| Right bank 22, 23, 24 | Lamps 50, 3, 19, then solenoid 2; lamp 25 lights | `gameplay` |
| Upper left target 4 | Lamp 9 lights; 5,000 points | `gameplay` |
| Spinner 5 | 1,000 points without a spinner lamp, 3,000 with lamp 9 | `multiplier`, `gameplay` |
| Rotors 17, 25 | 1,000 points each | `gameplay` |
| Switch 37 | 1,000 points | `gameplay` |
| Switch 38 | 21,000 points at that moment | `gameplay` |
| Switches 39, 40 | 10 points each | `gameplay` |
| Multiplier | Lamps 57, 10, 26, 42 and 58 for 1X to 5X; 58 with 10 for 7X | `multiplier`, `awards` |
| 5X | Lamp 15 lights; 20, 36 and 52 light in turn | `awards` |
| 7X | Lamps 54 and 47 light; 37, 53, 6, 22 and 38 light in turn | `awards` |
| Spinner, then 12, with 15 lit | Lamp 11 lights, 15 goes out | `awards` |
| Spinner, then 10, with 54 lit | Solenoid 6 and a credit; 54 and 5 go out | `awards` |
| Last of the seven letters | Lamp 5 lights | `awards` |

The awards need the option switches of `awards`: bank 2 at F9 and bank 3 at F0 (hexadecimal). With the default settings lamps 5, 15 and 54 and the two chases stay dark. No run lights lamp 41 in a game, and none collects the special of lamp 5; the manual names target 23 for it.

## Two balls

- `gates` and `two-balls`: a ball resting on switch 35 makes solenoid 4 serve the second ball. When all seven targets are down, solenoid 5 frees the first one.
- `captive-at-power-up`: with balls on 33 and 35 at power-up the ROM fires solenoid 5 and refuses the credit button. It starts a game after 35 opens and 33 and 34 close.
- `end-of-game`: the ball timer runs in steps of about 1.2 seconds and stops at 13 when nothing scores. While the minimum playing time is not used up, a drained last ball is served again. When a ball drains and is served again, lamp 21 flashes until the ball is back in play. After enough scoring closures the last ball ends the game: solenoid 19 drops and lamp 45 lights. With a coin and the credit button the next game starts. Tilt 7 lights lamp 61 and drops solenoid 19, and 20 stays on.

## Lamps without a bulb

- 7, 8, 23, 24, 39, 40, 55 and 56 change with the switch closures of a game like the digits of a counter.
- 27, 43, 59, 12, 28, 44 and 60 light when targets 26, 27, 28, 29, 30, 31 and 32 fall, and go out with the bank's reset.
- 38 and 52 are the last step of the two chases.
- 47 lights with 54, and 31 blinks once in `two-balls` when a ball comes home.
- 14 and 62 light in attract mode and in the lamp test, never in a game.
- In attract mode all of them except 31 and 47 blink as places of the show's decoder codes.
