# Pharaoh (Williams, 1981) — Identity

## IPDB machine 1778 (`ipdb-1778.html`, Wayback capture 2025-12-04)

- Title: Pharaoh
- Manufacturer: Williams Electronics, Incorporated
- Date of Manufacture: May, 1981
- Model Number: 504
- MPU: Williams System 7
- Type: Solid State Electronic (SS)
- Production: 2,500 units (confirmed)
- Notable Features: Flippers (4), Slingshots (3), 3-bank drop targets (4), Kick-out holes (2), Captive ball (1), Magna-Save (2), Multiball (2), Two-level playfield.
- Design by: Tony Kraemer; Art by: Seamus McLaughlin; Sound by: John Kotlarik; Software by: Chris Omarzu.
- Linked IPDB documents: `Williams_1981_Pharaoh_Instruction_Booklet.pdf`, `Williams_1981_Pharaoh_Manual.pdf`, `Williams_1981_Pharaoh_Game_ROM_L_2.zip`.

## OPDB snapshot (`latest-opdb.json`)

- Group `G41vn`: Pharaoh.
- Machine `G41vn-MD1jB`: Pharaoh, Williams, manufactureDate `1981-05-01`, IPDB `1778`.

## Pinned PinMAME source (`src/wpc/s7games.c` at `46e1a01a`)

```c
/*--------------------------------
/ Pharaoh - Sys.7 (Game #504)
/--------------------------------*/
INITGAMEFULL(pharo,s7_dispS7,0,0,16571, 20,24,44,0,0,0)
S7_ROMSTART8088(pharo,l2, "ic14.716",   CRC(cef00088) SHA1(e0c6b776eddc060c42a483de6cc96a1c9f2afcf7),
                          "ic17.532",   CRC(bb571a17) SHA1(fb0b7f247673dae0744d4188e1a03749a2237165),
                          "ic20.716",   CRC(dfb4b75a) SHA1(bcf017b01236f755cee419e398bbd8955ae3576a),
                          "ic26.716",   CRC(2afbcd1f) SHA1(98bb3a74548b7d9c5d7b8432369658ed32e8be07))
S67S_SOUNDROMS8(          "sound12.716",CRC(b0e3a04b) SHA1(eac54376fe77acf46e485ab561a01220910c1fd6))
S67S_SPEECHROMS0000(      "speech7.532",CRC(e087f8a1) SHA1(49c2ad60d82d02f0529329f7cb4b57339d6546c6),
                          "speech5.532",CRC(d72863dc) SHA1(e24ad970ed202165230fab999be42bea0f861fdd),
                          "speech6.532",CRC(d29830bd) SHA1(88f6c508f2a7000bbf6c9c26e1029cf9a241d5ca),
                          "speech4.532",CRC(9ecc23fd) SHA1(bf5947d186141504fd182065533d4efbfd27441d))
S7_ROMEND
#define input_ports_pharo input_ports_s7
CORE_GAMEDEF(pharo,l2,"Pharaoh (L-2)",1981,"Williams",s7_mS7S,0)

S7_ROMSTART8088(pharo,l2b,"ic14.716",   CRC(cef00088) SHA1(e0c6b776eddc060c42a483de6cc96a1c9f2afcf7),
                          "ic17.532",   CRC(bb571a17) SHA1(fb0b7f247673dae0744d4188e1a03749a2237165),
                          "ic20.716",   CRC(dfb4b75a) SHA1(bcf017b01236f755cee419e398bbd8955ae3576a),
                          "ic26.716",   CRC(2afbcd1f) SHA1(98bb3a74548b7d9c5d7b8432369658ed32e8be07))
S67S_SOUNDROMS8(          "sound12.716",CRC(b0e3a04b) SHA1(eac54376fe77acf46e485ab561a01220910c1fd6))
S67S_SPEECHROMS0000(      "speech7f.532",CRC(3472255e) SHA1(fb7d9613eead268af43f4c8066e9f4e5d60cf49f),
                          "speech5.532",CRC(d72863dc) SHA1(e24ad970ed202165230fab999be42bea0f861fdd),
                          "speech6.532",CRC(d29830bd) SHA1(88f6c508f2a7000bbf6c9c26e1029cf9a241d5ca),
                          "speech4.532",CRC(9ecc23fd) SHA1(bf5947d186141504fd182065533d4efbfd27441d))
S7_ROMEND
CORE_CLONEDEF(pharo,l2b,l2,"Pharaoh (L-2 Tomb Sound Fix MOD)",2019,"Williams",s7_mS7S,0)
```

## Retained Williams documents

- Instruction Booklet `16P-504-103`, Game No. 504, June, 1981 (13 PDF pages).
- Instruction and Drawing Set `16P-504-101`, Game No. 504, June, 1981 (42 PDF pages).
