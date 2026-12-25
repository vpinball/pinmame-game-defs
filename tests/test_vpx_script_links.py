from __future__ import annotations

import json
import unittest
from pathlib import Path
from urllib.parse import quote


ROOT = Path(__file__).resolve().parents[1]
VPXTABLE_REPOSITORY = "https://github.com/sverrewl/vpxtable_scripts"
VPXTABLE_REVISION = "0c036bb61b4b4e8c778c37559f6795df8cd1521e"
STANDALONE_REPOSITORY = "https://github.com/jsm174/vpx-standalone-scripts"
STANDALONE_REVISION = "15d112648a1b94b9f59eb8b3c335d57283653c50"


# Every retained script whose exact bytes are in one of the curated GitHub
# corpora. Keep this table intentionally explicit: changing a source hash,
# revision, repository, or path requires an evidence review rather than a
# silent link rewrite.
PINNED_SCRIPTS = {
	"840724d25a3a2f9fea5f16dab2595ff6dca496cb55acf6f5f7ff60bea162012c": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Flash (Williams 1979)/Flash (Williams 1979).vbs"),
	"c4ee2f5734dc02f5f56fac6edb511bb5b4c98ef87258c559b7a89527c06b2f88": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Flash (Williams 1979) v600.vbs"),
	"3eab3100fb8bfc84f3f5e5cebf953ccf138c7f3397789700336f584eb74b06fb": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Grand Lizard (Williams 1986) V1.8.5.vbs"),
	"ba11b0567da8d91afb9fe6bf2bc75d42ca914abf2cc6d3a602dc5d10b3fff8f3": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Evel Knievel (Bally 1977) HF 32A v4.0.1.vbs"),
	"565f903273ab1f278c193bd0e749767f4215aee7f148f54004814326ba8be3e0": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Big Hurt (Gottlieb 1995) LW.vbs"),
	"7a035304d9ab0454528897b03f900114c836bd54007175ce8ad74cf18e5ff6c5": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "PBA_BigHurt_004.vbs"),
	"3b4dee007c47816a6fa616dacf5ab5f14a5ebc2d566198b9410a073b41ab7cc2": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Dungeons and Dragons (Bally 1987) v.2.3.1.vbs"),
	"1ff5588730dac03ef57f7f88ec0c721d9ae5ee01f7ee5b4f8cc72f10ca72918a": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Jungle Lord (Williams 1981) w VR Room v2.01.vbs"),
	"b98dfc917b41aadd21ede94ef1ffae263d7974b944476c66dafca2e3153d829b": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Strikes And Spares (Bally 1978) 2.0.vbs"),
	"e1250852097204134e816ff803abf14fd8666633d082bc8682ca75c0545fd129": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Indiana Jones (Stern 2008)-Hanibal-2.6/Indiana Jones (Stern 2008)-Hanibal-2.6.vbs.original"),
	"566edd01d8fccba8f94b6bee9a27c9e7a12b44b89deae31faa9c3ef469283a33": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Atlantis (Bally 1989) w VR Room v2.0/Atlantis (Bally 1989) w VR Room v2.0.vbs"),
	"e83efb8aa658aaf067c09640e1e1b15c0da238278bda2344b2dde269af0f8c6f": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Laser Cue (Williams 1984) w VR Room 2.0.0.vbs"),
	"a82ca9e24ce4bd2d1454213df424edaf7ffd7ab11e5c08f0f3d4fe6425737af8": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "special_audiopan_and_audiofade_patched/Haunted House (Gottlieb 1982) VPW 2.1.1.vbs"),
	"eafdb30a3009065c143e3a385141cef1c50a2a9b66ee08d93a4596dc660a5ab6": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Blackout (Williams 1980) v1.0.1 - SBR34.vbs"),
	"13debf44de2af782740af16617417c395851124f66c4866a649791e58fa04a42": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "special_audiopan_and_audiofade_patched/Gorgar (Williams 1979) v.2.0.vbs"),
	"1853655480d0e3f423dd9a8ad384ea99d47c5687daf4c704c0d7badb01f24b8b": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Blackout (Williams 1980) Mod - S34 v1.1.vbs"),
	"89135c332343e5d7bd8a31498e18268f1afa94a195034a55dd2d7bfc9eab05eb": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Barracora (Williams 1981) w VR Room v2.1.3.vbs"),
	"d02dc6005d28c676b6201ec8435f3f3796ba3a5e608cd6df5ca97dcbbe3db2e7": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Pharaoh (Williams 1981) w VR Room v2.0.3.vbs"),
	"ca7e4764770a67c57b0e4088ad03c14ceb70b7306690cc631b7707bed4f9bc77": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Barracora (Williams 1981) mod v1.3.vbs"),
	"8a310e2e3773312d2f78c4370a1bd032c2aa194c6d3db175f56e252230c4d4f6": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "FirePower II (Williams 1983) 1.1.vbs"),
	"a348a21d346f3f4be38c682a03fe677a8b7b598042dc0a24720c02e6b3765918": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Firepower2v1.1.vbs"),
	"d418424c6fd27be37d57a5a82027fab13f9889c4a6152d53f1c3346db1b88627": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Elektra (Bally 1981) w VR Room v2.0.7/Elektra (Bally 1981) w VR Room v2.0.7.vbs"),
	"25060187b97e5a57499429689be0c247003d26342bed632961d0cd9ba02cfe69": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Gladiators (Premier 1993) v1.1.1/Gladiators (Premier 1993) v1.1.1.vbs"),
	"13b45d7e9a4ead26633cb0dd6ed1adf2e25fdcb0785360b3bcdddc7db5ba45e7": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Gladiators (Premier 1993) v1.0.1.vbs"),
	"092611fc754374d11d032b81b63638b5a2dc2f43464ee6c7c3cd27874c77e5c3": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "special_audiopan_and_audiofade_patched/Mustang (Stern 2014) v1.27.vbs"),
	"1bbcc5873a1db87fe59d1daefbb69b68872cf58f029320a9d7d9410db7c59d97": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Terminator 2 (Williams 1991).vbs"),
	"1c6bc48c74e7bb8e48293152ee226318a9a8dce230bd6b63554f9c92075dbff0": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Batman [The Dark Knight] (Stern 2008) 1.16/Batman [The Dark Knight] (Stern 2008) 1.16.vbs"),
	"dc60101475e01d488f595c893fc471988dd4cf30f7fac13a8b3b96a00022a13c": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Comet (Williams 1985) w VR Room v2.3.vbs"),
	"2222f6be1fcd5598fd4f925e99f936bdcb5f53704420e55d7731048a1a93e377": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Sorcerer (Williams 1985) v4.0.4.vbs"),
	"91e15d488be3f71c40324abbad2612c0b1dbe5f0f9b0813a292b8db1ea3e2ab2": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Space Shuttle (Williams 1984)2.0/Space Shuttle (Williams 1984).vbs"),
	"2441d88ab8aef581fcdef3dd5c0b9523a36feb3ce4afb6133811f1f01b381afb": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "X-Men(ICPjuggla)6-27c.vbs"),
	"a4bf078fa9428dc00909a03271b6db9d05abc6ba9cd780e494ac0f22fb146fb9": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Joker Poker (Gottlieb 1978) 1.1.vbs"),
	"520bf08fdcdf154db3d25ea8b7efb9429a80e51c45a389faad081bf491cc3f9e": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Sinbad_1.0.0.vbs"),
	"7fdee81a82c9800676495c22a15f89e1ea72a847e5c71023fddbcdc502df0572": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Sinbad (Gottlieb 1978) Designone Mod.vbs"),
	"245b996baedb9e0ebb9fb6f986c17feb0d5ede66e214896b08621205d37015bb": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Kiss (Bally 1979) v2.0.0.vbs"),
	"3337481b28144a67f1df3c3650355be91699104930d8b3cc8503e14225a9d4ff": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "special_audiopan_and_audiofade_patched/Star Trek LE (Stern 2013) v1.10.vbs"),
	"37cf4e41a6dc9772968cc8a1b13797e7ffb6f504d7e43cd15a6bb12926e9ae3d": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Funhouse (Williams 1990).vbs"),
	"3398dc8c812b952bfb0ce6ed31fad6ff81657652e7adb062bef2d03b6253ed7e": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Indianapolis 500 (Bally 1995) v1.36.vbs"),
	"4a7276245dd674415909a29f647718880b8e4d44b871ea9eafff2d05f6f63c15": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "kingpin 080715a.vbs"),
	"3ba739ba81a3f1cad3b1a2b3a7cf7ea8db76eaf1baf4998c920f5a3d361c5ef7": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Ripley's Believe It or Not! (Stern 2004) VPWmod v1.3.vbs"),
	"3be5af3f6b05c4f1445c391aab42713bf9e76af87d563bfb061e7bc5daedfd64": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Metallica Premium Monsters (Stern 2013) VPW 2.0.2.vbs"),
	"3d885c099bb54fe2bf67405bb35562b68d775748d7d76192b01f30c133e0ff36": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Spider-Man_VE_2.2.vbs"),
	"6d0de2bcea486250133d52ba042e8eda168756d9061f5c9abd1ca0326736a440": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Kiss (Bally 1979)2.1.vbs"),
	"6d445e52398640bd35a498553bb0ba32f1b9ce23e2964d0694c18ff2e9225650": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "X-Men LE (Stern 2012) VPW v1.0.6.vbs"),
	"6dbde0131a367c643ae87fe511052d28d83ed0cb6b74b87ba731a900678f1849": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Ali-v1.0.1.vbs"),
	"ab44cf364d11bc420c2aa85605ba02a7e0695138e86d08001ddc34ce4b035a36": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "special_audiopan_and_audiofade_patched/The Sopranos (Stern 2005) v1.22.vbs"),
	"c61b0824933bea6f136dcd3b06da8304e175dbfe7b1e88725635dd5e7b053bcc": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "special_audiopan_and_audiofade_patched/bord_probably/Paragon (Bally 1979).vbs"),
	"1016be1239e4fddb0791e77621f9988b4319afb49b3a06b057f939fd0b58484b": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Frontier (Bally 1980).vbs"),
	"51b7c24a7b28417481b858ad2fba2b13021f0cad8c2f0cba7303b0bfef500387": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "South Park (Sega 1999) 1.3/South Park (Sega 1999) 1.3.vbs"),
	"e97088ef82faf82205fbb080dac0f8489370ec03364cedc7d5b3f26bd5b03c3a": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Starship Troopers (Sega 1997) VPW Mod v2.0/Starship Troopers (Sega 1997) VPW Mod v2.0.vbs.original"),
	"cfcf20d26bb30c917cd5b765835df9e0026f49f9c182c4b8548484bf3d433177": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Apollo 13 (Sega 1995) w VR Room v2.1.4.vbs"),
	"d2657cbbbccbb211a5fc815d9eb2ceedb19a4d87b00be26d586824f886647042": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Family Guy 1.0/Family Guy 1.0.vbs"),
	"756dadd23ad0dd8cadd3cb98d25553a27788230cc3f8fe04ee39c7a7effce37c": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Iron Man Vault Edition (Stern 2010) VPW v1.0/Iron Man Vault Edition (Stern 2010) VPW v1.0.vbs"),
	"7bf550806bd87c17417a974ed75b1700885da883e0dce5ce31d7dc7ba6cc094f": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "24 (Stern 2009) v.2.3.1.vbs"),
	"85ea928246dbdf4b59a73e5237b6d248970770d3146381b06a1620c92cba21e8": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Avengers (Stern 2012)4k1.3.1.vbs"),
	"88101e2184729f952d196fdfe5885f9d7e81ec211b7b1b675d724419fcb6a7f1": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "AC-DC Pro Vault-1.0 Lighting Bug Fix.vbs"),
	"8fc8cb6ce0c02af97feb69f3271dce02b5531c79ead4171f614a4bc02614db29": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Avatar (Stern 2012) v1.12 LW_VPUMod.vbs"),
	"969b5a547874f611e55a2cf09dfabcc02f63a816b27e6d459b65f7f6f5298033": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "The Rolling Stones LE (Stern 2011) v1.0.6i.vbs"),
	"cdfcc3981c4ad305d015b067e3c6b1e69b5d654d3622611760bb16d0a3bdf192": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "special_audiopan_and_audiofade_patched/Safe Cracker (Bally 1996) v2.0.0.vbs"),
	"9836e0d43739c39d887672a9ad9b640fb368ab95e0a06f4fda1be005e58dd871": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Goldeneye (Sega 1996) VPW 1.2.vbs"),
	"987b8cae80fbe6cb00c652507fba2eaf422afef8a57852a7e4c59d5b3f9e157b": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Transformers Pro (Stern 2011) v.2.3.1.vbs"),
	"99b7378c66729a6fbf541de0c77a2897536458dc780121e4bc75c76661cb03c5": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Goldeneye VPX (Sega 1996)_Dozer_2.vbs"),
	"9aeca46a17050a0515f882b964cfeb0b51753c14c3e0bdb0397902d02098d2a6": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Beat The Clock (Bally 1985) VPW v1.0.5.vbs"),
	"a75ff1364624bd79469b547591b9448751a9e86c0d66854acfb47e474220e583": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Spectrum (Bally 1981) VPW v1.0.1.vbs"),
	"b478b21272befd41908aa3ef4daf3a90d4838334346718cb4d5fde7f23bb2fc0": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "AC-DC LUCI Premium VR (Stern 2013) v1.1.4.vbs"),
	"bea7f77d66d56d5bb01678c36fd21661ced263728d25f3309f5a1979ecab8995": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Kingpin (Capcom 1996)_Bigus(MOD)3.0/Kingpin (Capcom 1996)_Bigus(MOD)3.0.vbs"),
	"bd6868c93f180c58f6835cccd869c0fa1e28832fea6afc5bb4f9660505908e47": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "The Walking Dead LE Premium (Stern 2014) day 1.1.vbs"),
	"c251128e2dd0cc79a17ae868b244b7550ac6bf4dbb6bea66ca1989fd5be0773d": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Elvira and the Party Monsters (Bally 1989) v1.03.vbs"),
	"38e1e83bd2b6ca8b4720c49591a36d30cb7d0f3863a52668c41fc4d8b1617d08": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Johnny_Mnemonic_1.3.vbs"),
	"c6da231a360a0f062fa5b434d08faca3c1b7b6a5436cc51b5b54dac924e1a3b4": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "JPs Avengers Classic LE (Stern - 2012) v600.vbs"),
	"cf34b7ccad9aa3bac58b0338914315fa97f74479d52914037b42921e113bb237": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Spider-Man_3.0.vbs"),
	"d0d37548468d67aa895121fd6ff82fdacc1d1a301a702c92325fb3ee9d7a89ea": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Iron Man Vault Edition (Stern 2010) VPW v1.0.1.vbs"),
	"d257913fb05fa054bbf15a8605d4b9b3af2887514355784cbfbc5c92a36adfcc": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Tron Legacy LE (Stern 2011) VPMmod v1.1.4.vbs"),
	"e0fdef84892ea8bce6eae179509ac8262f103bac0173c2e822a4fe10aafcf7fa": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "AC-DC Pro-1.0 Lighting Bug Fix.vbs"),
	"ebc3d8bd0b2d982e5817e99e5a23e1b480f87ace8fccacc17cbefe8600abb0ee": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Kingpin (Capcom 1996)1.2.vbs"),
	"f6c3d5ec0aa95bb6c3ac3160b35adff9a6b1c6d282e64e15a3709f426f08949a": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Terminator 2 (Williams 1991) g5k v1.1a.vbs"),
	"02908fc918da9debab8dfcf257d667803d7cab6361e97fd9e24338a356c59553": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Quicksilver (Stern 1980) 1.0.vbs"),
	"485e36dda12e12bd371001e093cfb1280d3f657be96f55892fc2e155b83bf8d0": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "FirePower (Williams 1980) 1.1_Thal_Mod.vbs"),
	"6227ec5440f373b2413d3c2349fbf58c64a612ee9a287d20e5bac09206a2b829": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Star Gazer (Stern 1980) v2.0.0.vbs"),
	"828168766f0dcaf8e9f2bdf197ef8ac4a69550b2f3edc01d39be2832556097d1": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Big Game (Stern 1980) w VR Room 1.5.1.vbs"),
	"89fc207c9329ec69100e5ed88d3fffd510e2bd73eae9de0a62f14ae87c4cf366": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Big Game v1.0.4.vbs"),
	"9dfb664a26dc1f4d7163d8ada0ad2b50870dc3724513dc8c4746794e9661ce91": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "PinBot (Williams 1986) 2.1.1/PinBot (Williams 1986) 2.1.1.vbs.original"),
	"8f3b80424f7376d30c39524ac28992a186741477febe10db09b2ca3a48219bf8": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Black Knight (Williams 1980)/Black Knight (Williams 1980).vbs.original"),
	"0d47d55e2f5cbf6208ace2b01a1beaf30ff0e6e94d51c6712adc17eb282ae9e9": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Space Station (Williams 1987) VPW v1.0.1.vbs"),
	"a255a09f0fcfbf4bb34808f9009c8c3f0dfb7b1c4a173179989e377732068664": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Stars (Stern 1978).vbs"),
	"d4b3487c7ff635e9f62f16160790680412e17ead2d01310b4327429a0c13f5cf": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Stars (Stern 1978)1.0.2/Stars (Stern 1978).vbs"),
	"6c9fb236b2931fc94734143ff7cbeaa45a08e6e19c7c5b0f1963d2f5548be7f1": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Harley Davidson (Sega 1999) v1.19e.vbs"),
	"e101da5130f14724de2e5b55456c6d008b7cd84742a96245f4b0cd131abc3aad": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Harley Davidson (Sega 1999) v1.12/Harley Davidson (Sega 1999) v1.12.vbs"),
	"1849b2eb5d4afca97aabbedb161289f8b619ab2951489553d6a1b49dda2199de": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "The Flintstones (Williams 1994) v1.25.8.vbs"),
	"3a91c538688f724325c1c9ffc988a9c943baa7332131bd60648c1b4e2b632363": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Elvis (Stern 2004) WED SSF Mod.vbs"),
	"1c88e99f0fa1319d5435daf335adee5822154e3306aa18251e44f45611dab3de": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Terminator 3 (Stern 2003) Siggi-TW VLM mod.vbs"),
	"33aaf9c0d4b89d15b57a0295f568f8fcce3381035f0749a9a0cd05981802e8b6": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Terminator 3 (Stern 2003) Hanibal v1.5/VP10-Terminator 3 (Stern 2003) Hanibal v1.5.vbs.original"),
	"6486cf41c8112d9a4dc32463781eabe0aedd4ee6b7ef0016e88364f35b36a7f7": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Adventures of Rocky and Bullwinkle and Friends (Data East 1993) v1.06.vbs"),
	"c61fcaf9d88b05bb85a9652ed324aed464bc851c5567ebd62dfe1aaaa0a88053": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Rocky & Bullwinkle And Friends 1.0.vbs"),
	"3b917d098d2756b7889d63de1e69f54f5f185d9ad6c343dcc3cf2bcbbc00086d": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Cyclone (Williams 1988) v1.5.vbs"),
	"ffec259adb8149d5b4c3424770f04017905c24b069196260da60e975d42a2e72": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Mousin' Around! (Bally 1989) w VR Room v2.1.vbs"),
	"c3b3d0bde70f1aa369cee7e6518f4808cc9c76d762177add3168f7b81ea6c7e3": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Mousin' Around! (Bally 1989) w VR Room v2.1/Mousin' Around! (Bally 1989) w VR Room v2.1.vbs"),
	"ba079814b12d95496cb893954386092009da7aa14c413feebc2e941ebdde8d78": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Nine Ball (Stern 1980).vbs"),
	"53e98ab906854109115f19f4d006f8c7c65c6b9e38cf2446198460733bcddfa8": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Nine Ball (Stern 1980)/Nine Ball (Stern 1980).vbs"),
	"0b0b6727dcf0ba223d0fc4c1a7ab64bfb48e041428bd524e5a9bdd5fdaa24e9d": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Harlem_Globetrotters_1.2.0.vbs"),
	"36acc4976180795f262e0d2bb75868e7447dd7645fcf7ead9629352deb02a54e": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Robo-War (Gottlieb 1988).vbs"),
	"b77b57926bf71470bc41020919ffcb49baca8521a3b95edee7f9415ab1d03c83": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Star Trek 25th Anniversary (Data East 1991).vbs"),
	"67c7f80cb3f4413dee00e16c0d9301f67746fd5716f676e727e60f38c9665926": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Star Trek 25th Anniversary (Data East 1991)1.2.1.vbs"),
	"623a6d96c89590e65c509a6e533e9509ffe0939d8ac1f0604aadc83e2647a73b": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Mata Hari (Bally 1978) v2.0.0.vbs"),
	"b045899dfc7356c5c6c7a3cb19f89cdead062b48c86ce3b66a71c452ae3e3e65": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Class of 1812  - NZ&TT 1.0.vbs"),
	"214ee041c554a2aedb61e7699a57fabf1e7869948d494a3a9f48d93041c83cd3": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "special_audiopan_and_audiofade_patched/Class of 1812 (Gottlieb 1991) v3.0.21.vbs"),
	"3e9dab0eb394fd98462c0140866b6b58ae4c9ac2661d76528b976443f72037ea": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Meteor (Stern 1979).vbs"),
	"b4b686052321410095761485001087920b7f870a9396e86125990069ccb8367c": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Eight Ball (Bally 1977) v600.vbs"),
	"bf3817f43e25a6078ce2fbeb26b1b4e88eeea4c6ee90908816517a53ed078a3e": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Playboy (Bally 1978).vbs"),
	"d2e0a5ebd8d9e4544b427f7450bc24fcbdd928a2ae58ebd4c0f8e8f88dc23ca7": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Meteor (Stern 1979)/Meteor (Stern 1979).vbs"),
	"cf0164eabfed24f07fa7597a926458bf466b4ac74e88fc7cebc510f021501e66": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Shrek_VPX 1.0 NZ&TT.vbs"),
	"d045a0af94f029a49a95c0baf3f2bfcff3a7588ac32c2003bc9d00f93c1f8775": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "special_audiopan_and_audiofade_patched/Nascar (Stern 2005) v1.17.vbs"),
	"cb2d3a8c8a3a94290363bf17d715e1fd0e1ae39e1379766ae038675a1afdd2fa": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Star Wars Trilogy Siggis MOD1.1.vbs"),
	"ac7e8751a2f26307a8d2ddd9a74c64af944b32aef8f2ddf896c1eab13d2856e4": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Galaxy (Stern 1980)/Galaxy (Stern 1980).vbs.original"),
	"e489d3f599f61f2ece80a7d26cb27a114cd1f7128fd1211c184f6d17ef277d7f": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Austin Powers (Stern 2001)_VPWmod_1.0.4.vbs"),
	"4de0e5161d36a0019d6be21a6ef3d3dd203b96e14572514f8656fd1daa3fb1e2": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Genesis (Gottlieb 1986) 1.0.vbs"),
	"117de96faf1c9a98073b7276c69baa23d6054273be9c83e5f87be7fb1734c7ef": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Genesis (Premier 1986).vbs"),
	"de781cbc8ec9ad6208934d0cc59774fb0086941d1b12565c8303ca781ee90e89": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Genesis(Gottlieb1986)SG1bsoNModV1.2.vbs"),
	"e971397a9f78d1dae02145fdd03d0b580bb9ead39b34482944917e31f6431977": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Spirit (Gottlieb 1982)_DOZER_1.4.vbs"),
	"fe695e9b9e20df81e9c72b357077c8b7d150a57aeea4c5ac5c053ae2a1731b95": (STANDALONE_REPOSITORY, STANDALONE_REVISION, "Surf'n Safari v1.3.4/Surf'n Safari v1.3.4.vbs"),
	"db12b0663d81de837a42426f9837bda8a1a5803f1a165ffe5933badea1b62bfb": (VPXTABLE_REPOSITORY, VPXTABLE_REVISION, "Surf'n Safari v1.1.1.vbs"),
}

