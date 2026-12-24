# Jungle Lord (Williams, 1981) — Identity

## IPDB machine 1338 (`ipdb-1338.html`)

- Title: Jungle Lord; IPD No. 1338; February, 1981; 4 players
- Manufacturer: Williams Electronics, Incorporated (1967-1985)
- Model Number: 503
- MPU: Williams System 7
- Type: Solid State Electronic (SS)
- Production: 6,000 units (confirmed)
- Theme: Fantasy
- Notable Features: Flippers (4), 3-bank drop targets (2), 5-bank drop targets (1), Kick-out hole (2), Magna-Save, Split-level playfield. "Landing a ball in the kick-out hole releases a ball in a mini-bagatelle located in the upper playfield."
- Design by: Barry Oursler; Art by: Constantino Mitchell, Jeanine Mitchell; Software by: Larry DeMar
- Notes, condensed: the second of the four split-level System 7 games. An early production run of about 100 had a red cabinet; later cabinets are blue with slightly changed tiger art. The colours at the top of the backglass and some playfield art and colours were slightly modified. The word "Magna-save" moved from the right of each magna-save area to inside it. A German collector reports a black cabinet version (April 1981).
- ROMs: Game ROM L-2; Home ROMs Revision 2513 L0 (file removed by request of Planetary Pinball).

## OPDB snapshot (`latest-opdb.json`)

- Machine `G5nkY-MDv88`: Jungle Lord, Williams, manufactureDate `1981-02-01`, IPDB `1338`, 4 players, alphanumeric.

## Pinned PinMAME source (`src/wpc/s7games.c` at `46e1a01a`, lines 134-230)

`INITGAMEFULL(jngld,s7_dispS7,0,0,13982, 12,28,40,0,0,0)`, input ports `s7`, machine `s7_mS7S`, flags 0.

| Driver | Description | Year | Manufacturer | IC14 SHA-1 | IC26 SHA-1 |
| --- | --- | --- | --- | --- | --- |
| `jngld_l2` | Jungle Lord (L-2) | 1981 | Williams | `738ecef807de9fee6fd1e832b35511c11173914c` | `01f8593a926df69fb8ae79260f11c5f6b868cd51` |
| `jngld_l1` | Jungle Lord (L-1) | 1981 | Williams | `2e5b6e35613decbac10f9b99c7a8cbe7f63b6b07` | `60a0670e73f2370d6269ef241b581f5b0ade6ea0` |
| `jngld_nt` | Jungle Lord (New Tricks) | 2013 | A.M. Thurnherr | `6d566578d1f6e445bf66e917699c99e91f4f9aca` | `91778503a9402b073b4066c386b00dd447a3e740` |
| `jngld_ntl2b` | Jungle Lord (New Tricks L-2beta) | 2021 | idealjoker | `eea9fdf3bb01d11e7c5fa5134d76ecd2b69541f6` | `9969f4982df84dc6629d77b9d7196268eddf6b75` |
| `jngld_ntl2` | Jungle Lord (New Tricks L-2) | 2022 | idealjoker | `738b6d39aad4d197eb9f5144fa843474514ee50a` | `0bc0c5201f5640736f5cf86564101d07cf377f60` |
| `jngld_ntl3` | Jungle Lord (New Tricks L-3beta) | 2022 | idealjoker | `47e495519ad85c1fe376d610025ead46dc4e736c` | `81ccabc15129c0b4cdff4229327e9782c4173056` |

Every set shares the other six images:

| Image | SHA-1 |
| --- | --- |
| `ic17.532` | `fb0b7f247673dae0744d4188e1a03749a2237165` |
| `ic20.716` | `bcf017b01236f755cee419e398bbd8955ae3576a` |
| `sound3.716` | `521d4cdfb0ed8178b3594cedceae93b772a951a4` |
| `speech7.532` | `f9151bdfdefd5c178ca7eb5122f62b700d64f41a` |
| `speech5.532` | `c05f48bb07085683de469603880eafd28dffd9f5` |
| `speech6.532` | `5b3e743eac382d571fd049f92ea9955342b9ffa0` |

Comments beside the later sets:

- `jngld_ntl2b`: rev. 23.
- `jngld_ntl2`: fixes for a couple of light problems and corrected EPROM checksums; "rev. 33?".
- `jngld_ntl3`: a beta, still in progress when its author sold the machine; L-O-R-D lamps on memory and a Multi-Ball jackpot shot; "rev. 33?".
- Before the 2013 set: some versions may need different or additional lamp mappings, "most likely only the 2013 one though".

## Retained Williams documents

- Instruction Booklet `16P-503-103`, April 1981 (15 PDF pages).
- Parts Supplement `16P-503-110`, March 1981 (23 PDF pages).
- Schematic Diagrams `16P-503-101` (28 PDF pages, an owner's copy with red and blue handwriting); its first pages are the Summary of Features `16P-503-102`.
- A 2-page scan of schematic sheets.
- Instruction card and pricing card (images).
