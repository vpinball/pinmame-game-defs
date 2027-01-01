# Spy Hunter rules, tilt switches and self-test

## "SPY-HUNTER" PINBALL GAME—OA17, Feature Operations & Scoring (manual PDF pages 7 and 8, printed 4 and 4A)

"F.D.S." denotes a fixed DIP switch on the MPU module.

> A) Shooter Lane Feature: A ball delivered to the shooter tip will start the shooter lane lights strobing downward at an increasing rate. A ball going over the shooter lane switch (once per ball) will award the lit value: 1st light = 10,000 points, 2nd light = 25,000 points, *3rd light = 50,000 points & opens Free Ball Gate. *If F.D.S. #14 is OFF (See "G" Below), the 3rd light will also qualify the Bonus Saucer (See "G" Below).
>
> B) Roll-over Button Feature: Initially, hitting a roll-over button scores 3,000 points and lights its corresponding light. Then hitting a lit roll-over button will score 1,000 points. The outhole scores 10,000 points for each lit roll-over button light. Lighting all nine roll-over button lights awards the lit value: 90,000–Extra Ball–Special.
> Memory Control: F.D.S. #6–ON–Values are recalled each ball. OFF–Values are reset each ball. Initial Setting: F.D.S. #7–ON–Values start at Extra Ball. OFF–1st time lights 90,000. End Setting: F.D.S. #8–ON–Value stays on Special, once reached. OFF–After one Special, value reverts and stays on 90,000.
> NOTE: a) Hitting any of the top roll-over buttons will flash all of the General Illumination Lights. b) Right flipper button is a roll-over button change feature. Player has control over placement of lit roll-over button lights.
>
> C) Top Targets Feature: Hitting a lit target scores 3,000 points and advances the light to the next target. Hitting an unlit target scores 1,000 points. Hitting three or four lit targets (see "D"–Boop-Ball Feature F.D.S. #21 below) lights the Boop-Ball Arrow. Completing seven lit targets: 1st time–lights 70,000, 2nd time–lights 140,000, 3rd & each additional time–SPECIAL. Outhole scores 10,000 points for each lit target. Boop-Ball target must be hit when Boop-Ball Arrow is lit to advance target lights.
>
> D) Boop-Ball Feature (in one ball): Hitting the Boop-Ball target scores 5,000 points and advances the Top Target lights. It scores the lit Boop-Ball Bonus Value when the Boop-Ball Arrow is flashing: Boop-Ball Arrow Control: F.D.S. #21–ON–3 lit top targets turn on the Boop-Ball Arrow. OFF–4 lit top targets turn on the Boop-Ball Arrow. Hitting the Boop-Ball Target when the Boop-Ball Arrow is lit scores: 1st time–25,000 points and lights "Playfield Scores Doubled", 2nd time–50,000 points and lights "Playfield Scores Tripled", 3rd time–100,000 points and Special, 4th & each additional time–100,000 points. Playfield Scores are doubled when "Playfield Scores Doubled" is lit, tripled when "Playfield Scores Tripled" is lit. Boop-Ball related scores, values and features reset ball-to-ball.
>
> E) Drop Target Feature: Each drop target scores 500 points. Knocking down all drop targets scores and advances lit value. Outhole scores lit drop Target Value. Note: Drop Targets also open the free ball gate if F.D.S. #14 is off–See "G" below.
>
> F) "SHOT" Targets Feature: Hitting a flashing target scores 5,000 points and lights that target. Hitting a lit target scores 2,000 points. Lighting all "SHOT" targets lights the spinner to score 1,000 points and the "25,000 SHOT" arrow. Hitting all "SHOT" targets when the "25,000 SHOT" arrow is lit scores 25,000 points. Spinner and "25,000 SHOT" arrow lights reset when a ball enters the Bonus Saucer. "SHOT" target lights reset every ball.
>
> G) Game Style Feature (Center Bonus Values): There are two versions of game play. In both versions, collecting the Center Bonus Values in the Bonus Saucer will advance to the next value.

|  | MATCH BONUS FEATURE Version A, F.D.S. #14–ON | QUALIFY BONUS FEATURE Version B, F.D.S. #14–OFF |
| --- | --- | --- |
| 1 | Center Bonus Values: a. Spinner advances spinner lites. b. Spinner lites must match lit Center Bonus Value. c. Collect in Bonus Saucer, if matched. | Center Bonus Values: a. Spinner does not advance spinner lites. b. Spinner lites are used as "Bonus Saucer Qualified" lites. c. Collect in Bonus Saucer if qualified. |
| 2 | If Center Bonus Value & Spinner Match, then a. gate opens, b. bonus multiplier advanced, c. Center Bonus Value collected | If Bonus Saucer is Qualified, then a. (see #3 below), b. (see #4 below), c. Center Bonus Value collected. |
| 3 | "SHOT" targets lite spinner. | "SHOT" targets lite spinner and qualify Bonus Saucer. |
| 4 | Drop Targets score lit value (and adv. Center Bonus Value if F.D.S. #22-ON, see "E"). | Drop Targets score lit value and open free ball gate, and adv. Center Bonus Value if F.D.S. #22-ON (see "E"). Bonus Saucer is also qualified if F.D.S. #23-ON (see "E") and advance bonus multipliers. |
| 5 | Skill Shot opens gate. | Skill Shot opens gate and qualifies Bonus Saucer. |

> H) Spinner Feature (only if F.D.S. #14-ON, see "G" above): Spinner scores 100 points if lit. Spinner is lit by hitting "SHOT" targets.
>
> I) Free Ball Gate Feature: In addition to opening the Free Ball gate with a skill shot (see "A" above), the Free Ball gate can be opened during the play of the ball depending upon the game version selected (see "G" above). F.D.S. #14–ON–Free Ball Gate opens when Spinner & Center Bonus Values are matched. OFF–Free Ball Gate opens when Drop Targets are knocked down. Free Ball Gate closes when ball goes through either lane (scores 100 points).
>
> J) Miscellaneous Scoring: Thumper Bumper 100 points, Sling Shot 10 points, Rebound 10 points.

The numbers of spinner lites, the values of the drop target special and the award chart K are in [options](options.md).

Item I gives 100 points for the two left lanes. The playfield has 1,000 printed at either lane, and the ROM scored 1,000 in the runs.

## Tilt switches (PDF page 4, printed 1)

> Check adjustment of the three (normally open) tilt switches: 1. Panel tilt on bottom of playfield panel. 2. Plumb bob tilt on left side of cabinet near front door. 3. Ball tilt above plumb bob tilt.

## Self-test (PDF page 18, printed 14)

1. The first press of the button inside the door flashes the lamps.
2. The second counts on all displays.
3. The third energizes each solenoid in turn, with its number on the displays. The flipper buttons are to be held in.
4. The fourth plays the "Game Over" tune.
5. The fifth searches the switches for stuck contacts.
6. Pressing the button 23 more times, or turning the power off and on, ends the test.
