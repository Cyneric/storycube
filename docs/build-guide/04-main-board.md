# Step 4: Main board

Written from the plan, not yet carried out. Correct it while building.

## Goal

The 50 × 70 mm perfboard carries the female headers for the ESP32, the amp and the SD module, plus the four JST-XH headers. All connections on the underside are soldered and checked with the multimeter.

![Main board layout and wiring](../img/board.png)

![Assembled board](../img/board-assembled.png)

## You need

- Perfboard 50 × 70 mm (24 × 18 holes) from the Miuzei kit
- ESP32 with soldered pins from step 2
- Female headers: 2× 22-pin, 1× 7-pin, 1× 6-pin
- JST-XH headers: 2× 7-pin, 2× 3-pin
- Silicone wire 26 AWG in black, red, yellow and one signal color
- Multimeter

## Before the first joint

1. Count the holes: 24 × 18. If your board has a different grid, the drawing does not fit.
2. Plug the ESP32 loosely into the board. Its pin rows must sit in row 4 and row 13, with 8 free holes between them (22.86 mm). Clones can differ. If it does not fit, stop and adapt the drawing first.
3. Female headers usually come as 40-pin strips. To shorten one, cut **through** pin 23 and file the edge smooth. You lose one contact, so a 40-pin strip gives a 22-pin and a 7- or 6-pin header.
4. Read the pin order of your MAX98357A and SD module (component side towards you, left to right) and compare it with the U2 and U3 rows in [board.md](../board.md). If it differs, the wires S1–S4 and the U3 jumpers change.

## Steps

All positions are (column, row) as defined in [board.md](../board.md).

5. Mark the top left corner on both sides of the board with a marker. The top edge faces the back wall.
6. Plug both 22-pin female headers onto the ESP32 and set the whole thing into row 4 and row 13, columns 1–22. The ESP32's USB sockets point to the right.
7. Solder only the two corner pins of each header, pull the ESP32 off, solder the remaining pins. This keeps the spacing right.
8. Female headers for U2 (7-pin, row 17, columns 1–7) and U3 (6-pin, row 17, columns 15–20). Solder one pin, align, then the rest.
9. JST-XH headers: J1 7-pin in row 1, columns 3–9. J2 3-pin in row 1, columns 12–14. J3 3-pin in row 1, columns 18–20. J4 7-pin in row 15, columns 8–14. The latch points up for J1–J3 and down for J4. Solder these before any wires, they are the tallest parts and hard to reach later.
10. Turn the board over like a book page. The marked corner is now top right.
11. Bare jumpers from the table in [board.md](../board.md): strip a piece of silicone wire completely, twist and tin it until stiff, lay it over the pads and solder it at every hole. Pull it tight so it does not sag towards the neighboring jumper.
12. Insulated wires, in this order: G1–G8 (GND), V1–V4 (3V3), B1 (VBAT), S1–S4 (signals). Strip about 3 mm at each end and solder into the hole next to the pin or directly onto the pin.
13. Trim protruding pin ends and wire ends on the underside. The board sits 7 mm above the battery.

R1 and R2 for the battery measurement come later, when the resistors have arrived. Their holes stay free.

## Check

Without the ESP32 and without modules plugged in:

- Continuity for every row of the jumper and wire tables.
- **No** continuity between GND, 3V3 and VBAT.
- **No** continuity between any two neighboring jumpers.
- **No** continuity on the pairs marked "do not connect" in [board.md](../board.md), for example J1 3V3 at (4,1) and IO1 at (4,4).

Then plug in the ESP32 only, connect USB at `COM`, and flash `test_tone`. The ESP32 must boot and print to the console.

## Common mistakes

- **Mirrored underside.** Every wire on the underside goes to the mirrored column. Always check against the marked corner.
- **A bare jumper touches its neighbor.** Neighboring columns are only 2.54 mm apart.
