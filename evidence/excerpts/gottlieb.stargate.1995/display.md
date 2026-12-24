# Stargate: dot matrix display (printed pages ii, 20, 24 and 49)

Source: Stargate operation manual, scan `SG Manual.pdf` (77 PDF pages, no text layer). PDF pages 5, 25, 29 and 48.

Where it is, printed page ii, "A. SET-UP" step 4 (the steps to open the lightbox):

> UNLOCK THE LIGHTBOX BY TURNING THE KEY A QUARTER TURN CLOCKWISE.
>
> LIFT UP THE BACKGLASS RETAINING BOTTOM TRIM ABOUT 3/4" TO CLEAR THE "H" RETAINING CHANNEL ON THE TOP EDGE OF THE
> DISPLAY/SPEAKER PANEL, PIVOT OUT TOWARDS YOU AND SLIDE THE BACKGLASS DOWN AND OUT, CAREFULLY SET ASIDE.
>
> REMOVE THE "H" RETAINING CHANNEL, SLIDE THE PLEXIGLASS INSERT UP AND OUT, SLIDE UP AND REMOVE THE DISPLAY/SPEAKER PANEL
> AND LAY FACE DOWN ON THE CABINET.

What it is, printed page 20, "E. DISPLAY BOARD (A4)":

> The Display Board consists of a 128 column X 32 row gas plasma display.

Printed page 24 lists "A4 - Dot Matrix Display" and "A8 - Display Controller". Printed page 49, "DOT MATRIX DISPLAY (A4)", gives the
part number 29151 and draws the board's connectors "As viewed from the front of display":

| Connector | Pin | Signal | Wire |
| --- | --- | --- | --- |
| A4J1 | 1 | -112VDC | 800 |
| A4J1 | 2 | -100VDC | 811 |
| A4J1 | 4 | HVOLT GND | 888 |
| A4J1 | 5 | LOGIC GND | 9 |
| A4J1 | 6 | +5VDC | 688 |
| A4J1 | 7 | +12VDC | 200 |
| A4J1 | 8 | +62VDC | 777 |

A4J2 carries the display enable (DE), row driver data (RDATA), row clock (RCLK), column latch (CLATCH), dot clock (DCLK) and serial
column data (SDATA) lines, each beside a ground.
