# The printer port behind public 37-44

Title and messages were read from the retained frames; the ROM places are addresses only.

```json
{
  "cpu_roms": {
    "jupk_501": {
      "control_a_stores": [
        "STAA at 452A",
        "STAA at 4532",
        "STAA at 5DC9",
        "STAA at 5DD3"
      ],
      "crc32": "d25f09c4",
      "index_loads_reaching_port_b": [],
      "member": "jpcpua.501",
      "port_b_stores": [
        "STAB at 453A",
        "STAA at B2C7"
      ]
    },
    "jupk_513": {
      "control_a_stores": [
        "STAA at 4538",
        "STAA at 4540",
        "STAA at 5D89",
        "STAA at 5D93"
      ],
      "crc32": "9f70a937",
      "index_loads_reaching_port_b": [],
      "member": "jpcpua.513",
      "port_b_stores": [
        "STAB at 4548",
        "STAA at B2B8"
      ]
    },
    "jupk_600": {
      "control_a_stores": [
        "STAA at 4538",
        "STAA at 4540",
        "STAA at 5D89",
        "STAA at 5D93"
      ],
      "crc32": "b1cfc259",
      "index_loads_reaching_port_b": [],
      "member": "jpcpua.600",
      "port_b_stores": [
        "STAB at 4548",
        "STAA at B2B8"
      ]
    },
    "jupk_g51": {
      "control_a_stores": [
        "STAA at 452A",
        "STAA at 4532",
        "STAA at 5DC9",
        "STAA at 5DD3"
      ],
      "crc32": "d25f09c4",
      "index_loads_reaching_port_b": [],
      "member": "jpcpua.501",
      "port_b_stores": [
        "STAB at 453A",
        "STAA at B2C7"
      ]
    }
  },
  "cpu_roms_not_held": [
    "jupk_305",
    "jupk_307"
  ],
  "format": "jurassic-park-printer-port",
  "game": "jupk_513",
  "library_sha256": "8044e4dfbcd66dd2d686075f2b942d8c60c4a04899c603d2d67a9b2ff6103cd5",
  "pinmame_revision": "46e1a01a0f73dc5ce163d98db1ae435883ecc450",
  "print_routine": {
    "character_loop": "B297",
    "driver": "jupk_513",
    "entry": "B280",
    "reading": "The routine empties a text buffer at 1200 one character at a time. Before each character it polls bit 6 of PIA 2's control register A (2801), the flag a transition on the CA2 input sets, for up to 65536 passes. Only when the flag is up does B2B8 write the character to port B. When it never comes, the routine leaves through B2CD, which puts another message on the display, without writing the port. The other store to the port's address, at 4548, is the power-up set-up of the PIA: control register B still selects the direction register there, so FF makes all eight lines outputs and leaves their data at 00."
  },
  "run": {
    "fourth_line_after_start": [
      {
        "first_snapshot": "Adjustment 53: press Start to print (held)",
        "fourth_line": "PRESS START TO PRINT",
        "pixel_sha256": "7ae7a0afa874bf4b0cba30f4df0cee655db9a946181c9b4bd07ba7b3fc4f2621"
      },
      {
        "first_snapshot": "Adjustment 53: press Start to print, wait 1",
        "fourth_line": "TRANSMITTING DATA",
        "pixel_sha256": "3816d9d876224fee0709b336e392233ee139058986989f3bb8b82268510e57e4"
      },
      {
        "first_snapshot": "Adjustment 53: press Start to print, wait 4",
        "fourth_line": "CHECK CONNECTIONS",
        "pixel_sha256": "976a29370e2fcbf6d73cdf0d12915078c336892be71cc51360f5dd693ef8677c"
      }
    ],
    "manifest_sha256": "188973ac2fce10e21c3b0868b3269951013aed59d63d6252202a43e0eae28311",
    "page": [
      "-ADJUSTMENT-",
      "53",
      "PRINTER INTERFACE"
    ],
    "printer_lines_that_moved": [],
    "raw_sha256": "ce7cb19481f5543e1299ec4ad26253f6a6dacb2df6d30c854720a3b4d35f89ce",
    "scenario": "tools/harness-scenarios/data-east/jupk-513-printer-interface.json",
    "scenario_sha256": "5df0e2e2ebfd6640523263a7c2811face17db766e5ea79a6d069c6cbc51dec33",
    "solenoids_that_moved_in_the_run": [
      11
    ],
    "start_presses": 2
  },
  "version": 1
}
```
