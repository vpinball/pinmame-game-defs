# Surf'n Safari v1.3.4 script: controller bindings

Source: `Surf'n Safari v1.3.4/Surf'n Safari v1.3.4.vbs` by Kiwi in jsm174/vpx-standalone-scripts at
`15d112648a1b94b9f59eb8b3c335d57283653c50` (79,434 bytes, SHA-256
`fe695e9b9e20df81e9c72b357077c8b7d150a57aeea4c5ac5c053ae2a1731b95`). Each line is quoted from its start, leading blanks
removed, at most 150 characters.

## Setup, trough, holes and drop banks

| Line | Text |
| ---: | --- |
| 53 | `Const cGameName = "surfnsaf"` |
| 146 | `LoadVPM "01560000", "gts3.VBS", 3.26` |
| 166 | `Const swLCoin = 0` |
| 167 | `Const swRCoin = 1` |
| 168 | `Const swCCoin = 2` |
| 169 | `Const swStartButton = 4` |
| 206 | `vpmNudge.TiltSwitch = 151` |
| 208 | `vpmNudge.TiltObj = Array(Bumper1, Bumper2, Bumper3, LeftSlingShot, RightSlingShot, sw15)` |
| 211 | `Set bsTrough = New cvpmBallStack` |
| 213 | `.InitSw 5, 0, 0, 25, 0, 0, 0, 0` |
| 214 | `.InitKick BallRelease, 68, 6` |
| 217 | `.Balls = 3` |
| 223 | `.InitSaucer sw21, 21, 0, 32` |
| 231 | `.InitSaucer sw35, 35, 0, 35` |
| 239 | `.initdrop array(sw16, sw26, sw36), array(16, 26, 36)` |
| 245 | `.initdrop array(sw17, sw27, sw37), array(17, 27, 37)` |
| 483 | `If KeyCode = LeftFlipperKey Then Controller.Switch(6) = 1` |
| 484 | `If KeyCode = RightFlipperKey Then  Controller.Switch(7) = 1` |
| 516 | `If KeyCode = LeftFlipperKey Then Controller.Switch(6) = 0` |
| 517 | `If KeyCode = RightFlipperKey Then Controller.Switch(7) = 0` |

## Switch writers

