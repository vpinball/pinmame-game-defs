# VPinMAME gts3.vbs: named addresses

Source: `gts3.vbs` ("Last Updated in VBS v3.61"), the script library the known-working script loads with
`LoadVPM "01560000", "gts3.VBS", 3.26`; retained as `review-artifacts/vpm-script-libs/gts3.vbs` (SHA-256
`66c329fa86e97d2f10a8036a9a6527be6a67ce59bb3591962aa1c8a9da101314`).

| Line | Text |
| ---: | --- |
| 21 | `Const GameOnSolenoid = 32` |
| 23 | `Const swCoin1       = 00` |
| 24 | `Const swCoin2       = 01` |
| 25 | `Const swCoin3       = 02` |
| 26 | `Const swCoin4       = 03` |
| 27 | `Const swDiagnostic  = -8` |
| 28 | `Const swTilt        = -7` |
| 29 | `Const swSlamTilt    = -6` |
| 31 | `Const swLRFlip      = 141` |
| 32 | `Const swLLFlip      = 143` |
| 33 | `Const swURFlip      = 145` |
| 34 | `Const swULFlip      = 147` |
| 38 | `Private swGTSInitialized, swStartButtonX : swGTSInitialized = False` |
| 69 | `If swStartButton = 4 Or Err Then swStartButtonX = 4 Else swStartButtonX = swStartButton` |
| 76 | `.Switch(swLLFlip) = True : vpmKeyDown = False : vpmFlips.FlipL True` |
| 82 | `.Switch(swLRFlip) = True : vpmKeyDown = False : vpmFlips.FlipR True` |
| 93 | `Case StartGameKey    .Switch(swStartButtonX) = True` |
| 108 | `.Switch(swLLFlip) = False : vpmKeyUp = False : vpmFlips.FlipL False` |
| 114 | `.Switch(swLRFlip) = False : vpmKeyUp = False : vpmFlips.FlipR False` |
| 121 | `Case StartGameKey    .Switch(swStartButtonX) = False` |
