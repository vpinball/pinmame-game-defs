# Baby Pac-Man retained-script bindings

Source: `script.vbs` of the retained table's extraction, SHA-256 5e698f6d6ef968c403f05c9ab0b94565a20ab914a8c05376ce3f7bad1bb0d025. Trailing blanks are removed and tabs are printed as spaces.

## script.vbs line 12

```vb
Const cGameName="babypac",UseSolenoids=1,UseLamps=1,UseGI=0,SSolenoidOn="SolOn",SSolenoidOff="SolOff",SCoin="coin"
```

## script.vbs lines 34-44

```vb
   SolCallback(1)  = "bsOutSaucer.SolOut"
   SolCallback(2)  = "dtC.SolDropUp"
   SolCallback(3)  = "dtC.SolHit 1,"
   SolCallback(5)  = "dtC.SolHit 3,"
   SolCallback(7)  = "dtC.SolHit 5,"
   SolCallback(8)  = "solFlipOn"
   SolCallback(9)  = "bsLSaucer.SolOut"
   SolCallback(10) = "bsRSaucer.SolOut"
  '*****Flipper Subs
SolCallback(sLRFlipper) = "SolRFlipper"
SolCallback(sLLFlipper) = "SolLFlipper"
```

## script.vbs lines 46-75

```vb
Sub SolLFlipper(Enabled)
     If Enabled Then
         PlaySound SoundFX("fx_Flipperup",DOFContactors):LeftFlipper.RotateToEnd
     Else
         PlaySound SoundFX("fx_Flipperdown",DOFContactors):LeftFlipper.RotateToStart
     End If
  End Sub

Sub SolRFlipper(Enabled)
     If Enabled Then
         PlaySound SoundFX("fx_Flipperup",DOFContactors):RightFlipper.RotateToEnd
          Controller.Switch(1) = 1
     Else
         PlaySound SoundFX("fx_Flipperdown",DOFContactors):RightFlipper.RotateToStart
          Controller.Switch(1) = 0
     End If
End Sub

 'Solenoid Controlled toys
'**********************************************************************************************************

  Sub solFlipOn(Enabled)  'Flipper Relay kills flippers when not enabled
     If enabled then
         FOn = 1
     Else
         FOn = 0
         LeftFlipper.RotateToStart
         RightFlipper.RotateToStart
     End if
  End Sub
```

## script.vbs lines 77-79

```vb
'*****GI Lights On
dim xx
For each xx in GI:xx.State = 1: Next
```

## script.vbs lines 111-113

```vb
    vpmNudge.TiltSwitch = 15
    vpmNudge.Sensitivity = 4
    vpmNudge.TiltObj = Array(LeftSlingShot, RightSlingShot)
```

## script.vbs lines 115-137

```vb
      Set bsOutSaucer = New cvpmBallStack
          bsOutSaucer.InitSaucer  sw30,30,250,40
         bsOutSaucer.Balls = 1
        bsOutSaucer.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

   Set bsRSaucer = New cvpmBallStack
       bsRSaucer.InitSaucer sw31, 31, 210, 10
       bsRSaucer.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

   Set bsLSaucer = New cvpmBallStack
       bsLSaucer.InitSaucer sw32, 32, 150, 10
       bsLSaucer.InitExitSnd SoundFX("Popper",DOFContactors), SoundFX("Solenoid",DOFContactors)

  Set dtC = New cvpmDropTarget
      dtC.InitDrop Array(sw29, sw28, sw27, sw26, sw25), Array(29, 28, 27, 26, 25)
      dtC.InitSnd SoundFX("DTDrop",DOFContactors),SoundFX("DTReset",DOFContactors)

 '*****Create Loop Captive Ball
  CBKick.CreateBall
  CBKick.Kick 180, 1

 '*****Create outhole ball
  sw30_Hit()
```

## script.vbs lines 151-172

