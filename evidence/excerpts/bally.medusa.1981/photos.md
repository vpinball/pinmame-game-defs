# Medusa physical photo inspection

Verified [IPDB machine 1565](https://www.ipdb.org/machine.cgi?id=1565), Bally
Medusa, model 1245. The live identity page distinguishes September 1981
manufacture from the February 4 project date. Retained identity snapshot:
`ipdb-identity.json`, SHA256
`7b132ecab48274bd927901fc7cbc7bb2ccc2ec2561fe9d2abec20afac5c24166`.

Acquired and visually inspected on 2026-10-29. Original photographs remain
outside Git under `pinmame-review-artifacts/bally.medusa.1981/photos`.
The canonical external manifest SHA256 is
`d4ac7a2c9a1fa9406bd2bc8b2633a287f14ec6fc2ef6b5b53047569955843ddd`.

## IPDB originals

For each row the photo page is `https://www.ipdb.org/showpic.pl?id=1565&picno=N`
and the direct resource is `https://www.ipdb.org/images/1565/RESOURCE`.
The filenames preserve both identifiers. Acquisition began 11:34:24 UTC.

| N | Resource | Credit / inspected view | Retained SHA256 |
| --- | --- | --- | --- |
| 11397 | image-10.jpg | Frank Ersfeld; playfield feature display | f70e64560c57af3f4ad7c69550d7f232a32c873cfc05e245b3f0fe63cd1b24b1 |
| 11398 | image-11.jpg | Frank Ersfeld; illuminated translucent flippers | 2a1b90987418794b1277454aacbb9f3836cb10cd0013d6188433d3bbd84daf4c |
| 33466 | image-24.jpg | Philippe Thibault; zipper assembly underside | bea929154e0a7c87a1b49fd7b113ae5e8e4fd6ce801ae57d2c47b3f0ee259c3b |
| 52777 | image-33.jpg | Mark Steinman; full playfield | 3b7af3a72af9ed6cd7455a9c875bf499806f07b56e3caba5f06b278308062796 |
| 52778 | image-32.jpg | Mark Steinman; upper playfield | 504e0fcb7239b0127d9acf2b9621b12d907de967376dd0a1921630fe90a5a250 |
| 52779 | image-31.jpg | Mark Steinman; lower playfield | e60612a6751b7943ca161bd73c8fd3486490332f556d0720b765777fd16b9df2 |
| 76084 | image-48.png | Mike Mahaffey; NOS playfield section | 86b818c8af367f148302ada8128f6c1c069a18db9b26ee50e294b49c1cca4a55 |
| 76085 | image-49.png | Mike Mahaffey; NOS playfield section | 1e2efec3a6de2802767a7a927a924a68fcb19b2aa8e829a410723c3caa23fa96 |
| 76086 | image-50.png | Mike Mahaffey; NOS playfield section | 85270e01b6e354e2101ec9a78f8dd8b20b0228ef26527ac6354f965cb35512d3 |

The zipper underside confirms the two actuators and linked upper flippers
shown in the assembly drawing. These pictures do not identify the MPU matrix-41
leaf stack or show the whole underside; `photos-pinside.md` does both. Front views support
feature-display and translucent-flipper construction, not bulb quantities.

## Pinside gallery

Checked [Medusa gallery](https://pinside.com/pinball/machine/medusa/gallery).
All 42 gallery thumbnails were retained, indexed by stable image ID with
the exact original and thumbnail imgproxy URLs in `pinside-photo-index.json`,
and visually inspected in `pinside-contact.jpg`. Four originals were opened:

| Image ID | Inspected view | Retained SHA256 |
| --- | --- | --- |
| 4513809 | Backbox with front removed | b3210cf7e34c974d301dc8e99ec1d8c8878d6f60ce46e09bd265443c686c9c81 |
| 2218359 | Coin door underside | 5d928946daa2326b6ab2a25eb05b032199683204c7aab92e0a7d2c97e7078f5f |
| 2218350 | Playfield top view | 592cf153fa310a44b8bb95c53be1d5c05902486d5bdcf46549d37668a7f34f71 |
| 2218348 | Playfield top view | 2930c3bfa6a507329778890aa52c5eadf86c9979ff636d7ddf0b1c97690b7b92 |

The apparent underside thumbnail is the coin door, not the playfield. The
checked gallery supplies no complete socket survey and no clear A9J3-11 harness
trace; the later photographs in `photos-pinside.md` do. No picture here supplies wiring, quantities, contact
polarity, or socket centers absent from the game's electrical evidence.
