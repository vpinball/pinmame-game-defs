# 24 V1.5 Suitcase Motor Test

Read from the retained runs `suitcase-motor-test-twenty4_150` (pinned library) and `suitcase-motor-test-latch-log` (the same scenario with a library that also logs the two output latches). Every frame of the second run has the pixels of the same frame of the first.

## Path and display

30 s after power-up: Select three times, Plus four times, Select twice. Plus opens the suitcase and Minus closes it.

| Action | Display afterwards |
| --- | --- |
| booted | 24 / U.S.A. V1.5 / ENGLISH |
| boot | REPLAY AT / 20,000,000 |
| Select 1 | 24 / V1.5 SYS. 1.56 HDW. 1 / SERVICE MENU / PRESS 'SELECT' TO CONTINUE |
| Select 2 | GO TO DIAGNOSTICS MENU |
| Select 3 | GO TO SWITCH MENU |
| Plus 1 | GO TO COIL MENU |
| Plus 2 | GO TO FLASH LAMPS MENU |
| Plus 3 | GO TO LAMP MENU |
| Plus 4 | GAME-SPECIFIC TESTS |
| Select 4 | CASE DROP PREV QUIT HELP / SUITCASE MOTOR TEST |
| Select 5 | SUITCASE MOTOR TEST / DEVICE IS OPEN / #48 - SUITCASE HOME (lit) / USE -/+ OR 'SELECT' TO TEST |
| Plus: open | SUITCASE MOTOR TEST / DEVICE IS OPEN / #48 - SUITCASE HOME (lit) / USE -/+ OR 'SELECT' TO TEST |
| home opens after open | SUITCASE MOTOR TEST / DEVICE IS OPEN / #48 - SUITCASE HOME (dim) / USE -/+ OR 'SELECT' TO TEST |
| Minus: close | SUITCASE MOTOR TEST / DEVICE POSITION UNKNOWN / #48 - SUITCASE HOME (dim) / CLOSING SUITCASE |
| home closes during close | SUITCASE MOTOR TEST / DEVICE IS CLOSED / #48 - SUITCASE HOME (lit) / USE -/+ OR 'SELECT' TO TEST |
| Plus: open again | SUITCASE MOTOR TEST / DEVICE POSITION UNKNOWN / #48 - SUITCASE HOME (lit) / OPENING SUITCASE |
| home opens during open | SUITCASE MOTOR TEST / DEVICE IS OPEN / #48 - SUITCASE HOME (dim) / USE -/+ OR 'SELECT' TO TEST |
| Minus: close again | SUITCASE MOTOR TEST / DEVICE POSITION UNKNOWN / #48 - SUITCASE HOME (dim) / CLOSING SUITCASE |
| home closes during close again | SUITCASE MOTOR TEST / DEVICE IS CLOSED / #48 - SUITCASE HOME (lit) / USE -/+ OR 'SELECT' TO TEST |
| end | SUITCASE MOTOR TEST / DEVICE IS CLOSED / #48 - SUITCASE HOME (lit) / USE -/+ OR 'SELECT' TO TEST |

## Output latches

`suitcase-latches.txt` has one row per change: time in seconds, latch (0 drives Q17-Q24, 1 drives Q25-Q32), byte written. Bit 0x10 of latch 0 is Q21 and 0x40 is Q23; bit 0x01 of latch 1 is Q25 and 0x20 is Q30. The rows at the start of the first closing movement:

```
50.887216 0 40
50.887216 1 20
50.897265 1 01
50.907264 0 10
50.917247 1 20
50.927226 0 40
50.937216 1 01
50.947215 0 10
50.957216 1 20
50.967216 0 40
50.977216 1 01
50.987215 0 10
```

The four movements in the log:

| Movement | From | To | Steps | Shortest and longest step | First pair | Last pair |
| --- | --- | --- | --- | --- | --- | --- |
| power-up | 1.101 s | 3.173 s | 208 | 2.0 and 10.02 ms | Q21+Q30 | Q21+Q30 |
| first closing (ended by switch 48 closing) | 50.887 s | 51.934 s | 104 | 9.98 and 10.27 ms | Q23+Q30 | Q23+Q30 |
| opening | 57.636 s | 58.551 s | 91 | 9.98 and 10.27 ms | Q23+Q25 | Q23+Q30 |
| second closing (ended by switch 48 closing) | 61.948 s | 63.015 s | 106 | 9.98 and 10.27 ms | Q23+Q25 | Q21+Q30 |

The patch against the pinned `src/wpc/sam.c`, the only file changed (tabs shown as four spaces):

```diff
--- a/src/wpc/sam.c
+++ b/src/wpc/sam.c
@@ -122,6 +122,15 @@
 /*----------------
 / Local variables
 /-----------------*/
+/* raw output latch log */
+#include <stdio.h>
+#include <stdlib.h>
+static void sam_log(int bank, unsigned data) {
+    static FILE* f; static int last[2] = { -1, -1 }; static int tried;
+    if (!tried) { const char* n = getenv("SAM_LATCH_LOG"); tried = 1; if (n) f = fopen(n, "w"); }
+    if (!f || last[bank] == (int)data) return;
+    last[bank] = (int)data; fprintf(f, "%.6f %d %02x\n", timer_get_time(), bank, data); fflush(f);
+}
 struct {
     int vblankCount;
     UINT8 diagnosticLed;
@@ -867,12 +876,12 @@
             case 0x02400022: // SOL_C
                 coreGlobals.pulsedSolState &= ~(0xFFu << 16);
                 coreGlobals.pulsedSolState |= data << 16;
-                core_write_pwm_output_8b(CORE_MODOUT_SOL0 + 16, data);
+                core_write_pwm_output_8b(CORE_MODOUT_SOL0 + 16, data); sam_log(0, data);
                 break;
             case 0x02400023: // FLSH_LMP
                 coreGlobals.pulsedSolState &= ~(0xFFu << 24);
                 coreGlobals.pulsedSolState |= data << 24;
-                core_write_pwm_output_8b(CORE_MODOUT_SOL0 + 24, data);
+                core_write_pwm_output_8b(CORE_MODOUT_SOL0 + 24, data); sam_log(1, data);
                 break;
             // case 0x02400024: // Unconnected
             // case 0x02400025: // STATUS read only
```
