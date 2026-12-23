# Step 4: Main board

Done on two real boards, including the first power-up: `test_tone` and `test_sd` run on both. The RC522 on J4 is tested in [step 5](05-cables.md) with cable K2. The insulated wires were laid in loose arcs and the whole underside covered with Kapton tape instead of glue dots; that works too.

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

1. Count the holes: 24 × 18, labelled 1–24 and A–R on the top side. If your board has a different grid, the drawing does not fit.
2. Measure the distance between the ESP32 pin rows, center to center. The HW678 clone used here has 25.4 mm (rows O and E, 9 free rows between). The Espressif original has 22.86 mm: then header B goes into row N instead of O. Getting this wrong shows up as one pin row sitting next to its female header instead of in it.
3. Female headers usually come as 40-pin strips. To shorten one, cut **through** pin 23 and file the edge smooth. You lose one contact, so a 40-pin strip gives a 22-pin and a 7- or 6-pin header.
4. Read the pin order of your MAX98357A and SD module (component side towards you, left to right) and compare it with the U2 and U3 rows in [board.md](../board.md). If it differs, the wires S1–S4 and the U3 jumpers change.

## Steps

All positions use the labels printed on the board, as defined in [board.md](../board.md). Hold the board with "50X70MM" at the top; that edge faces the back wall. Solder at about 330 °C with leaded solder, 360–370 °C lead-free, 2–3 s per joint.

5. Mark R1 on both sides of the board with a marker. The underside has no labels.
6. Plug both 22-pin female headers onto the ESP32 and set the whole thing into O2–O23 and E2–E23. Antenna on the left, USB sockets on the right.
7. Solder only the two corner pins of each header, pull the ESP32 off, solder the remaining pins. This keeps the spacing right.
8. Female headers for U2 (7-pin, A2–A8) and U3 (6-pin, A16–A21). Solder one pin, align, then the rest.
9. JST-XH headers: J1 7-pin in R4–R10, J2 3-pin in R13–R15, J3 3-pin in R19–R21, J4 7-pin in C9–C15. The latch points up for J1–J3 and down for J4. Solder these before any wires, they are the tallest parts and hard to reach later.
### Before the wiring

Check these on the bare board before any wire goes on:

- Count the holes next to each part: U2 in A2–A8 (A1 free), U3 in A16–A21 (A22–A24 free), J1–J3 and J4 as listed above. On photos a part often looks one hole off; only counting on the board is reliable.
- Wash off flux residue with isopropyl alcohol and an old toothbrush, then check neighboring pins of U3 and J4 for continuity. There must be none.
- Plug the ESP32 in. It must seat fully without touching J1–J4.

### Underside

10. Turn the board over like a book page. R1 is now top right. The underside has no labels: **column X is the X-th hole counted from the right edge**, rows stay the same (R at the top, A at the bottom).
11. Bare jumpers from the table in [board.md](../board.md), each straight down one column:

    | Columns (count from the right) | From → to |
    |---|---|
    | 6, 7, 8, 9, 10 | R → O (J1 to the ESP32) |
    | 20, 21 | R → O (J3 to the ESP32) |
    | 9, 10, 11, 12, 13 | C → E (J4 to the ESP32) |
    | 17, 18, 19, 20 | A → E (U3 to the ESP32) |

    Strip a piece of silicone wire completely, twist and tin it until stiff, lay it over the pads, solder both ends first, then every pad in between. Pull it tight so it does not sag towards the neighboring jumper. Leave out columns 5 and 19 between R and O, 14 and 15 between C and E, and 16 and 21 between A and E, even though they line up.
12. Bare runs from [board.md](../board.md): GND top, GND rail, GND bottom, 3V3 rail, 3V3 bottom, S3, S4. Lay the wire along the path, solder both ends, then every corner and every hold point (orange dots in the drawing). Do one run, check it against its neighbors, then the next.
13. Insulated wires last, in this order: G1–G3 (GND), V1, V2 (3V3), B1 (VBAT), S1, S2 (signals). Strip about 3 mm at each end, solder only the ends, lay the wire along its route and fix it with a dab of hot glue or Kapton tape at the white squares.
14. Trim protruding pin ends and wire ends on the underside. The board sits 7 mm above the battery.

R1 and R2 for the battery measurement are optional and the firmware does not use them yet. Leave their holes free.

## Check

![Continuity checks](../img/board-checks.png)

Without the ESP32 and without modules plugged in, multimeter in continuity mode (the beeper symbol; on the TANKOOL TK15 press SEL from V once). Measure on the labelled top side: probe the JST pins directly, and for the female headers push a short piece of bare wire into the socket and probe that. The 43 checks in the drawing cover:

- **Checks 1–3 first:** **no** continuity between GND, 3V3 and VBAT (R4, R5, R13). If one beeps, stop and find the short before anything else.
- Continuity within each net: GND (R4, R15, R19, O23, E23, A21, C14, A7), 3V3 (R5, R14, E2, C15, A16), VBAT (R13 to A8).
- Continuity for every jumper and the U2 signal wires.
- **No** continuity between neighboring pins and on the pairs marked "do not connect" in [board.md](../board.md).

## First power-up

Each step ran on both boards.

1. Plug in the ESP32 only. USB at the socket `COM`, J2 not connected. DC voltage R4 (GND) to R5 (3V3): about 3.3 V.
2. **Temporary supply for the amp.** Until the power section exists, J2 has no VBAT. Bridge the two J2 pins VBAT (R13) and 3V3 (R14) with a female–female Dupont jumper. The amp then runs from the ESP32's 3.3 V: enough for the test tone and medium volume, not for full volume. **Remove the bridge before K3 goes onto J2.**
3. MAX98357A into U2: it stands upright, component side and screw terminal facing the board edge (row A), LRC on the antenna side in A2, Vin in A8. Speaker in the terminal. Flash `test_tone`: two alternating tones.
4. SD module into U3, same way: standing upright, component side facing the board edge, 3V3 in A16, GND in A21. FAT32 card with an MP3 on it. Flash `test_sd`: file list on the console, then the first MP3 plays.

```
uvx platformio run -e test_tone -t upload --upload-port COM7
```

Each ESP32 gets its own COM number (here COM7 and COM8). `uvx platformio device list` shows it; the CH343 (1A86:55D3) is the `COM` socket.

## Common mistakes

- **Mirrored underside.** Every wire on the underside goes to the mirrored column. Always check against the marked corner.
- **Female headers too close together.** On the first build the headers went into rows N and E for the original ESP32 spacing. The HW678 clone needs O and E; one header had to be desoldered.
- **A bare jumper touches its neighbor.** Neighboring columns are only 2.54 mm apart.
- **Flux spread across the pads.** On one of the first two boards flux and solder ran over several pads around U3 and J4. Clean it off before testing, residue hides bridges.
- **Module with a straight header plugged into U2 or U3.** It lies flat and leans on the ESP32's radio can. Plugged in lying outward it is mirrored: Vin lands on LRC/IO5 and GND on BCLK/IO4. The breadboard modules worked after bending their straight pins 90° (see [step 2](02-pin-headers.md)); check that LRC sits on the antenna side before powering up.
