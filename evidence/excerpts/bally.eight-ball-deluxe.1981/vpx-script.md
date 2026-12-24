# Eight Ball Deluxe - the retained table's script

Quoted from `script.vbs` (1393 lines) of bord's table 1.0.1. Tabs are shown as spaces and trailing blanks are dropped.

Lines 1-3:

```
'Eight Ball Deluxe 1.0.1
'based on a script by 32assassin
'by Bord
```

Line 13:

```
Const cGameName="eballdlx",UseSolenoids=1,UseLamps=0,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff", SCoin="coin"
```

Lines 31-49, solenoids:

```
End if

'*************************************************************
'Solenoid Call backs
'**********************************************************************************************************

 SolCallback(6) =  "vpmSolSound SoundFX(""Knocker"",DOFKnocker),"
 SolCallback(7) = "Soldtbank3"
 SolCallback(8) = "SolSaucer"
 SolCallback(9) = "SolBallRelease"
 SolCallback(10) = "SolReset"
 SolCallback(11) = "dtbank1.SolHit 3,"
 SolCallback(12) = "dtbank1.SolHit 4,"
 SolCallback(13) = "dtbank1.SolHit 5,"
 SolCallback(14) = "dtbank1.SolHit 6,"
 SolCallback(15) = "dtbank1.SolHit 7,"
 SolCallBack(19) = "FastFlips.TiltSol"
 SolCallback(sLRFlipper) = ""
 SolCallback(sLLFlipper) = ""
```

Lines 77-108, the outputs that depend on lamp 52:

```
 Sub SolSaucer(Enable)
    If Enable then
        If Controller.Lamp(52) then
            bsTP.SolOut Enable
            RKick = 0
            kickarmtop_prim.ObjRotX = -12
            RKickTimer.Enabled = 1
        Else
            dtbank1.SolDropUp True
            For each xx in DTRightLights: xx.state=0:Next
        End If
    End If
 End Sub

 Sub SolBallRelease(Enable)
     If Controller.Lamp(52) then
         bsTrough.SolOut Enable
     Else
         dtbank1.SolHit 1, Enable
         'L2DG.state=1:L1DG.state=1
     End If
 End Sub

 Sub SolReset(Enable)
     If Controller.Lamp(52) then
         dtbank2.SolDropUp Enable
         For each xx in DTLeftLights: xx.state=0:Next
     Else
         dtbank1.SolHit 2, Enable
         'L2DF.state=1:L1DF.state=1
     End If
 End Sub
```

Lines 497-498, the playfield shoot-again insert, and 616-617, the front pair of lane strobe lamps:

```
     NFadeLm 11, l11
     NFadeL 11, l11b
```

```
     NFadeLm 101, L101
     NFadeLm 101, L101a
```

The three thumper bumper and two slingshot coils (1-5) have no callback: the table moves those parts itself. Lamp 43 has no binding, and 52 is only read as shown above.