LINE_ENDING_VARIANTS = {
	"840724d25a3a2f9fea5f16dab2595ff6dca496cb55acf6f5f7ff60bea162012c": "62a12426cd3f516a63b6727c32127948d3eea2ab19356bc47c0fd1310d7babb0",
	"756dadd23ad0dd8cadd3cb98d25553a27788230cc3f8fe04ee39c7a7effce37c": "dd8697bcde0a980244163d044d60269f42f1c5f5e6d76fbc2c39a03c50ab4da2",
	"1c6bc48c74e7bb8e48293152ee226318a9a8dce230bd6b63554f9c92075dbff0": "b98e2ffa70c947438c441ca708743e7409f240ecb30c8c29ab364c72f12467f3",
	"bea7f77d66d56d5bb01678c36fd21661ced263728d25f3309f5a1979ecab8995": "6f740d30997b177972bfad1127dfafd1d3dd53c71982d47243a051dc029fb81d",
	"d4b3487c7ff635e9f62f16160790680412e17ead2d01310b4327429a0c13f5cf": "50ecc5c407635f9c177338aff945cba57979298c13d8d101086e74e2f5c38ee0",
	"51b7c24a7b28417481b858ad2fba2b13021f0cad8c2f0cba7303b0bfef500387": "2610d8db413b2779873b3d97430e2c4dd4fbc52e94b63f53eaad64a0a3827c7f",
	"e97088ef82faf82205fbb080dac0f8489370ec03364cedc7d5b3f26bd5b03c3a": "afe0f41f73be055ae62f834e5c9552a8aa685f86d9acf0602d01057965d66d8d",
	"e101da5130f14724de2e5b55456c6d008b7cd84742a96245f4b0cd131abc3aad": "b8c020353c369a0429a19f3c4bc9250da804eec1c92d885aa9af465f691ba950",
	"33aaf9c0d4b89d15b57a0295f568f8fcce3381035f0749a9a0cd05981802e8b6": "881d8506181263739065fe1f32283ec4278498577094a96700915eccb1652f93",
	"c3b3d0bde70f1aa369cee7e6518f4808cc9c76d762177add3168f7b81ea6c7e3": "d9a9ff5f339c7836366501167d7ff33682c2f00ebcaca05a90993ab3b88c2bb2",
	"53e98ab906854109115f19f4d006f8c7c65c6b9e38cf2446198460733bcddfa8": "e727f49c8631eddf4d92056429db8d5e68d47ac331810742172c3bd13d7a5a6c",
	"d2e0a5ebd8d9e4544b427f7450bc24fcbdd928a2ae58ebd4c0f8e8f88dc23ca7": "7357934f36df6ecd321a2e06407ece42b8943be9e1a6ebc937134db1d7e8fc6b",
}


