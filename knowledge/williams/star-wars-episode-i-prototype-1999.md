# Star Wars Episode I (Prototype) (Williams, 1999)

Coverage: **partial: identity, the driver and the Pinball 2000 platform only. No input, output, display or mechanism
inventory is recorded yet.**

This record holds `swep1_040`, which PinMAME calls 0.40 prototype/factory. It was split from the production record
`williams.star-wars-episode-i.1999` because its code belongs to a playfield the production machine does not have.
`tools/curate_star_wars_episode_i.py` writes and checks both records.

## Why the prototype is its own record

- The service tests of 0.40 call switch 66 Upper Saucer, lamp 17B Upper Saucer Arrow and drive 5 Upper Saucer. In 1.50
  the switch is Jets Rollover, the lamp belongs to that rollover, and drive 5 is not used. The production manual prints
  a rollover, its lamp and NOT USED at these three places.
- The other switch, lamp and drive names that the retained tests of both versions show agree, apart from the two flipper
  buttons (D21 and D22), which 0.40 words with "Lower/".
- One retained run plays a ball on 0.40 with the production switches. It starts a game, scores the jets and slingshots
  and goes on to ball 2. After switch 66 the trough coil fires once more than in the same run on 1.50. Both
  runs empty the trough switch almost five seconds after the eject, which can itself upset the serve, so this pulse is
  no proof of the saucer; the names above are.

Every production machine carries this code: it is the fallback copy in the Prism ROMs, which starts when the update
flash is missing. That does not make it a version for the production playfield.

## What a curator must establish next

- Whether a playfield with the upper saucer was built, and how many: photographs, an owner or a Williams document.
  None was found on the Internet Pinball Database page of the production machine.
- Where the upper saucer sits, its assembly and coil, and whether other parts differ from the production playfield.
- The full input, output and display inventory. The production record's addresses are a starting point, and the
  retained 0.40 service tests in `evidence/runtime/p2k/star-wars-episode-i-0-40.json` name each of them.
