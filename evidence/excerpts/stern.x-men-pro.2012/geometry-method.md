# Exact Pro VPT coordinate recovery and its limits

The known-working XMen FS (physmod5).vpt is 25,464,832 bytes, SHA-256 00784b76eb35991d4bb4b13939862f67506f06cb017426668d57a66ded8829d8. The original and its old extracts stay unchanged.

7-Zip 22.01 reads its Compound container without entering VPXTool's failing legacy image parser. Command: `7z x -o<new-output> <exact-vpt>`. The retained extraction `external:pinmame-vpx-sources/stern/x-men-pro-2012/extraction/7zip-22.01-20261106` contains 1,940 raw streams, 24,518,088 bytes. The official `tools/build_external_evidence_manifest.py --game xmn_151` manifest is a10a88327cc1133e613b440c432448a47d45e3dcbf79b40ae5f7cf0cb951c386. All streams were compared byte-for-byte with the independently retained OpenMcdf extraction. Equality verifies container extraction, not a full semantic parse.

`tools/xmen_pro_vpt_geometry.py` reads bounded BIFF record lengths, one explicit UTF-16 NAME, direct binary32 VCEN centers, Surface DPNT/VCEN points and explicit TMIN lamp numbers. It rejects malformed framing, missing/duplicate fields, non-finite coordinates, missing/extra GameItem streams, ambiguous names and any changed raw manifest. Three VP9 Decal/font streams remain opaque and cannot be anchors. Other record payloads are not interpreted; no primitive origin or parser default is accepted as geometry.

GameData explicitly gives 1,702 items and bounds LEFT=0, TOPX=0, RGHT=959, BOTM=2162. Its embedded CODE payload is 42,442 bytes, SHA-256 90cd88f121798f7c91ba738713c2aae99784751637380beb864ee3e2bcde25cb, exactly matching both retained script extracts. Selected coordinate fields are portable in `tools/seeds/stern/x-men-pro-2012-vpt-geometry.json`; external-root verification reparses the raw streams and compares the whole selected result.

The script calls vpmMapLights GoodLights but sets UseLamps=0 and uses its own ChangedLamps/FadeL N,lN,lNa loop. This explicit loop supplies the controlling address. Copied TMIN=52 on all eight character-ring lights and TMIN=100 on the three bumper lights are not their runtime identities. The two layers `lN` and `lNa` draw one lamp. A light's point is its centre divided by 959/2162; a wall's is the mean of its own drag points, except that one tip of a lane guide uses a single drag point. These points are the frame and the controls of the position register; no record coordinate is taken from them.

VPXTool git:v0.33.3 still fails its full image extraction with exit 101; the old failure evidence remains intact.
