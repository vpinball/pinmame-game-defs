# How the Popeye Saves the Earth positions were measured

Source: `Popeye saves the Earth (Bally 1994) 1.1 JPJ - Mfuegemann - Team PP.vpx`, version 1.1, 54874112 bytes, bounds 0, 0, 1207, 2300.

The table draws its playfield picture from edge to edge, so a pixel of the picture is a place on the playfield. The picture is drawn over a real board. It is the frame. The
table's picture of the upper playfield uses the same frame.

1. **Holes, slots and inserts of the main playfield** are read on the frame and again on a flat scan of a blank playfield 36-50022-SP, or on a factory drawing. A projective map,
   fitted to control points that both pictures show, carries the second reading over. The two have to agree within 0.02, and the controls have to enclose the place.
2. **The upper playfield's inserts and slots** are read on its picture and again on the insets of the three factory drawings.
3. **Table objects** give the place of a part without a mark on a board, such as the animal gates, the escalator's hole and the upper flippers. The object counts as confirmed when the factory drawing has
   its part within 0.02.
4. **One source only.** Where only the table or only a drawing has the part, or where they lie farther apart than 0.02, the placement is marked as observed, with the reason. So are the light barriers of the trough, the lock,
   the lamps at the animal pens and the domes.
5. **Illumination.** Each of the 26 sockets of the main playfield stands in a hole that both pictures show, and two photographs of undersides, 57-03 and 57-04, show a socket at each hole. The nine sockets of the upper
   playfield have no place.

Readers marked the pictures on enlarged tiles with a pixel grid, each picture by itself and without the table's coordinates. The retained reads are in the folder `placement-reads`.

| Where the table or the drawing is wrong | What was done |
| --- | --- |
| The solenoid drawing prints 26 at the red dome beside the wheel | that dome is 23; 26 is placed at its arrow |
| The solenoid drawing puts the trough coil 5 at the left end of the trough | placed at the exit, where the ball is lifted, as observed |
| The switch drawing does not show 35 | only the table's place |
| The drawing puts the blue dome 24 a little behind the rear edge | moved to the edge, and the raw value is in the report |
