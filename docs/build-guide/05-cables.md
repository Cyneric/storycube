# Step 5: Cables

K1 and K2 are built on both boxes and `test_rfid` reads a card through the lid on both boards. With the `storycube` firmware, knob, knob press and both buttons work on both boards (check in the serial console: `Volume`, `Paused`/`Resumed`, `Track n/m`). The buttons only react while a card with MP3s in `/cards/<UID>/` lies on the reader. K3, K4 and K6 are built with the power section (step 6): K6 with a soldered XH header on the battery side, K4 soldered to the breakout pads `D+`/`D-`, K3 soldered to the converter.

A common mistake with K1: the XH housing filled mirrored, black on R10 instead of R4. Compare every filled plug with the front view in `cables.png` before plugging it in.

K1 and K2 both end in a 7-pin XH plug and fit both J1 and J4. Swapped, the RC522 sits on the controls header and the board's 3V3 rail collapses as soon as the reader is attached; the knob does nothing. This happened on both boxes. Mark the plugs (tape or paint: K1 → J1 in row R at the back wall, K2 → J4 in row C at the speaker side) and only plug or unplug them with the box switched off and USB disconnected.

## Goal

The cables K1–K6 connect the main board with the lid, the power section, the USB socket and the battery. Each one is checked wire by wire with the multimeter.

![Wiring in the enclosure](../img/wiring-enclosure.png)

![Cables, connectors and wire colors](../img/cables.png)

## You need

- Crimper SN-28B, JST-XH contacts and housings (2-, 3- and 7-pin), Dupont contacts and housings (3-, 4- and 5-pin)
- Silicone wire 26 AWG, heat shrink
- Female–female Dupont jumpers, about 20 cm, from the breadboard kit (for K2 and K1)
- Multimeter

## How to crimp

![Crimping](../img/crimp.png)

1. Use the female contacts, the ones with the closed square box at the front. At the back they have two pairs of open tabs: the small front pair grips the bare strands, the rear pair grips the insulation.
2. If the wire end is tinned, cut it off. Strip about 2.5 mm, only as long as the front tabs. Twist the strands lightly.
3. Put the contact in the smallest die it fits into without bending the tabs yet. The open tabs face the curved side of the jaws. Close the crimper one or two clicks until the ratchet holds the contact.
4. Push the wire in from the back. Bare strands under the front tabs but not into the box, insulation under the rear tabs.
5. Squeeze until the ratchet releases by itself.
6. Pull hard on the wire. If the contact comes off, cut it and crimp a new one.
7. Push the contact into the housing with the small locking tab facing the window, until it clicks.

Before filling any XH housing: plug the empty housing onto its header on the board and mark pin 1 on both. Otherwise the cable ends up mirrored.

Practice on a spare piece of wire first.

## Cables

| Cable | Length | Board side | Other end |
|---|---|---|---|
| K1 lid controls | approx. 20 cm | XH 7-pin on J1 | KY-040: Dupont 5-pin (CLK, DT, SW, +, GND). Buttons: pre-wired red and black leads, red to PREV or NEXT, black into the GND splice |
| K2 RC522 | approx. 20 cm | XH 7-pin on J4 | Dupont 4-pin (SDA, SCK, MOSI, MISO) and 3-pin (GND, RST, 3.3V), IRQ unused |
| K3 power | approx. 10 cm | XH 3-pin on J2 | soldered in the power section, see [step 6](06-power-section.md) |
| K4 USB data | approx. 10 cm | XH 3-pin on J3, only D+ and D- | soldered to D+ and D- of the USB-C breakout, wires twisted |
| K5 speaker | exists | screw terminal on the MAX98357A | soldered to the speaker in step 2 |
| K6 battery | approx. 5 cm | XH 2-pin between the battery lead and `B+`/`B-` of the TP4056 | see [step 6](06-power-section.md) |

## K2: RC522

![Cable K2](../img/cable-k2.png)

The quickest way: take seven 20 cm female–female Dupont jumpers and cut each one at one end only. The kept end is the finished Dupont side, only the XH side needs crimping.

1. Plug an empty 7-pin XH housing onto J4 and mark the end over C9 (SCK, pin 1) on the housing.
2. Strip the cut ends 2–2.5 mm, do not tin them. Crimp XH contacts on all seven, then push them into the housing from the marked end: **SCK, MISO, MOSI, SDA, RST, GND, 3V3**.
3. Lift the locking tab of each kept Dupont contact with a needle and pull it out of its single housing. Push them into a 4-pin housing **SDA, SCK, MOSI, MISO** and a 3-pin housing **GND, RST, 3.3V**, matching the RC522 header. IRQ stays free.
4. The wires cross between the two ends. That is intended: J4 and the RC522 use a different pin order. Jumper colors are random, so write down which color is which signal.

With silicone wire instead of jumpers: the insulation is thicker. If the rear tabs of a contact no longer close around it, crimp only the strands and cover the transition with heat shrink.

## Other cables

1. K2 first, then K1. These are the longest cables with the most crimping. 20 cm lets you open the lid and lay it next to the box without unplugging anything.
2. K1 carries a single GND wire to the lid, because J1 has only one GND pin. At the lid it joins three ground wires (KY-040 GND and the black lead of each button): slide heat shrink onto the J1 wire, strip all four ends about 8 mm, twist them together, solder, shrink. The buttons come with red and black leads and have no polarity. Red goes to PREV (J1 pin 3) or NEXT (J1 pin 4); if the leads reach the board, crimp them straight into the XH housing, otherwise extend them and cover the joint with heat shrink. Both signal leads are red, so tape the NEXT one first. Swapped buttons are harmless: back and next just trade places.
3. Before filling any XH housing: pin 1 is the lowest-numbered column of its header (J1 R4, J2 R13, J3 R19, J4 C9). The per-cable drawings in `docs/img/cables.png` show each board-side housing as you see it looking at its locking nose, wires leaving to the right: hold the housing the same way and fill it in the order shown (pin 1 is at the bottom for J1–J3, at the top for J4). The two views at the start of the same image show the plugs on the board: the top view shows the wire color over each hole and which way each locking nose points (J1–J3 towards the back wall, J4 towards the speaker side); the front view shows each filled plug as you see it from the speaker side, wires up. Seen from there, the J1 plug reads black, red, red, red, blue, green, yellow from left to right. Compare every plug with the front view before pushing it in; if the colors run the other way, the housing is filled mirrored.
4. K4: two twisted wires, D+ and D-. The GND pin of J3 stays unused.
5. K3 and K6 come with the power section in step 6.

## Check

- Each cable, wire by wire: continuity from the XH pin to the right pin at the other end, matching the table in [board.md](../board.md).
- No continuity between neighboring wires.
- K2 plugged into the board with the RC522 attached, `test_rfid` reads a card.
- K1 plugged in, the firmware reacts to both buttons and the knob.

## Common mistakes

- **Strands in the box.** The pin no longer fits in.
- **Stripped too long.** The rear tabs grip bare copper instead of insulation and the wire breaks later.
- **Wrong die.** Too large and the crimp does not hold, too small and the contact gets crushed.
- **Crimping into a filled housing.** Crimp all contacts of a cable first, then push them into the housing.
- **GND on K4.** Do not connect the GND pin of J3. It would bypass the battery protection, see [board.md](../board.md).