| Line | Text |
| ---: | --- |
| 578 | `Sub LeftSlingshot_Slingshot:vpmTimer.PulseSw 13:LeftSling.Visible=1:SxEmKickerT1.TransX=-28:LStep=0:Me.TimerEnabled=1:PlaySoundAtVol SoundFX("Slingsho` |
| 582 | `vpmTimer.PulseSw 13:PlaySoundAtVol SoundFX("Slingshot",DOFContactors), SxEmKickerT1, SliVol:LStep=0` |
| 588 | `vpmTimer.PulseSw 13:PlaySoundAtVol SoundFX("Slingshot",DOFContactors), SxEmKickerT1, SliVol:LStep=0` |
| 604 | `Sub RightSlingshot_Slingshot:vpmTimer.PulseSw 14:RightSling.Visible=1:DxEmKickerT1.TransX=-28:RStep=0:Me.TimerEnabled=1:PlaySoundAtVol SoundFX("Slings` |
| 608 | `vpmTimer.PulseSw 14:PlaySoundAtVol SoundFX("Slingshot",DOFContactors), DxEmKickerT1, SliVol:RStep=0` |
| 614 | `vpmTimer.PulseSw 14:PlaySoundAtVol SoundFX("Slingshot",DOFContactors), DxEmKickerT1, SliVol:RStep=0` |
| 631 | `Sub Bumper1_Hit:vpmTimer.PulseSw 10:PlaySoundAtVol SoundFX("jet1",DOFContactors), Bumper1, BumVol:End Sub` |
| 632 | `Sub Bumper2_Hit:vpmTimer.PulseSw 11:PlaySoundAtVol SoundFX("jet1",DOFContactors), Bumper2, BumVol:End Sub` |
| 633 | `Sub Bumper3_Hit:vpmTimer.PulseSw 12:PlaySoundAtVol SoundFX("jet1",DOFContactors), Bumper3, BumVol:End Sub` |
| 636 | `Sub sw20_Spin:vpmTimer.PulseSw 20:PlaySoundAtVol "spinner", sw20, SpiVol:End Sub` |
| 639 | `Sub Drain_Hit:bsTrough.AddBall Me:PlaysoundAtVol "drain1a", Drain, KidVol:End Sub` |
| 640 | `Sub sw21_Hit:PlaysoundAtVol "fx_kicker_enter1", sw21, KicVol:bsUK.AddBall 0:End Sub` |
| 641 | `Sub sw35_Hit:PlaysoundAtVol "fx_kicker_enter1", sw35, KicVol:bsLK.AddBall 0:sw35Wire.RotX = 0:End Sub` |
| 644 | `Sub sw23_Hit:  Controller.Switch(23) = 1:PlaySoundAtVol "sensor", sw23, SwiVol:Psw23.Z=-42:End Sub` |
| 645 | `Sub sw23_UnHit:Controller.Switch(23) = 0:Psw23.Z=-27:End Sub` |
| 646 | `Sub sw24_Hit:  Controller.Switch(24) = 1:PlaySoundAtVol "sensor", sw24, SwiVol:Psw24.Z=-42:End Sub` |
| 647 | `Sub sw24_UnHit:Controller.Switch(24) = 0:Psw24.Z=-27:End Sub` |
| 648 | `Sub sw30_Hit:  Controller.Switch(30) = 1:PlaySoundAtVol "sensor", sw30, SwiVol:Psw30.Z=-42:End Sub` |
| 649 | `Sub sw30_UnHit:Controller.Switch(30) = 0:Psw30.Z=-27:End Sub` |
| 650 | `Sub sw31_Hit:  Controller.Switch(31) = 1:PlaySoundAtVol "sensor", sw31, SwiVol:Psw31.Z=-42:End Sub` |
| 651 | `Sub sw31_UnHit:Controller.Switch(31) = 0:Psw31.Z=-27:End Sub` |
| 652 | `Sub sw33_Hit:  Controller.Switch(33) = 1:PlaySoundAtVol "sensor", sw33, SwiVol:Psw33.Z=-42:End Sub` |
| 653 | `Sub sw33_UnHit:Controller.Switch(33) = 0:Psw33.Z=-27:End Sub` |
| 654 | `Sub sw34_Hit:  Controller.Switch(34) = 1:PlaySoundAtVol "sensor", sw34, SwiVol:Psw34.Z=-42:End Sub` |
| 655 | `Sub sw34_UnHit:Controller.Switch(34) = 0:Psw34.Z=-27:End Sub` |
| 658 | `Sub sw50_Hit:  Controller.Switch(50) = 1:End Sub` |
| 659 | `Sub sw50_UnHit:Controller.Switch(50) = 0:End Sub` |
| 660 | `Sub sw51_Hit:  Controller.Switch(51) = 1:End Sub` |
| 661 | `Sub sw51_UnHit:Controller.Switch(51) = 0:End Sub` |
| 662 | `Sub sw52_Hit:  Controller.Switch(52) = 1:End Sub` |
| 663 | `Sub sw52_UnHit:Controller.Switch(52) = 0:End Sub` |
| 664 | `Sub sw52a_Hit:  Controller.Switch(52) = 1:End Sub` |
| 665 | `Sub sw52a_UnHit:Controller.Switch(52) = 0:End Sub` |
| 668 | `Sub sw32_Hit:vpmTimer.PulseSw 32:Psw32.TransY=-5:Me.TimerEnabled=1:PlaySoundAtBallVol SoundFX("target",DOFTargets), TarVol:End Sub` |
| 672 | `Sub sw15_Slingshot:vpmTimer.PulseSw 15:KickingTsw15.RotY=7:Me.TimerEnabled=1:PlaySoundAtVol SoundFX("bumper5",DOFContactors), KickingTsw15, KitVol:End` |
| 674 | `Sub sw22_Hit:vpmTimer.PulseSw 22:KickingTsw22.RotY=-7:Me.TimerEnabled=1:PlaySoundAtBallVol SoundFX("target",DOFTargets), TarVol:End Sub` |
| 679 | `Sub sw16_Dropped:cdtbank.Hit 1:End Sub` |
| 682 | `Sub sw26_Dropped:cdtbank.Hit 2:End Sub` |
| 685 | `Sub sw36_Dropped:cdtbank.Hit 3:End Sub` |
| 688 | `Sub sw17_Dropped:ddtbank.Hit 1:Bulb12T17.Visible=1:End Sub` |
| 691 | `Sub sw27_Dropped:ddtbank.Hit 2:Bulb12T27.Visible=1:End Sub` |
| 694 | `Sub sw37_Dropped:ddtbank.Hit 3:Bulb11T37.Visible=1:End Sub` |

