# Riverboat Gambler: rules, operation and assemblies

Williams operations manual for Riverboat Gambler, August 1990. Notes and transcriptions from the rendered pages, visually checked.

## Rules, PDF 6-15 (pages I-X)

- **Skill shot.** A plunger shot through the skill shot lane collects 100 chips, starts roulette, activates the jet bumpers and raises the win meter.
- **Roulette.** Open after 100 chips have been won. The player bets with the buttons on the front molding, from left to right RED, PASS, GREEN, BLACK, within 5 seconds. Red or black pays 200 chips; green pays 800 and fills the win
  meter. A wrong color costs 100 chips and adds 100,000 to the jackpot. Roulette stays open until the player loses.
- **21 or Bust.** Each card adds 7. 21 pays 75, then 150, 300, 600 and 1200 chips. The Bust Card lights after the second 7.
- **CHIPS.** The five standup targets. Completing them scores 10, 20 or 50 chips or a gold star; three stars are a Second Chance.
- **Five Card Poker.** Completing F-I-V-E or C-A-R-D deals a flashing card of the royal flush. The right ramp holds it. With all five the right ramp collects 100 or 200 chips.
- **Slot Machine.** The left ramp plays the slot machine on the lower display; it also locks a ball for multiball.
- **Winning Streak.** In multiball each shot round the loop raises the win meter.
- **Ramp.** "Consecutive shots under Left Ramp lowers Ramp." "Right Return Lane, when Lit, lowers Left Ramp."
- **Win Meter.** Each game won raises it one level. At the top level the player can "Break the House" at roulette and risks half the chips for the jackpot. Losing, or draining the ball, resets the jackpot.
- **C-A-S-I-N-O.** 2,000,000. C five card poker, A 21, S slot machine, I skill shot, N roulette, O chips.

Ball paths that the pages draw on the playfield:

- PDF 6, skill shot: up the shooter lane, along the skill lane from the right to the left, round its end and back along the second lane beside it, then to the diverter at the right.
- PDF 7, roulette, and PDF 12, winning streak: up the lane below the raised left ramp, round the rear to the right side, down to the diverter, along the right return ramp to the right flipper.
- PDF 10, five card poker: up the right ramp, round behind the jet bumpers, over the wires to the left side, past 17 and along the left return ramp to the left flipper.
- PDF 11, slot machine: up the lowered left ramp, round and down into the locker at the left.
- PDF 8, 21 or bust: up the green lane past the three cards to the target at its end.

The insert panel, PDF 13: JACKPOT at the upper right, CHIPS above the wheel, the R G B lamps and three stars below it, the WIN METER column at the right.

## Operation, PDF 21, 22, 50, 53, 54 (printed 6, 7, 35, 38, 39)

- Pitch 6 to 7 degrees. The game "normally uses three balls; however, it will operate with two balls".
- The buttons on the front molding are membrane switches on a strip.
- The third closure of the plumb bob ends the ball. The slam tilt ends the game.
- "Ramp UP Error / Ramp DOWN Error ... To check for 'Ramp Up' operation, switch the game Off, and then On. To check for 'Ramp Down' operation, start a game."
- Wheel test, 08: the display "shows the last known position of the Roulette Wheel"; "an 'H' means that the Home Switch is open or the opto is interrupted; on the right, a number shows the count on the stepper wheel (1-200;
  however, if the Home Switch is not working, the number can go as high as 256)". The wheel spins, waits 2 seconds, then spins again.

## Assemblies, PDF 72 and 75-82 (printed 57, 60-67)

- **Ball trough switches.** Plate B-8925 with two microswitches 5647-09957-00 and their wires A-5844-44 and A-5844-45, and a third one 5647-12073-00 with wire A-8645.
- **Knocker B-10686-1.** Coil AE-23-800.
- **4-bank drop target C-13450.** One coil AE-24-900 lifts the reset plate; four optos on board C-12499 (interrupter 5490-10159-00, comparator LM339), drawn on PDF 76 and 98.
- **Standup targets.** B-12583-7 (one), B-12912-10 and B-12912-11. The switch list prints B-12583-6 for the bust card.
- **Back panel C-13996.** Single flash lamp assembly C-13337; 5 lamp board C-13874; mini dome blue 03-8149-10 and mini dome green 03-8149-11; rectangle insert, clear; oval insert, yellow.
- **Multi ramp R-13848.** Ramp 03-8451; up/down ramp B-13845 with flap 01-9425 and crank/pin guide bracket 01-9670; skill shot switches B-13849; gate and switch assemblies B-13850-1 and B-13850-2 with wires 12-6933-1 and -2
  and microswitch 5647-12073-36. Left return ramp D-13846, right return ramp D-13847, ball kick ramp D-13960.
- **Ball diverter B-13915.** Coil AE-24-900 pulls a crank on a vertical shaft, which turns the plastic diverter 03-8462 above the playfield.
- **Ball kicker (locker) B-13959.** Coil AE-23-800 drives a plunger with a spring return and a rubber tip.
- **Ramp lifter B-11304-3.** Coil AE-23-800 pulls the plunger of the lift crank A-11137 and raises the ramp. The lift crank lock 01-8390 holds it there. Coil SM1-26-600 pulls the armature A-11139 with the lock away from the crank and the
  ramp falls. Microswitch 5647-12001-00 is mounted on the lift bracket.
- **Roulette wheel A-14093-1.** Motor B-12088 with the wheel 03-8161 on its shaft; the skirt of its hub passes the opto of the motor control board D-12045.

## Motor control board D-12045, PDF 99 (printed 84)

Input A on P1-5, input B on P1-4. Each goes through two LM339 comparators, one of them inverting, to two push-pull stages: A and not-A on P2-6 and P2-5, B and not-B on P2-2 and P2-1. So two outputs of the CPU board turn a motor with two windings.
The opto OPTO 1 drives the PNP transistor Q9 (2N3906) between row P1-1 and column P1-3. With the beam clear the phototransistor conducts, Q9 conducts and the matrix contact is closed; with the beam interrupted it is open.
