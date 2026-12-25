# Hidden Million and Million Plus flashlamp placements

Method: visual review of photographs of real undersides, and solved cameras. Transcribed and reviewed by the repository curator, 2026-12-25. This is derived factual evidence; the photographs themselves stay outside the repository.

Factory operations pages 72 and 73 name two bulbs on each of circuits 04C and 08C: the raised ramp dome and Million on 04C (public 28), Million Plus and Compass on 08C (public 32). The leaders of the factory drawing end on the insert features and do not locate the bulbs. The table's f128 and f132 effects and its insert helpers are not socket geometry.

| Public output | Bulb | What the position is | Normalized position | Height below the playfield |
| --- | --- | --- | --- | --- |
|28|Million, separate from its ramp dome|centre of the circle that the rounded end of the glass outlines|(0.525,0.331)|14 table units|
|32|Million Plus, separate from Compass|point on the glass's axis halfway between the holder's face and the centre of its rounded end|(0.619,0.355)|29 table units, taken from the holder's face|

Both bulbs lie flat below the wood in a black wedge holder, over the amber triangle of Million and the red triangle of Million Plus. The coordinates are those of the 952x2164 table.

## Photographs and controls

The cameras are solved from openings, T-nuts and screw holes of the wood itself. Their places come from a photograph of the stripped playfield of the stock machine, `primary-google-selected/under-bare.jpg` (4032x2268, SHA-256 `65d1725bd5f015ae346355da9e43e9cff7329ac37c5263c13a74f38305030ef2`), which shows the same cracks and knots as the two stock photographs. Eighteen table objects register that board; left out one at a time they are met within .009.

| Photograph | Controls | Largest miss in pixels |
| --- | --- | --- |
|stock machine, from its left|20|12|
|stock machine, from its right|23|9|
|second machine, before its lamp loom (post 6093)|27|3|
|second machine, with its lamp loom (post 6112)|25|3|

## Reads

- Million shows its rounded end on all four photographs. The stock pair alone puts it at (.525,.332), all four at (.525,.331).
- The glass of Million Plus is behind the loom on the stock photographs. Its holder shows on the stock machine from its right and on both photographs of the second machine. These three locate the middle of the holder's face at (.627,.358), 29 units below the wood. The glass leaves the holder along the holder's own axis, so its height is taken from there, and each photograph of the second machine then gives its place by itself: (.619,.355) and (.619,.354).
- Two sets of reads were made. The second reader saw only enlarged crops with a pixel grid and one sentence per point. The two sets differ by up to 9.2 pixels on the 4032-pixel photographs and by up to 5 on the 2048-pixel ones.

Every camera was solved again for every focal length, with and without distortion, until the residual of its controls grew by 10 %. Over all of these lenses, both sets of reads and at least one pixel of read error, Million stays within .006, the holder's face within .004 and Million Plus within .006 of its place. The two photographs of Million Plus stay within .011 of each other. The limit is .015.

An earlier version of this seed fitted the same photographs to fewer and coarser controls and put the bulbs at (.527,.331) and (.616,.352). With those controls the places moved by up to .042 when the lens changed.

Identity: the factory location list names Million on 04C and Million Plus on 08C, and the other flashlamps are accounted for separately. On the stock machine the striped black and grey feed of 08C enters the Million Plus holder. No wire colour is claimed for Million, whose feed is hidden by the loom.

The crops, both sets of reads and the control reads are in `external:pinmame-review-artifacts/whirlwind-20261225-bulb-cameras`, with a manifest whose digest is in the seed. The seed is `tools/seeds/williams/whirlwind-1990-hidden-bulbs.json`.

## Exact photographs

- `parent-google-rear-early/selected-originals/million-upper-left.jpg` (4032x2268), SHA256 `b52c102153f2e37c3f1e1368cc290b645291185e38716cf769d758f59c4db092`, acquired `2026-11-07T04:49:50.759907+00:00`. Original: https://lh3.googleusercontent.com/pw/AP1GczNK8b9XhKIKSwKtT8-E0FwwMaQLMpta7i5iyrIfVPv_HiS2BQqEMwTthCbl3IsIDZ1p0ncUEUiEkL0dVf-01e7rrT64DMoF0LCQxSoujORKVI3IwRU=s0-d-ip . Page: https://photos.google.com/share/AF1QipNzrJHgP9BLLB02wpWCcNedqbYrZ-7gK-thqLpWC58RAPj1LI-ce-oyUNx3vEoz2Q/photo/AF1QipNG_aRqzSpyrxX3hcvWKEhUZPVj2puLBNyMvRAB?key=RXlKRjZlVGlyZ0x6T1FEUUFhR2U4eTdsNjBjR2h3 .

- `parent-google-rear-early/selected-originals/million-upper-right.jpg` (4032x2268), SHA256 `91e13f8fb1db19a8ff3b6bbfebadf611c3b633764af200db119f5adc2b90b773`, acquired `2026-11-07T04:49:50.760407+00:00`. Original: https://lh3.googleusercontent.com/pw/AP1GczOMsY1TahnsF92oOmjnufL-O58JDPa3Ls6VL2c3nfmPKudimXlwknv2PmtXDbzKcViSi_xtpJNGVvWZDsE6xu1ej3w5fp3HepewGQgRkyI_nYYNYv0=s0-d-ip . Page: https://photos.google.com/share/AF1QipNzrJHgP9BLLB02wpWCcNedqbYrZ-7gK-thqLpWC58RAPj1LI-ce-oyUNx3vEoz2Q/photo/AF1QipNBDOgqbRkYPMfFEmRhVVjKgAkZE9H0764BBHRh?key=RXlKRjZlVGlyZ0x6T1FEUUFhR2U4eTdsNjBjR2h3 .

- `parent-club-stage-originals/post6093-00.jpg` (2048x1536), SHA256 `01f96fb4fa2a8681fbc880c420e526a0e1d7b3279df2db5991b4b7aba0d130d9`, acquired `2026-11-07T03:43:06.406700+00:00`. Original: https://o.pinside.com/d/3c/d7/d3cd703b073500cf388fc96ebb57bd2ba0b66d3a.jpeg . Page: https://pinside.com/pinball/forum/topic/whirlwind-club-members-only/page/122 .

- `parent-club-stage-originals/post6112-00.jpg` (2048x1536), SHA256 `965767c1d2e2f851205a15c07732df48b34af3717320ab680579f0422204f37e`, acquired `2026-11-07T03:43:06.408161+00:00`. Original: https://o.pinside.com/7/11/c4/711c4a8eb3ae59a337432a491d456b6856048dc3.jpeg . Page: https://pinside.com/pinball/forum/topic/whirlwind-club-members-only/page/123 .

Post numbers 6093 and 6112 are places in the thread, not global post identifiers.
