# Iron Man (Stern, 2010)

Coverage: **author-ready - complete physical I/O inventory, PinMAME bindings, wiring, mechanism causality, original-versus-Vault boundary, and recreation behavior validated; of the two reflectors above the slingshots the left one is placed at its fixed mounting**

## Identity and evidence precedence

This is the original 2010 Iron Man physical product, IPDB 5550, model I-00B3. It covers `im_100`, `im_110`, `im_120`, `im_140`, `im_160`, `im_181`, `im_182`, `im_183`, `im_185`, and `im_186`; firmware catalog years through 2020 do not change the playfield's 2010 construction. PinMAME roots the family under the Vault driver for software lineage, but that does not turn these ROMs into the 2014 reissue. The proven VPW script is runtime ground truth, the official service/parts manuals control physical construction and wiring, and PinMAME controls transport/display metadata.

## Original versus 2014 Pro Vault Edition

Both products use the same logical switch, Q-output, lamp, GI, DMD, and custom-mechanism map, and Stern states code 1.86 applies to both. The original uses its 2010 wood/cabinet/backbox treatment, incandescent insert/GI/flasher construction, earlier multi-piece auto-launch and toy assemblies, and original cabinet/speaker art. Do not project the Vault Edition's LED modules, strengthened one-piece Iron Monger/War Machine/Whiplash toys, brushed-aluminum cabinet art, red T-molding, modern metal/wood backbox, or current one-piece auto launcher backward. PinMAME's prefix-wide LED output typing is emulator metadata and is not evidence that the 2010 machine shipped with LEDs.

## Ball path, trough, and shooter

Four balls initialize on trough switches 18-21. Jam opto 22 sees an ejecting ball and output 1 serves it toward shooter-lane switch 23. The shooter supports the manual plunger and output 2 auto launch. Switch 10 is the War Machine capture opto; output 5 kicks that ball back into play. Main route sensors are orbit rollovers 7/9, spinners 11/13/14, ramp entrance/exits 12/43/37/49, top lanes 38/39, returns/outlanes 24/25/28/29, and the seven fixed Iron Man targets 33-36 and 40-42. The VPX trough routine's pulse of switch 15 is only a table workaround: physical switch 15 is Tournament Start.

## Iron Monger and magnets

Iron Monger is a moving collision assembly, not a cosmetic animation. Output 19 toggles travel between switch 1 down and switch 3 up; shoulder/legs targets 4-6 move with it and become unavailable below the playfield. The proven table uses a 240-unit range over 62 update steps, which is useful initial tuning. Output 3 is the strong non-centering Iron Monger magnet. Output 4 is the separate Whiplash magnet by targets 47/48. Apply real force to a steel ball and retain moving target/collision geometry; do not teleport the ball or set endpoint switches before travel completes.

## Posts and standard devices

Output 6 commands the orbit up-post and output 12 the center-lane up-post; both are unsensed and must change physical collision state. Flippers use outputs 15/16 with public button/EOS pairs 84/83 and 82/81; EOS contacts are normally closed. Pops pair 9/30, 10/31, and 11/32. Slings pair 17/26 and 18/27. Output 8 is an optional 16 VAC shaker on RED-WHT/J17-P7: the manual's Q8 table prints 50 VDC, but its transformer/I/O schematics prove the 16 VAC secondary. Q7, Q13, and Q14 are unpopulated. Q24 is the manual's optional 5 V device/coin-meter channel even though the proven VPW table includes address 24 in its SetLampMod flasher block; physical service construction governs, so do not add a stock Q24 playfield flasher.

## Lamps, flashers, and controller capacity