def pinned_records() -> list[dict[str, object]]:
	records: list[dict[str, object]] = []
	for path in (ROOT / "machines").rglob("*.json"):
		definition = json.loads(path.read_text(encoding="utf-8"))
		if definition["coverage"]["status"] == "stub":
			continue
		for source in definition.get("sources", []):
			if source.get("kind") == "vpx_script" and "/blob/" in source.get("uri", "") and source["uri"].startswith((VPXTABLE_REPOSITORY, STANDALONE_REPOSITORY)):
				records.append(source)
	return records


class PinnedVpxScriptLinkTests(unittest.TestCase):
	def test_all_github_vpx_script_records_are_exact_pinned_blobs(self) -> None:
		records = pinned_records()
		self.assertTrue(records)
		self.assertEqual(set(PINNED_SCRIPTS), {record["sha256"] for record in records})
		for record in records:
			repository, revision, relative_path = PINNED_SCRIPTS[record["sha256"]]
			self.assertEqual(revision, record["revision"], record["id"])
			self.assertEqual(f"{repository}/blob/{revision}/{quote(relative_path, safe='/')}", record["uri"], record["id"])

	def test_checkout_line_ending_variants_are_explicit(self) -> None:
		for record in pinned_records():
			expected_blob_sha256 = LINE_ENDING_VARIANTS.get(record["sha256"])
			if expected_blob_sha256 is None:
				continue
			locator = record["locator"]
			self.assertIn("CRLF materialization", locator, record["id"])
			self.assertIn("LF-normalized text", locator, record["id"])
			self.assertIn(expected_blob_sha256, locator, record["id"])


if __name__ == "__main__":
	unittest.main()
