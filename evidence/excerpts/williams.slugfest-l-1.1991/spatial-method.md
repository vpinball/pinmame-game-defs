# How the positions were measured

Two readers marked the insert holes, lit inserts, printed windows and parts on the photographs without seeing any
coordinates; each seed pixel is the mean of their reads. Two later pictures had one reader each.

- **Inserts.** `tools/playfield_register.py` fits each picture to the outlines of the solenoid locations drawing with the
  other inserts as controls and compares the measured insert with the drawing and with the other pictures. The limit is
  0.025 in normalized units. The drawing supplies the frame: its board corners are x = 0 and 1 and y = 1, and the
  corners of the curved rear edge are y = 0.175, because the target board and the bleachers stand behind it.
- **Parts below the board.** `tools/photo_cameras.py` fits one camera to each of three wired undersides (machines A, B
  and C) through the same inserts and intersects the lines of sight; `tools/photo_camera_stability.py` repeats that for
  other lenses and for the second reader. The limit is 0.03.
- **Flash lamps 20, 25 and 26.** One picture of machine F, fitted to the letters of HIT THE HECKLER whose places come from
  the removed overlay. Undersides A, B and C hide the sockets behind brackets and the rail, so nothing confirms them.
- **Target board.** The assembly drawing laid on the seven target contacts of the table by turning, scaling and moving it
  as a whole. It gives the twelve lamp sockets and the three home run openings; no second source confirms them.