Lamp addresses 1-63 are populated, 64-72 are unused, 73/79/80 are hidden clear #555 row-10 bulbs, and 74-78 are unused. Address 55 has quantity two and Q20-23/Q25-32 carry explicit physical quantities, including the two Q31 lower-left-ramp emitters. Those multiplicities are documented cross-edition inferences from the same logical/playfield layout: the numbered callouts are in the 2014 Vault location maps and the exact working table is the Vault VPW, while the 2010 parts book does not number lamp or coil addresses. The original parts drawing shows unnumbered twist-lock sockets over the playfield underside; population of 73/79/80 is likewise a documented cross-edition inference from that construction, Stern's shared-code compatibility, and the later service grid rather than a numbered 2010 callout. Preserve original incandescent construction for every shared emitter, and bind lamp matrix 1-80, GI 0, synthetic game-on 33, explicit unused auxiliary compatibility addresses 51-66, and the 128x32 four-bit DMD. Public solenoids 34-36 are legacy aliases of game-on 33 and are not physical outputs.

## The two reflectors above the slingshots

Both parts lists name two light reflectors (Vault manual page 36: item 7, `545-5409-01`, with retaining clip `535-1532-00`; 2010 parts book page 25: item 5, silver plastic), but neither shows how they are turned. They were measured on photographs of one machine of each edition (`tools/aimed_lamps.py`):

- Left slingshot reflector: held by a bracket on a post, so it can be turned. It was measured on 2 machines, up to 0.025 apart by the second reader and 0.022 by the first; the limit is 0.025. The bulb at (0.271, 0.662) is the middle of these machines, and they stand 0.011 (machine 2010), 0.011 (machine 2014) from it. Each machine is seen on one photograph only, so the height of 120 VPX units is an assumption. Another choice of controls moves the places and the distances by about 0.002. Over every lens that the photographs' controls allow, the machines can be 0.028 apart, beyond the limit. The placement is therefore not the bulb but the lamp's fixed mounting, a projection of the emitter: the screw that fastens its bracket to the post, at (0.23, 0.691), which doesn't move when the lamp is turned. Two readers put it up to 0.004 apart on 2 machines. Over every lens that the photographs' controls allow it lies up to 0.005 from the placement with the two readers' own points, which decides, and up to 0.006 with all reads moved the worst way at once. At any height from 90 to 150 VPX units the machines are at most 0.009 apart and 0.011 from the placement, which is taken at 120. The bulb lies 0.043 (machine 2010), 0.059 (machine 2014) from the placement.
- Right slingshot reflector: held by a bracket on a post, so it can be turned. It was measured on 2 machines, up to 0.005 apart; the limit is 0.025. The place (0.74, 0.673) is the middle of these machines, and they stand 0.002 (machine 2010), 0.003 (machine 2014) from it. Each machine is seen on one photograph only, so the height of 120 VPX units is an assumption. Another choice of controls moves the places and the distances by about 0.002. So its own place counts. Over every lens that the photographs' controls allow it lies up to 0.005 from the placement with the two readers' own points, which decides, and up to 0.006 with all reads moved the worst way at once. At any height from 90 to 150 VPX units the machines are at most 0.006 apart and 0.011 from the placement, which is taken at 120. The screw at its lower end is at (0.768, 0.701), up to 0.003 apart on 2 machines.

A second photograph of each machine, taken from another side, would measure the height. No factory picture shows how the reflectors were turned, so aim them as you like.

## Author construction checklist

- Build the four-ball trough, manual/auto shooter, War Machine capture/kickback, motorized Iron Monger with moving collision targets and both endpoints, both non-centering magnets, two unsensed up-posts, two ramps, orbit/spinner network, fixed target banks, flippers, pops, slings, and optional shaker.
- Initialize trough switches 18-21 and Iron Monger down switch 1. Preserve EOS polarity, actual motor endpoint timing, ball occupancy, and collision gating.
- Bind every explicit matrix/dedicated/DIP input, Q1-Q32, game-on 33, unused auxiliary capacity 51-66, lamp 1-80, GI 0, and DMD. Keep unused and optional channels explicit.
- Use the proven VPX script when runtime behavior is ambiguous, but use the 2010 parts book for original construction and the 2014 manual only for the shared logical/wiring map.

## Ordered VPX search and shared-layout reconciliation

