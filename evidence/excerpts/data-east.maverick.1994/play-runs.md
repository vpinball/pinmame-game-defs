# Maverick: coins, drop bank resets, ramp gate and the printer port

Times are seconds from the start of a run. A pulse is the first of up to three: the host kept the targets down, so the ROM tried again.
The ROM places are addresses only. Release 2.00 was not at hand, so neither its ROM nor its coins were checked.

```json
{
 "bank_resets": {
  "ball_home_14": 49.125,
  "first_reset_pulse": {
   "13": 35.672,
   "6": 35.703,
   "7": 35.735
  },
  "first_reset_pulse_after_ball": {
   "13": 54.813,
   "7": 54.86
  },
  "last_target_down": {
   "13": 17.031,
   "6": 32.719,
   "7": 25.125
  },
  "next_ball_lockout_1": 55.141,
  "one_target_down": {
   "17": 42.031,
   "33": 42.531
  }
 },
 "coins": {
  "mav_100": {
   "changed_outputs": [
    1,
    2,
    4,
    11,
    16
   ],
   "coin_switches": [
    4,
    4,
    4,
    5,
    6
   ]
  },
  "mav_400": {
   "changed_outputs": [
    1,
    2,
    4,
    11,
    16
   ],
   "coin_switches": [
    4,
    4,
    4,
    5,
    6
   ]
  },
  "mav_401": {
   "changed_outputs": [
    1,
    2,
    4,
    11,
    16
   ],
   "coin_switches": [
    4,
    4,
    4,
    5,
    6
   ]
  },
  "mav_402": {
   "changed_outputs": [
    1,
    2,
    4,
    11,
    16
   ],
   "coin_switches": [
    4,
    4,
    4,
    5,
    6
   ]
  },
  "mav_404g": {
   "changed_outputs": [
    1,
    2,
    4,
    11,
    16
   ],
   "coin_switches": [
    4,
    4,
    4,
    5,
    6
   ]
  }
 },
 "cpu_roms": [
  {
   "drivers": [
    "mav_100"
   ],
   "port_access": {
    "2800": {
     "reads": [
      "LDAA at 609C",
      "LDAA at 62FD",
      "LDAB at D7A6",
      "LDAB at D7C8"
     ],
     "writes": [
      "STAB at 44DD",
      "CLR at 44E0",
      "STAB at 458E",
      "STAA at 608C",
      "STAA at 6096",
      "STAA at 60A1",
      "STAB at 62EE",
      "STAA at D78B",
      "STAA at D790",
      "STAB at D7BD",
      "STAB at D7C2"
     ]
    },
    "2802": {
     "reads": [
      "LDAA at 6305"
     ],
     "writes": [
      "CLR at 44D8",
      "STAB at 459B",
      "STAA at D7B8"
     ]
    }
   },
   "sha256": "abb58f48e228739bf1ba177297509a62794b2f1345a95b2abb5c27b6b94c94c3"
  },
  {
   "drivers": [
    "mav_400"
   ],
   "port_access": {
    "2800": {
     "reads": [
      "LDAA at 60A5",
      "LDAA at 631A",
      "LDAB at D952",
      "LDAB at D973"
     ],
     "writes": [
      "STAB at 44DD",
      "CLR at 44E0",
      "STAB at 458E",
      "STAA at 6095",
      "STAA at 609F",
      "STAA at 60AA",
      "STAB at 6255",
      "STAB at 630B",
      "STAA at D92E",
      "STAA at D932",
      "STAB at D969",
      "STAB at D96D"
     ]
    },
    "2802": {
     "reads": [
      "LDAA at 6322"
     ],
     "writes": [
      "CLR at 44D8",
      "STAB at 459B",
      "STAA at D964"
     ]
    }
   },
   "sha256": "8ae063b82c2630a2fb22ee3e5e26bf8d2ef5eef0c47c38f54e774eeb5d9958d4"
  },
  {
   "drivers": [
    "mav_401",
    "mav_402"
   ],
   "port_access": {
    "2800": {
     "reads": [
      "LDAA at 60A8",
      "LDAA at 631D",
      "LDAB at D93B",
      "LDAB at D95C"
     ],
     "writes": [
      "STAB at 44DD",
      "CLR at 44E0",
      "STAB at 458E",
      "STAA at 6098",
      "STAA at 60A2",
      "STAA at 60AD",
      "STAB at 6258",
      "STAB at 630E",
      "STAA at D917",
      "STAA at D91B",
      "STAB at D952",
      "STAB at D956"
     ]
    },
    "2802": {
     "reads": [
      "LDAA at 6325"
     ],
     "writes": [
      "CLR at 44D8",
      "STAB at 459B",
      "STAA at D94D"
     ]
    }
   },
   "sha256": "43adc845f54c4cf4f4dc76dc6c5a3274e931108c323d4ccae956836574db30b3"
  },
  {
   "drivers": [
    "mav_404g"
   ],
   "port_access": {
    "2800": {
     "reads": [
      "LDAA at 60A8",
      "LDAA at 631D",
      "LDAB at D93B",
      "LDAB at D95C"
     ],
     "writes": [
      "STAB at 44DD",
      "CLR at 44E0",
      "STAB at 458E",
      "STAA at 6098",
      "STAA at 60A2",
      "STAA at 60AD",
      "STAB at 6258",
      "STAB at 630E",
      "STAA at D917",
      "STAA at D91B",
      "STAB at D952",
      "STAB at D956"
     ]
    },
    "2802": {
     "reads": [
      "LDAA at 6325"
     ],
     "writes": [
      "CLR at 44D8",
      "STAB at 459B",
      "STAA at D94D"
     ]
    }
   },
   "sha256": "e9d9785665acc28978504a9391de9b2ab12c502bc8a35bea1308df959e096cc9"
  }
 ],
 "library_sha256": "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5",
 "manifest_sha256": "44a05f8b427f5faa46ea353e6abc64cef3bef55cf1dcf83533ca877377998997",
 "ramp_gate": {
  "bank_resets": {
   "13": {
    "first_reset_pulse": 82.672,
    "last_target_down": 82.578
   },
   "6": {
    "first_reset_pulse": 90.813,
    "last_target_down": 90.641
   },
   "7": {
    "first_reset_pulse": 87.063,
    "last_target_down": 86.891
   }
  },
  "entrances_before_multiball": [
   14.922,
   18.656,
   22.391,
   34.375,
   38.109,
   41.844,
   54.078,
   57.813,
   61.563
  ],
  "gate": [
   {
    "entrance_44": 73.109,
    "off": 74.766,
    "on": 73.156
   },
   {
    "entrance_44": 76.844,
    "off": 78.469,
    "on": 76.906
   }
  ],
  "lock_lamp_28_first_lit": 15.672,
  "post_release_12": 67.781
 },
 "runs": {
  "mav-100-coins": {
   "game": "mav_100",
   "run_sha256": "bb3f6fa3a8551925ef4d25b6ffec924775e0100fb43c4ec4b57741df86b41275",
   "scenario_sha256": "45a184474445864d1f2e060440670efce2a1fb5b9856a25fe3199170d4d41e68"
  },
  "mav-400-coins": {
   "game": "mav_400",
   "run_sha256": "04297acba37af1dd713587c3047a0dc0b2b1df55c52fa8c7d5351ca3974c3c81",
   "scenario_sha256": "281c6a5701b50744ff3405f45c35717bfe905f2392e01e994adb094adff45e82"
  },
  "mav-401-coins": {
   "game": "mav_401",
   "run_sha256": "c6ffc593d44184e854ca7a1eff1985ce800cbea57714d7fa0e7d16b47b8eb456",
   "scenario_sha256": "1db46f284f777b9694809646e4a83a3fdf4ae0542c70152fa3de0389398fa908"
  },
  "mav-402-bank-resets": {
   "game": "mav_402",
   "run_sha256": "b59ab3a8ca9f79ebd73772c9c0e0f6ecaef7dfd13bc4968fb4d79c01bb5c6ed8",
   "scenario_sha256": "22a8d96783abfdec437dca82c71934c9cb199c18e1e16f8236d5f1dd3a31b60e"
  },
  "mav-402-coins": {
   "game": "mav_402",
   "run_sha256": "965dd1a0a20d82e37d9cf53085bce40360c9367c4f952e88bffc23be0cb7e00e",
   "scenario_sha256": "2377e5f28c4a8698e8f54649952b1d7fb3b3eb19bdc2649ac199d31ee4a9e7fc"
  },
  "mav-402-ramp-gate": {
   "game": "mav_402",
   "run_sha256": "fd7ba383f603d921c68b99e818dbcabc0cf6c69eb1cde88b27c0dad2a69fbe2f",
   "scenario_sha256": "384f1e801eab7f8f856dcce7d982894855fc970bedb2308f00dda30185ef1fcf"
  },
  "mav-404g-coins": {
   "game": "mav_404g",
   "run_sha256": "4ce287a593c27c24b4159d07bd5880fccc2edc2dfdfafa34546fe410220ceb44",
   "scenario_sha256": "47c34cadeda366a18279268525e9152f628065c02878da22499e2af9284377ec"
  }
 }
}
```

