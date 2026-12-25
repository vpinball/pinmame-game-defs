# The printer port behind public 37-44

PinMAME publishes port B of PIA 2 at 37-44 because the driver sets S11_PRINTERLINE. The CPU sheet of the schematics (PDF 6) calls CN3 pins 7-9 data lines to printer and magnet, and pins 1-5 data lines to the printer. Jumper W7, printed J8 on the board, is the country jumper read on port A.

The record below joins four fresh-state runs with the places in the CPU ROMs of all three drivers that touch the port. The ROM places are addresses only. Two byte patterns look like an index load near the port and are none: the one at 55DD lies inside the instruction at 55DB, and the one at B469 loads a two-byte value that the ROM stores at 114E. A control run without coins shows that the game starts only with counted coins.

```json
{
  "cpu_roms": {
    "gnr_300": {
      "crc32": "faf0cc8c",
      "index_loads_reaching_port_b": [
        "55DD",
        "B469"
      ],
      "magnet_table_values": [
        0,
        1,
        2,
        4
      ],
      "member": "gnrcpua.300",
      "port_b_stores": [
        "CLR at 44D6",
        "STAB at 4599",
        "CLR at 6288",
        "STAA at 65E8",
        "STAA at CDD7",
        "STAA at D7E9"
      ]
    },
    "gnr_300d": {
      "crc32": "ae35f830",
      "index_loads_reaching_port_b": [
        "55DD",
        "B469"
      ],
      "magnet_table_values": [
        0,
        1,
        2,
        4
      ],
      "member": "gnrcpud.300",
      "port_b_stores": [
        "CLR at 44D6",
        "STAB at 4599",
        "CLR at 6288",
        "STAA at 65E8",
        "STAA at CDD7",
        "STAA at D7E9"
      ]
    },
    "gnr_300f": {
      "crc32": "7f9006b2",
      "index_loads_reaching_port_b": [
        "55DD",
        "B469"
      ],
      "magnet_table_values": [
        0,
        1,
        2,
        4
      ],
      "member": "gnrcpuf.300",
      "port_b_stores": [
        "CLR at 44D6",
        "STAB at 4599",
        "CLR at 6288",
        "STAA at 65E8",
        "STAA at CDD7",
        "STAA at D7E9"
      ]
    }
  },
  "format": "guns-n-roses-printer-port",
  "library_sha256": "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5",
  "manifest_sha256": "1ece58b6b1b9a054e6dc861bfd81f060d54ba78b67234848729262d1d595a434",
  "pinmame_revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450",
  "runs": {
    "gnr_300": {
      "coins": 5,
      "driver": "gnr_300",
      "game_started": true,
      "printer_lines_that_moved": [],
      "raw_sha256": "75c6c2b7cae1d5e1c540b035ca0f6f94868825b56d1d8c9712f891ca1c357551",
      "scenario": "tools/harness-scenarios/data-east/gnr-300-coins.json",
      "scenario_sha256": "280bc870c43538540a60aa003287ef6cba2739a4e52164a8b151409938a06235",
      "solenoids_that_moved": [
        1,
        2,
        3,
        11
      ]
    },
    "gnr_300-nocoin": {
      "coins": 0,
      "driver": "gnr_300",
      "game_started": false,
      "printer_lines_that_moved": [],
      "raw_sha256": "a57f835c1ab6eabb37696859c6f3c84573c003b037cdc3c2b78fdbf41fa65753",
      "scenario": "tools/harness-scenarios/data-east/gnr-300-no-coin.json",
      "scenario_sha256": "551afafaafadbf415083dd4cb2d08d4bbda9eb0d8892169ad5b8f1390260ba91",
      "solenoids_that_moved": [
        11
      ]
    },
    "gnr_300d": {
      "coins": 5,
      "driver": "gnr_300d",
      "game_started": true,
      "printer_lines_that_moved": [],
      "raw_sha256": "066f420077d8bc417422f3208428e6e550e84726b59aa9cda93dd9b21eda237f",
      "scenario": "tools/harness-scenarios/data-east/gnr-300d-coins.json",
      "scenario_sha256": "ac76438c7c308abe1b7a8ec6c8fc2ac92dc690e919ad17f5363b9d14c3cedfde",
      "solenoids_that_moved": [
        1,
        2,
        3,
        11
      ]
    },
    "gnr_300f": {
      "coins": 5,
      "driver": "gnr_300f",
      "game_started": true,
      "printer_lines_that_moved": [],
      "raw_sha256": "98a401fa6bc5f5e7e0dad63301fdc36d3f55f4784a19dc6e3b163b30e249ecd7",
      "scenario": "tools/harness-scenarios/data-east/gnr-300f-coins.json",
      "scenario_sha256": "3cdaef1ee73339c21111bc8eec1bf33cea46c46cd68bcdf56b024f430dcc7f0b",
      "solenoids_that_moved": [
        1,
        2,
        3,
        11
      ]
    }
  },
  "stores": {
    "44D6": "clears the port in the power-up set-up",
    "4599": "stores FF while control register B selects the direction register, which makes all eight lines outputs",
    "6288": "clears the port when the tilt or fault flags are set, which drops the magnets",
    "65E8": "the magnet routine: while its counter at 0141 runs, it steps through the table at 4090 and writes one value at a time",
    "CDD7": "writes 00 when it is called to switch the magnets off",
    "D7E9": "the audit printout: it writes the next character of the buffer at 0A00, but only after bit 6 of control register A at 2801 came up, the flag that a transition on the CA2 input sets. PinMAME raises none, so the wait times out before the store"
  },
  "version": 1
}
```
