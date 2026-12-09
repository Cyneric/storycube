# Step 2: Pin headers

## Goal

All modules have pin headers in the right orientation and the speaker has wires. You need two sets of modules: one for the breadboard test and one for the main board. Their headers differ.

![Pin header orientation](../img/header-orientation.png)

## You need

- ESP32-S3 DevKitC-1 (for the box: one from the pack of 3), MAX98357A, RC522, microSD module, each with its pin headers
- Straight and right-angle pin headers (RC522 kit and Miuzei kit)
- Breadboard, soldering iron, side cutters, flat-nose pliers
- Two pieces of silicone wire for the speaker

## Steps

### ESP32

1. Push both straight headers with the long pins into the breadboard, put the ESP32 on top and solder from above. The breadboard keeps the pins straight.

### RC522 (same for both sets)

2. Take the **right-angle** header.
3. The black plastic strip and the bent pins go on the **component side**, where the chip and the crystal are. The pins point horizontally away from the board, parallel to it.
4. Solder the short pin ends on the smooth back side. Solder one pin first, check that the strip lies flat and the pins are parallel to the board, then do the other seven.
5. Keep the joints on the back small and trim the protruding ends flush. That side lies under the lid on 1 mm foam.

### MAX98357A and microSD for the breadboard

6. Take the **straight** header. Plastic strip underneath, long pins pointing down.
7. Push the long pins into the breadboard, put the module on top and solder from above.
8. Solder the green screw terminal onto the amp: on the chip side, openings facing outward.

### MAX98357A and microSD for the main board

9. On the main board both modules stand upright in a female header, component side facing the speaker chamber. They need a **right-angle** header with the plastic strip on the **back** (the side without chips). Solder the short ends on the chip side. The module then stands in front of its socket, towards the board edge; the other way round it would hit J4. If you have no right-angle header left, bend straight pins 90° with flat-nose pliers. On the first build the breadboard modules were reused this way: straight header already soldered (plastic underneath, joints on the chip side), all pins grabbed together just behind the plastic and bent down by 90°, away from the terminal, about 1 mm away from the plastic so it does not crack. The module then stands upright in its socket and holds firmly.
10. Before soldering, check that the labels read left to right match the female header on the board (see [board.md](../board.md)). Write down the pin order of both modules.

### Speaker

11. Solder two wires of about 15 cm to the speaker tabs. Polarity does not matter.
12. Clamp the other ends in the amp's screw terminal.

## Check

- All headers are straight and the plastic strip lies flat on the board.
- No solder bridges between neighboring pins. Check with the multimeter's continuity mode if unsure.
- The RC522 back side is flat enough to lie on foam.

## Common mistakes

- **Header on the wrong side of the RC522.** If the plastic strip ends up on the smooth back, the reader no longer lies flat under the lid.
- **Header tilted.** On the first SD module the header leaned. The breadboard trick in step 7 prevents that.
- **Modules for the board with straight headers.** They would lie flat in the female header and hit the ESP32 or the speaker chamber.
- **Right-angle header on the chip side of U2 or U3.** That is correct for the RC522, but on the amp and the SD module it puts the module behind its socket, where it hits J4.
