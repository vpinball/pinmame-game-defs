# Austin Powers — Mechanism Assemblies, Opto Boards, and Diagnostics

Transcribed from `Stern_2001_Austin_Powers_Manual_with_paginated_schematics.pdf`:
- PDF page 40 (printed page 26, "Austin Specific" Diagnostics Menu: Time Machine Test, Dr. Evil Test, Laser Beam Test)
- PDF pages 90-91 (printed pages 76-77, Dr. Evil Target Motor, Cam, Switches & Back Plate Guide)
- PDF page 93 (printed page 79, Time Machine & Time Machine Ramp)
- PDF pages 94-95 (printed pages 80-81, Laser Beam Assembly `500-6483-00`)
- PDF page 96 (printed page 82, Toilet Assembly & Toilet Ramp)
- PDF page 97 (printed page 83, Spini-Me Spinner Assembly)
- PDF page 102 (printed page 88, UK Only Optional Ball Deflector `500-5788-02` & Up/Down Post `500-6293-00`)
- PDF page 147 (printed page 130, Pulse-Stretcher OPTO PC Board `520-5212-00`)
- PDF page 148 (printed page 131, Playfield Switch OPTO "Long-Hop" Boards `520-5082-00` / `520-5083-01`)

## 1. Dr. Evil Pop-Up Bash Target (PDF pp. 40, 90-91)
- Actuator: `Q19` (Dr. Evil Motor Relay Board `520-5010-00`) switches 24v AC to Motor "E" 24v AC 50/60Hz 6RPM CCW (`041-5030-00`, assembly `515-5900-00`), turning Cam Assembly `515-7160-00` to raise and lower the Dr. Evil Figurine (`880-5052-00`) sliding plate (`545-5427-01`).
- Sensors: `Sw. 22` (Dr. Evil Up / Top, microswitch `180-5052-00`), `Sw. 23` (Dr. Evil Down / Bottom, microswitch `180-5052-00`, closed at rest), `Sw. 24` (Dr. Evil Target / Bash, `180-5083-00`).
- Diagnostic test (p. 40): On entering Dr. Evil Test, `Sw. 23` is closed. Activating `Q19` raises Dr. Evil until `Sw. 23` opens and `Sw. 22` closes; exiting Portals automatically returns Dr. Evil to the down position.

## 2. Time Machine Spinning Disc & Magnet (PDF pp. 40, 93, 148)
- Actuators: `Q20` (Time Machine Motor Relay Board `520-5010-00`) switches 24v AC to Motor 24v AC 50/60Hz 20RPM CCW (`041-5079-00`, assembly `515-7141-00`), driving a belt (`545-5967-01`) to rotate Disc Weldment `515-7142-00`. `Q14` drives Time Machine Magnet (`20-1/2-480`, `090-5064-02`, diode on terminal strip).
- Sensors: `Sw. 35` (Center Ramp Enter Opto, Long-Hop Opto `520-5082-00` transmitter / `520-5083-01` receiver), `Sw. 18` (Center Ramp Enter microswitch `180-5057-00` on Time Machine Ramp `515-7200-00`).
- Diagnostic test (p. 40): Entering Time Machine Test runs `Q20`; closing `Sw. 35` pulses Magnet `Q14` to grab the ball and throw it back (or let it pass into the rear).

## 3. Laser Beam Swiveling Cannon (PDF pp. 40, 94-95)
- Actuators: `Q21` (Laser Beam Motor Relay Board `520-5010-00`) switches 24v AC to Motor 24v AC 50/60Hz 4W 10RPM B/D (`041-5081-00`, assembly `515-7171-00`) driving Cam Plate `515-7158-00` to sweep the turret (`535-8858-00`); `Q4` (Laser Beam Eject coil `24-940`, `090-5002-10`) fires the loaded ball; `Q22` (Laser Beam Diverter `29-1000`, `090-5059-00`) diverts balls from the left ramp down into the Laser Beam ball trough.
- Sensors: `Sw. 43` (Laser Beam Home, `180-5119-02`, closed at rest), `Sw. 44` (Laser Beam Enable, `180-5119-02`, closed when turret sweeps past home into firing arc), `Sw. 45` (Laser Beam Loaded, rollover `180-5181-00`).
- Diagnostic test (p. 40): On entering Laser Beam Test, `Sw. 43` is closed; `RUN` cycles `Q21` from Home -> full out (`Sw. 43` opens, `Sw. 44` closes) -> Home; closing `Sw. 45` cycles `Q21` and pulses `Q4`.

## 4. Toilet Saucer & Fat Bastard (PDF p. 96)
- Actuator: `Q8` (Toilet Post `27-1500`, `090-5004-00T`, 20v DC) kicks the ball out of the toilet bowl under Fat Bastard (`880-5050-01`).
- Sensor: `Sw. 21` (Toilet, `500-6227-01`).

## 5. Spini-Me (Mini-Me) Opto Spinner (PDF pp. 97, 147)
- Sensor: `Sw. 34` (Pulse-Stretcher OPTO PC Board `520-5212-00` / `515-7212-00`, slotted opto `QCK4` + `NE555` monostable driving `Q1` `MMBT3904LT`; matrix contact rests open and pulses closed when the Mini-Me cam flag breaks the slot).

## 6. Dancing Austin & Orbit Diverter (PDF pp. 31, 33-34)
- Dancing Austin: `Q7` (`26-1200`, `090-5044-00T`, 50v DC) shakes/dances the Austin figurine above the Scoop; `Sw. 52` (`180-5119-02`) senses ball/mechanism hits.
- Orbit Diverter: `Q23` (`32-1800`, `090-5031-00`, 20v DC) diverts upper orbit shots into the top lanes (`Sw. 47`/`Sw. 48`) / pop bumpers.

## 7. UK-Only Post Save Up/Down Posts (PDF pp. 34-35, 102, 112, 149)
- Optional UK hardware: Left & Right Outlane Ball Deflectors (`500-5788-02`, `26-1200`, Aux 1 / Aux 3) and Center Up/Down Post (`500-6293-00`, `23-1100`, Aux 2), driven by Solenoid Expander `520-5192-00` from `J3-9..11` when triggered by UK Cabinet Buttons `Sw. 1` and `Sw. 8`.