## Solenoid callbacks and handlers

| Line | Text |
| ---: | --- |
| 719 | `SolCallback(7) = "bsLKBallRelease"` |
| 720 | `SolCallback(8) = "dtcbank"` |
| 721 | `SolCallback(9) = "dtdbank"` |
| 722 | `SolCallback(10) = "bsCKBallRelease"` |
| 723 | `SolCallback(11) = "setlamp 131,"` |
| 724 | `SolCallback(12) = "setlamp 132,"` |
| 725 | `SolCallback(13) = "setlamp 133,"` |
| 726 | `SolCallback(14) = "setlamp 134,"` |
| 727 | `SolCallback(15) = "setlamp 125,"` |
| 728 | `SolCallback(16) = "setlamp 150,"	'lamp` |
| 729 | `SolCallback(17) = "setlamp 197,"` |
| 730 | `SolCallback(18) = "setlamp 198,"` |
| 731 | `SolCallback(19) = "setlamp 199,"` |
| 732 | `SolCallback(20) = "setlamp 190,"` |
| 733 | `SolCallback(21) = "setlamp 171,"` |
| 734 | `SolCallback(22) = "setlamp 172,"` |
| 735 | `SolCallback(23) = "setlamp 122,"` |
| 736 | `SolCallback(24) = "setlamp 151,"` |
| 737 | `SolCallback(25) = "setlamp 175,"` |
| 738 | `SolCallback(26) = "Lightbox"	' Lightbox Insert Illum. Relay (A)` |
| 739 | `SolCallback(28) = "bsTroughSolOut"	'"bsTrough.SolOut"` |
| 740 | `SolCallback(29) = "bsTrough.SolIn"` |
| 741 | `SolCallback(30) = "KnockerSound"` |
| 742 | `SolCallback(31) = "GIRelay"` |
| 743 | `Solcallback(32) = "SolRun"` |
| 808 | `Sub GIRelay(Enabled)` |
| 809 | `Dim GIoffon` |
| 810 | `GIoffon = ABS(ABS(Enabled) -1)` |
| 811 | `SetLamp 160, GIoffon` |
| 812 | `End Sub` |
| 813 | `` |
| 827 | `Sub Lightbox(Enabled)` |
| 828 | `Dim GIoffon` |
| 829 | `GIoffon = ABS(ABS(Enabled) -1)` |
| 830 | `SetLamp 126, GIoffon` |
| 831 | `End Sub` |
| 837 | `SolCallback(sLRFlipper) = "SolRFlipper"` |
| 838 | `SolCallback(sLLFlipper) = "SolLFlipper"` |

## Lamp drawing