Search was performed in the required order: `Visual Pinball/Tables`, `Visual Pinball/Tables Archive`, VPinball Universe, then VPForums. Every retained candidate was inspected with `vpxtool git:v0.33.3` using `romname`, `info show`, readable script extraction, and normalized candidate extraction. The complete portable register is `evidence/vpx/source-candidate-register/stern/iron-man-2010.json`; scripts and candidate reports are retained under `evidence/vpx/`.

The local temporary `im2_160` table and JP's community Armored Adventures retheme remain rejected. The local VPW and archive files are explicit Vault products and remain ineligible as standalone proof of original construction. The VPU Siggi table and both authenticated VPF downloads identify the physical Stern 2010 product. The VPF lineage explicitly says its positions were rearranged according to Iron Man Vault and binds `im_186ve`; Stern separately confirms that 1.86 code applies to both products. A VE suffix therefore proves firmware selection, not physical edition identity.

The official 2010 parts-book assembly drawings on PDF pages 25-26 and the official 2014 numbered switch/lamp/coil maps on PDF pages 17, 19, and 21 show the same two-dimensional playfield device layout. The three original-product VPX candidates independently retain that topology, while their raw render-object centers differ where authors rebuilt lights, moved cosmetic helpers, or collapsed physical emitter clusters. Switch 37 is the clearest conflict: the three raw centers are `(0.970588, 0.256501)`, `(0.912831, 0.059858)`, and `(0.932986, 0.078329)`, while the reviewed manual-reconciled anchor is `(0.915480, 0.092892)`. Canonical positions therefore use the reviewed shared-layout frame, never an average of raw table centers. The content-locked candidate register and retained 309/419/436-point reports make the decision reproducible.

This promotion is deliberately two-dimensional and edition-safe. It reuses only x/y locations for devices whose physical region and controller semantics are shared. Original incandescent lighting, multi-piece toys and launcher, cabinet/backbox construction, and every other 2010-specific physical fact remain sourced from the original parts book. Vault LED modules, one-piece toys, exact edition parts, Z coordinates, heights, and renderer helpers are never projected backward.

## Sources

- `manual.iron-man-original-parts.2010`: official scanned 2010 parts book SHA-256 `0948d154156860d351daa943ab3b5882ef4c86bb42cde630bcd04067ab85ed1a`; organized under the external manual cache.
- `manual.iron-man-vault-edition.2014`: official native-text service manual SHA-256 `20f04adaba96926b74aa91dba7f88024a70012eb601242d18dfb15ed3da1f990`; shared logical tables and wiring are on PDF pages 16-21 and 48-58.
- `vpx.iron-man-vault-vpw-1.0.1`: exact known-working `im_185ve` script SHA-256 `d0d37548468d67aa895121fd6ff82fdacc1d1a301a702c92325fb3ee9d7a89ea` at pinned revision `0c036bb61b4b4e8c778c37559f6795df8cd1521e`.
- `runtime.iron-man-vault.boot-start`: exact-ROM compatible-code trace SHA-256 `2b1f7d59482a7428eaf4413dfa3fdf25a5eccc8bdad5479da5532947cecbdab9`; ROM bytes remain external.
- `evidence/vpx/source-candidate-register/stern/iron-man-2010.json`: deterministic four-tier VPX candidate register with full-table hashes, page identities, decisions, and retained extraction hashes.
- `human-review.iron-man-original-shared-layout.2026-08-04`: fail-closed reconciliation of both manuals, the reviewed Vault geometry, and three original-product candidate reports; licenses no inference beyond normalized 2D shared layout.
- `photos.iron-man.2026-12-25`: Photographs of one Vault Edition machine (Pinside market ad 223611, https://pinside.com/pinball/market/classifieds/ad/<number>) and of one original machine (picture 31 of the Pinside gallery of Iron Man), retained under review-artifacts/iron-man-vault-edition-2014/photographs-spotlights/; sources.json there gives the address of each and manifest.json its SHA-256.