```vb
   Sub Table1_KeyDown(ByVal Keycode)
     '****Jotstick based on ellenoff script
      If Keycode = keyJoyUp then:Controller.Switch(-0)=1
      If Keycode = keyJoyDown then:Controller.Switch(-1)=1
      If Keycode = keyJoyLeft then:Controller.Switch(-2)=1
      If Keycode = keyJoyRight then:Controller.Switch(-3)=1
      If Keycode = keyInsertCoin1 then:vpmTimer.PulseSw 10
      If Keycode = keyInsertCoin2 then:vpmTimer.PulseSw 10
      If Keycode = keyInsertCoin3 then:vpmTimer.PulseSw 10
      If Keycode = keyInsertCoin4 then:vpmTimer.PulseSw 10
       If vpmKeyDown(keycode) Then Exit Sub
      If Keycode = keyReset then
      end if
   End Sub

   Sub Table1_KeyUp(ByVal Keycode)
      If Keycode = keyJoyUp then:Controller.Switch(-0)=0
      If Keycode = keyJoyDown then:Controller.Switch(-1)=0
      If Keycode = keyJoyLeft then:Controller.Switch(-2)=0
      If Keycode = keyJoyRight then:Controller.Switch(-3)=0
       If vpmKeyUp(keycode) Then Exit Sub
   End Sub
```

## script.vbs lines 177-206

```vb
 ' Drain hole
Sub sw30_Hit:playsound"drain":bsOutSaucer.addball 0:sw30.Enabled = False:End Sub
Sub sw32_Hit:bsLSaucer.AddBall 0:End Sub
Sub sw31_Hit:bsRSaucer.AddBall 0:End Sub

  '*****Rollovers
 Sub sw21_Hit:Controller.Switch(21) = 1 : playsound"rollover" : End Sub
 Sub sw21_UnHit:Controller.Switch(21) = 0:End Sub
 Sub sw22_Hit:Controller.Switch(22) = 1 : playsound"rollover" : End Sub
 Sub sw22_UnHit:Controller.Switch(22) = 0:End Sub
 Sub sw23_Hit:Controller.Switch(23) = 1 : playsound"rollover" : End Sub
 Sub sw23_UnHit:Controller.Switch(23) = 0:End Sub
 Sub sw24_Hit:Controller.Switch(24) = 1 : playsound"rollover" : End Sub
 Sub sw24_UnHit:Controller.Switch(24) = 0:End Sub
 'Loop Switches
  Sub sw20_Hit:Controller.Switch(20) = 1 : BallSide=1 : playsound"rollover" : End Sub
 Sub sw20_UnHit:Controller.Switch(20) = 0:End Sub
 Sub sw17_Hit:Controller.Switch(17) = 1 : BallSide=2 : playsound"rollover" : End Sub
 Sub sw17_UnHit:Controller.Switch(17) = 0:End Sub

  '*****Gates & Spinner
   Sub sw7_Spin:vpmTimer.PulseSw 7 : playsound"fx_spinner" : End Sub
   Sub sw8_Spin:vpmTimer.PulseSw 8 : playsound"fx_spinner" : End Sub

'Drop Targets
 Sub Sw29_Dropped:dtC.Hit 1 :End Sub
 Sub Sw28_Dropped:dtC.Hit 2 :End Sub
 Sub Sw27_Dropped:dtC.Hit 3 :End Sub
 Sub Sw26_Dropped:dtC.Hit 4 :End Sub
 Sub Sw25_Dropped:dtC.Hit 5 :End Sub
```

## script.vbs lines 409-415

```vb
Dim BallSide

Sub DropFix_Timer
If BallSide=1 Then sw29.isdropped = 0 End If
If BallSide=2 Then sw25.isdropped = 0 End If
DropFix.Enabled = 1
End Sub
```

Lines 210-270 assign `Lights(n)` the light `ln` for 1 to 14, 17 to 30, 33 to 46 and 49 to 62.

## Where the table differs from the machine

- The lights `l14` and `l30` stand on the wrong sides of the outhole: 14 is the right one and 30 the left one ([lamp outputs](lamp-driver.md)).
- `DropFix` keeps target 1 up after the loop ball was at 20 and target 5 up after it was at 17. The ROM does the opposite: it pulls down the target in front of the loop ball.
- All coin keys close 10, the left chute.
- `SolRFlipper` writes switch 1. PinMAME overwrites it from the flipper column.