| Line | Text |
| ---: | --- |
| 902 | `NFadeL 0, l0` |
| 903 | `NFadeL 1, l1` |
| 904 | `NFadeL 2, l2` |
| 905 | `NFadeL 3, l3` |
| 906 | `NFadeL 4, l4` |
| 907 | `NFadeL 5, l5` |
| 908 | `NFadeL 6, l6` |
| 909 | `NFadeL 7, l7` |
| 910 | `NFadeL 10, l10` |
| 911 | `NFadeL 11, l11` |
| 912 | `NFadeL 12, l12` |
| 913 | `NFadeL 13, l13` |
| 914 | `NFadeL 14, l14` |
| 915 | `NFadeL 15, l15` |
| 916 | `NFadeL 16, l16` |
| 917 | `NFadeL 17, l17` |
| 918 | `NFadeL 20, l20` |
| 919 | `NFadeL 21, l21` |
| 920 | `NFadeL 22, l22` |
| 921 | `NFadeL 23, l23` |
| 922 | `NFadeL 24, l24` |
| 923 | `NFadeL 25, l25` |
| 924 | `NFadeL 26, l26` |
| 925 | `NFadeL 27, l27` |
| 926 | `NFadeL 30, l30` |
| 927 | `NFadeL 31, l31` |
| 928 | `NFadeL 32, l32` |
| 929 | `NFadeL 33, l33` |
| 930 | `NFadeL 34, l34` |
| 931 | `NFadeL 35, l35` |
| 932 | `NFadeL 36, l36` |
| 933 | `NFadeL 37, l37` |
| 934 | `NFadeL 40, l40` |
| 935 | `NFadeL 41, l41` |
| 937 | `NFadeL 67, l67` |
| 938 | `NFadeL 70, l70` |
| 939 | `NFadeL 71, l71` |
| 940 | `NFadeL 72, l72` |
| 941 | `NFadeL 73, l73` |
| 942 | `NFadeL 74, l74` |
| 944 | `NFadeLm 75, l75` |
| 945 | `Flash 75, f75` |
| 947 | `NFadeLm 76, l76` |
| 948 | `Flash 76, f76` |
| 950 | `NFadeL 80, l80` |
| 951 | `NFadeL 81, l81` |
| 952 | `NFadeL 82, l82` |
| 953 | `NFadeL 83, l83` |
| 954 | `NFadeL 84, l84` |
| 956 | `NFadeLm 85, l85` |
| 957 | `Flash 85, f85` |
| 959 | `NFadeLm 86, l86` |
| 960 | `Flash 86, f86` |
| 962 | `NFadeL 90, l90` |
| 963 | `NFadeL 91, l91` |
| 964 | `NFadeL 92, l92` |
| 965 | `NFadeL 93, l93` |
| 966 | `NFadeL 94, l94` |
| 968 | `NFadeLm 95, l95` |
| 969 | `Flash 95, f95` |
| 971 | `NFadeLm 96, l96` |
| 972 | `Flash 96, f96` |
| 974 | `NFadeL 100, l100` |
| 975 | `NFadeL 101, l101` |
| 976 | `NFadeL 102, l102` |
| 977 | `NFadeL 103, l103` |
| 978 | `NFadeL 104, l104` |
| 980 | `NFadeLm 105, l105` |
| 981 | `Flash 105, f105` |
| 983 | `NFadeLm 106, l106` |
| 984 | `Flash 106, f106` |
| 986 | `NFadeL 110, l110` |
| 987 | `NFadeL 111, l111` |
| 988 | `NFadeL 112, l112` |
| 989 | `NFadeL 113, l113` |
| 990 | `NFadeL 114, l114` |
| 992 | `NFadeLm 115, l115` |
| 993 | `Flash 115, f115` |
| 995 | `NFadeLm 116, l116` |
| 996 | `Flash 116, f116` |
| 998 | `NFadeL 122, l122` |
| 999 | `NFadeL 125, l125` |
| 1001 | `Flashm 42, f42` |
| 1002 | `FlashDL 42, 0.5, BulbTop42` |
| 1003 | `Flashm 43, f43` |
| 1004 | `Flashm 43, f43a` |
| 1005 | `FlashDL 43, 0.5, BulbTop43` |
| 1006 | `FastFlashm 44, f44` |
| 1007 | `FastDL 44, 1, Led44` |
| 1008 | `FastFlashm 45, f45` |
| 1009 | `FastDL 45, 1, Led45` |
| 1010 | `FastFlashm 46, f46` |
| 1011 | `FastDL 46, 1, Led46` |
| 1012 | `FastFlashm 47, f47` |
| 1013 | `FastDL 47, 1, Led47` |
| 1014 | `Flashm 50, f50` |
| 1015 | `Flashm 50, f50a` |
| 1016 | `FlashDL 50, 0.5, BulbTop50` |
| 1017 | `Flashm 51, f51` |
| 1018 | `FlashDL 51, 0.5, BulbTop51` |
| 1019 | `FastFlashm 52, f52` |
| 1020 | `FastDL 52, 1, Led52` |
| 1021 | `FastFlashm 53, f53` |
| 1022 | `FastDL 53, 1, Led53` |
| 1023 | `FastFlashm 54, f54` |
| 1024 | `FastDL 54, 1, Led54` |
| 1025 | `FastFlashm 55, f55` |
| 1026 | `FastDL 55, 1, Led55` |
| 1027 | `Flashm 56, f56` |
| 1028 | `Flashm 56, f56a` |
| 1029 | `FlashDL 56, 0.5, Bulb56` |
| 1030 | `Flashm 57, f57` |
| 1031 | `Flashm 57, f57a` |
| 1032 | `FlashDL 57, 0.5, Bulb57` |
| 1033 | `FastFlashm 66, f66` |
| 1034 | `FastFlashm 66, f66a` |
| 1035 | `FastDLm 66, 1, Led66` |
| 1036 | `FastDL 66, 1, Led66a` |
| 1037 | `NFadeLm 150, fur1` |
| 1038 | `NFadeLm 150, fur2` |
| 1039 | `Flashm 150, fur1a` |
| 1040 | `Flash 150, fur2a` |
| 1041 | `NFadeLm 151, f151` |
| 1042 | `NFadeL 151, f151a` |
| 1044 | `NFadeLm 160, Bulb1` |
| 1045 | `NFadeLm 160, Bulb1a` |
| 1046 | `NFadeLm 160, Bulb2` |
| 1047 | `NFadeLm 160, Bulb2a` |
| 1048 | `NFadeLm 160, Bulb3` |
| 1049 | `NFadeLm 160, Bulb3a` |
| 1050 | `NFadeLm 160, Bulb4` |
| 1051 | `NFadeLm 160, Bulb4a` |
| 1052 | `NFadeLm 160, Bulb5` |
| 1053 | `NFadeLm 160, Bulb5a` |
| 1054 | `NFadeLm 160, Bulb6` |
| 1055 | `NFadeLm 160, Bulb6a` |
| 1056 | `NFadeLm 160, Bulb7` |
| 1057 | `NFadeLm 160, Bulb7a` |
| 1058 | `NFadeLm 160, Bulb8` |
| 1059 | `NFadeLm 160, Bulb8a` |
| 1060 | `NFadeLm 160, Bulb9` |
| 1061 | `NFadeLm 160, Bulb9a` |
| 1062 | `NFadeLm 160, Bulb10` |
| 1063 | `NFadeLm 160, Bulb10a` |
| 1064 | `NFadeLm 160, Bulb11` |
| 1065 | `NFadeLm 160, Bulb11a` |
| 1066 | `NFadeLm 160, Bulb12` |
| 1067 | `NFadeLm 160, Bulb12a` |
| 1068 | `NFadeLm 160, Bulb13` |
| 1069 | `NFadeLm 160, Bulb13a` |
| 1070 | `NFadeLm 160, Bulb14` |
| 1071 | `NFadeLm 160, Bulb14a` |
| 1073 | `NFadeLm 160, Bulb12T17` |
| 1074 | `NFadeLm 160, Bulb12T27` |
| 1075 | `NFadeLm 160, Bulb11T37` |
| 1077 | `Flashm 160, fgit1` |
| 1078 | `Flashm 160, fgit1L` |
| 1079 | `Flashm 160, fgit1R` |
| 1080 | `Flashm 160, fgit2` |
| 1081 | `Flashm 160, fgit3` |
| 1082 | `Flashm 160, fgit4` |
| 1083 | `Flashm 160, fgit5` |
| 1084 | `Flashm 160, fgit6` |
| 1085 | `Flashm 160, fgit7` |
| 1086 | `Flashm 160, fgit8` |
| 1087 | `Flashm 160, fgit9` |
| 1088 | `Flashm 160, fgit10` |
| 1089 | `Flashm 160, fgit11` |
| 1090 | `Flashm 160, fgit12` |
| 1091 | `Flashm 160, fgit13` |
| 1092 | `Flashm 160, fgit14` |
| 1093 | `Flashm 160, Bulb10b` |
| 1095 | `FlashDLm 160, 0.2, BulbTop1` |
| 1096 | `FlashDLm 160, 0.2, BulbTop2` |
| 1097 | `FlashDLm 160, 0.2, BulbTop3` |
| 1098 | `FlashDLm 160, 0.2, BulbTop4` |
| 1099 | `FlashDLm 160, 0.2, BulbTop5` |
| 1100 | `FlashDLm 160, 0.2, BulbTop6` |
| 1101 | `FlashDLm 160, 0.2, BulbTop7` |
| 1102 | `FlashDLm 160, 0.2, BulbTop8` |
| 1103 | `FlashDLm 160, 0.2, BulbTop9` |
| 1104 | `FlashDLm 160, 0.2, BulbTop10` |
| 1105 | `FlashDLm 160, 0.2, BulbTop11` |
| 1106 | `FlashDLm 160, 0.2, BulbTop12` |
| 1107 | `FlashDLm 160, 0.2, BulbTop13` |
| 1108 | `FlashDL 160, 0.2, BulbTop14` |
| 1110 | `NFadeLm 171, l171` |
| 1111 | `Flashm 171, f171` |
| 1112 | `Flashm 171, f171a` |
| 1113 | `FlashDL 171, 0.2, Flasher24B171` |
| 1114 | `NFadeLm 172, l172` |
| 1115 | `Flashm 172, f172` |
| 1116 | `Flashm 172, f172a` |
| 1117 | `FlashDL 172, 0.2, Flasher24B172` |
| 1118 | `NFadeLm 175, l175` |
| 1119 | `Flashm 175, f175` |
| 1120 | `Flashm 175, f175a` |
| 1121 | `FlashDL 175, 0.2, Flasher24B175` |
| 1122 | `NFadeLm 190, l190` |
| 1123 | `Flashm 190, f190` |
| 1124 | `FlashDL 190, 0.2, Flasher24B190` |
| 1125 | `NFadeLm 197, l197` |
| 1126 | `Flashm 197, f197` |
| 1127 | `FlashDL 197, 0.2, Flasher24B197` |
| 1128 | `NFadeLm 198, l198` |
| 1129 | `Flashm 198, f198` |
| 1130 | `FlashDL 198, 0.2, Flasher24B198` |
| 1131 | `NFadeLm 199, l199` |
| 1132 | `Flashm 199, f199` |
| 1133 | `FlashDL 199, 0.2, Flasher24B199` |
| 1137 | `NFadeLm 60, l60` |
| 1138 | `Flash 60, f60` |
| 1139 | `NFadeLm 61, l61` |
| 1140 | `Flash 61, f61` |
| 1141 | `NFadeLm 62, l62` |
| 1142 | `Flash 62, f62` |
| 1143 | `NFadeLm 63, l63` |
| 1144 | `Flash 63, f63` |
| 1145 | `NFadeLm 64, l64` |
| 1146 | `Flash 64, f64` |
| 1147 | `NFadeLm 65, l65` |
| 1148 | `Flash 65, f65` |
| 1150 | `NFadeLm 77, l77` |
| 1151 | `Flash 77, f77` |
| 1152 | `NFadeLm 87, l87` |
| 1153 | `Flash 87, f87` |
| 1154 | `NFadeLm 97, l97` |
| 1155 | `Flash 97, f97` |
| 1156 | `NFadeLm 107, l107` |
| 1157 | `Flash 107, f107` |
| 1158 | `NFadeLm 117, l117` |
