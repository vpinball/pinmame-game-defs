# RoboCop program: the PIA control registers and the service buttons

Static scan of the CPU programs of robo_a34 (robob5.a34, CRC 5a611004; roboc5.a34, CRC c8705f47) and robo_a30 (b5.256, CRC 6870f3ae; c5.256, CRC f2de58cf). The whole listing is retained at `external:pinmame-review-artifacts/data-east.robocop.1989/rom-scan-20261226/pia-control-registers.txt`.

## Who writes the control registers

PinMAME publishes the special solenoids at 17 to 22 from the CA2 and CB2 lines of the PIAs at $2400, $2C00 and $3000. Those lines are set by the control registers $2401, $2403, $2C01, $2C03, $3001 and $3003.

| Register | robo_a34 writes it at | robo_a30 writes it at | Value |
| --- | --- | --- | --- |
| $2401 | BB67, BB6F | BABE, BAC6 | $00, then $04 |
| $2403 | BB72, BB7A | BAC9, BAD1 | $00, then $04 |
| $2C01 | BBA6, BBAE | BAFD, BB05 | $00, then $04 |
| $2C03 | BBB1, BBB9 | BB08, BB10 | $00, then $04 |
| $3003 | BBBC, BBC4 | BB13, BB1B | $00, then $04 |
| $3001 | BBC7, BBCF | BB1E, BB26 | $00, then $04 |
| $2103 | BB5A, BB64; later B66E, B671 | BAB1, BABB; later B5C5, B5C8 | $00, then $04; later $34 or $3C |

All but the last are written only in the start-up routine. The value $04 leaves CA2 and CB2 as inputs, so the program never drives one of these lines, and PinMAME never calls the handlers that would publish 17 to 22. $2103 is the exception: its CB2 is the Game On line, public solenoid 23.

The start-up routine of robo_a34, from the first of the six:

```text
BB67 CLR ext $2401
BB6A LDAA imm $FF
BB6C STAA ext $2400
BB6F STAB ext $2401
BB72 CLR ext $2403
BB75 LDAA imm $FF
BB77 STAA ext $2402
BB7A STAB ext $2403
BB88 STAA ext $2800
BB8B LDAB imm $4
BB8D STAB ext $2801
...
BBA6 CLR ext $2C01
BBA9 LDAA imm $FF
BBAB STAA ext $2C00
BBAE STAB ext $2C01
BBB1 CLR ext $2C03
BBB4 LDAA imm $FF
BBB6 STAA ext $2C02
BBB9 STAB ext $2C03
BBBC CLR ext $3003
BBBF LDAA imm $FF
BBC1 STAA ext $3002
BBC4 STAB ext $3003
BBC7 CLR ext $3001
BBCA LDAA imm $0
BBCC STAA ext $3000
BBCF STAB ext $3001
```

`B` keeps the $04 it is loaded with at BB62 and BB8B.

At power-up both programs also call $4093 once for each PIA with its base address in X. $4093 holds a bare RTS, so these calls write nothing.

## The service buttons

The interrupt routine shifts bit 7 of $2801 and of $2803, the falling-edge flags of CA1 (Advance) and CB1 (Up/Down), into one byte:

```text
robo_a34 BB31-BB49
BB31 LDAA ext $2801
BB34 LDAB ext $563
BB37 ROLA
BB38 ROLB
BB39 LDAA ext $2803
BB3C ROLA
BB3D ROLB
BB3E LDAA ext $2802
BB41 LDAA ext $2800
BB44 ANDB imm $3
BB46 STAB ext $563
BB49 RTI

robo_a30 BA88-BAA0
BA88 LDAA ext $2801
BA8B LDAB ext $55D
BA8E ROLA
BA8F ROLB
BA90 LDAA ext $2803
BA93 ROLA
BA94 ROLB
BA95 LDAA ext $2802
BA98 LDAA ext $2800
BA9B ANDB imm $3
BA9D STAB ext $55D
BAA0 RTI
```