## What the program does at those places

Read from the CPU ROMs of releases 1.00, 4.00, 4.04 and German 4.04; addresses are those of 4.04.

- Printer port. The setup routine at 4587 makes all eight lines of port A (2800) and port B (2802) outputs. Port B is written in three
  places: the direction value at 459B, a clear at 44D8 and one character at D94D. The routine around D94D first waits for the printer's
  ready signal, bit 6 of 2801, and gives up when it does not come. The coin meter is driven through 2803 and not through port B.
- Jumper J8 is on bit 7 of port A. The four reads of port A are an acknowledgement whose value is overwritten at once (631D), the blinking
  lamp of the fatal error loop, which changes bit 4 (60A8), and two in the printer routine whose values are not used (D93B, D95C). None tests bit 7.
- Ramp gate, output 9 (routine 8FC9, called for the entrance gate 44 and the exit gate 32). It does nothing while one of the lock lamps 28,
  19 and 10 is lit. Otherwise it pulses the gate for 96 ticks when a multiball is running, when all lock qualifications are used up, or when
  the next ramp shot will not complete a lock qualification. In the run the first ramp shot already set lock lamp 28 flashing, so each shot
  before the multiball completed a lock or met a lit lock lamp, and the gate stayed shut.
- Bank resets: B484 lower left 5-bank (13), B5A2 center 3-bank (6), B366 upper 5-bank (5), B6D2 right 4-bank (7). Each fires only while a
  target of its bank is down and tries up to three times. B333 calls all four, when a new poker hand is dealt and when a ball starts. In
  multiball a completed bank is reset at once. Otherwise a completed bank that does not finish the hand stays down.
