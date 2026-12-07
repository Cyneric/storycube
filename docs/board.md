# Main board

The main board is a 50 × 70 mm perfboard (18 × 24 holes, double-sided) from the Miuzei kit. It sits on the four standoffs above the battery. The power section (TP4056, 3.3 V converter, switch, USB-C breakout, 470 µF capacitor) is not on this board. It sits at the back wall and connects through J2 and J3.

![Layout and wiring](img/board.png)

The drawing as HTML for zooming in the browser: [img/board.html](img/board.html).

![Assembled board, top view and side view in the enclosure](img/board-assembled.png)

The MAX98357A and the microSD module stand upright in their female headers, component side facing the speaker chamber. For that they need a right-angle pin header (like the RC522), or straight pins bent 90° with pliers. Modules with a straight header would lie flat and hit the ESP32 or the speaker chamber. Before plugging them in, check that the labels on the component side, read left to right, match the female header.

## Grid and orientation

Coordinates are (column, row), seen from above on the component side. Columns 0–23 run left to right, rows 0–17 top to bottom. Row 0 faces the back wall, row 17 the speaker. Mark the top left corner on both sides with a pen before soldering.

Underside: flip the board like a book page (left and right swap, the back wall edge stays at the top). Column c is then mirrored to the right, rows stay the same.

## Parts (top side)

| Part | Position | Pins in column order |
|---|---|---|
| ESP32 header B, female header 22-pin | row 4, columns 1–22 | GND TX RX 1 2 42 41 40 39 38 37 36 35 0 45 48 47 21 20 19 GND GND |
| ESP32 header A, female header 22-pin | row 13, columns 1–22 | 3V3 3V3 RST 4 5 6 7 15 16 17 18 8 3 46 9 10 11 12 13 14 5V GND |
| J1 controls, JST-XH 7-pin | row 1, columns 3–9 | GND, 3V3, PREV, NEXT, SW, DT, CLK |
| J2 power, JST-XH 3-pin | row 1, columns 12–14 | VBAT, 3V3, GND |
| J3 USB data, JST-XH 3-pin | row 1, columns 18–20 | GND, D+, D- |
| J4 RC522, JST-XH 7-pin | row 15, columns 8–14 | SCK, MISO, MOSI, SDA, RST, GND, 3V3 |
| U2 MAX98357A, female header 7-pin, module stands | row 17, columns 1–7 | LRC, BCLK, DIN, GAIN, SD, GND, Vin |
| U3 microSD, female header 6-pin, module stands | row 17, columns 15–20 | 3V3, CS, MOSI, CLK, MISO, GND |
| R1, R2 100 kΩ (later) | R1 (3,6)–(3,10), R2 (5,6)–(5,10), lying under the ESP32 | |

The pin order of U2 and U3 is assumed. Read the labels on your own modules before wiring.

Insert the JST-XH headers with the latch towards the nearest board edge: up for J1–J3, down for J4.

## Wiring (underside)

### Bare jumpers

Straight connections across neighboring pads. Strip a piece of silicone wire completely, twist and tin it, lay it over the pads and solder it at every hole.

| From | To | Signal |
|---|---|---|
| (5,1) J1 PREV | (5,4) IO2 | Back button |
| (6,1) J1 NEXT | (6,4) IO42 | Next button |
| (7,1) J1 SW | (7,4) IO41 | Encoder button |
| (8,1) J1 DT | (8,4) IO40 | Encoder B |
| (9,1) J1 CLK | (9,4) IO39 | Encoder A |
| (19,1) J3 D+ | (19,4) IO20 | USB D+ |
| (20,1) J3 D- | (20,4) IO19 | USB D- |
| (8,15) J4 SCK | (8,13) IO15 | |
| (9,15) J4 MISO | (9,13) IO16 | |
| (10,15) J4 MOSI | (10,13) IO17 | |
| (11,15) J4 SDA | (11,13) IO18 | |
| (12,15) J4 RST | (12,13) IO8 | |
| (16,17) U3 CS | (16,13) IO10 | |
| (17,17) U3 MOSI | (17,13) IO11 | |
| (18,17) U3 CLK | (18,13) IO12 | |
| (19,17) U3 MISO | (19,13) IO13 | |

Do not connect these, even though they line up in the same column: (4,1) J1 3V3 with (4,4) IO1, (13,15) J4 GND with (13,13) IO3, (14,15) J4 3V3 with (14,13) IO46, (15,17) U3 3V3 with (15,13) IO9, (20,17) U3 GND with (20,13) IO14.

### Insulated wires

Silicone wire, stripped only at the ends. Colors: GND black, 3V3 red, VBAT yellow, signals white or blue.

| No. | From | To | Net |
|---|---|---|---|
| G1 | (1,4) ESP GND | (3,1) J1 GND | GND |
| G2 | (3,1) J1 GND | (14,1) J2 GND | GND |
| G3 | (14,1) J2 GND | (18,1) J3 GND | GND |
| G4 | (18,1) J3 GND | (22,4) ESP GND | GND |
| G5 | (22,4) ESP GND | (22,13) ESP GND | GND |
| G6 | (22,13) ESP GND | (20,17) U3 GND | GND |
| G7 | (20,17) U3 GND | (13,15) J4 GND | GND |
| G8 | (13,15) J4 GND | (6,17) U2 GND | GND |
| V1 | (13,1) J2 3V3 | (4,1) J1 3V3 | 3V3 |
| V2 | (4,1) J1 3V3 | (1,13) ESP 3V3 | 3V3 |
| V3 | (2,13) ESP 3V3 | (14,15) J4 3V3 | 3V3 |
| V4 | (14,15) J4 3V3 | (15,17) U3 3V3 | 3V3 |
| B1 | (12,1) J2 VBAT | (7,17) U2 Vin | VBAT |
| S1 | (1,17) U2 LRC | (5,13) IO5 | signal |
| S2 | (2,17) U2 BCLK | (4,13) IO4 | signal |
| S3 | (3,17) U2 DIN | (6,13) IO6 | signal |
| S4 | (5,17) U2 SD | (7,13) IO7 | signal |

Unused: (4,17) U2 GAIN, (21,13) ESP 5V.

### Later: battery measurement

| No. | From | To |
|---|---|---|
| bare | (3,6) – (4,6) – (5,6) | divider midpoint |
| bare | (4,6) – (4,5) – (4,4) | midpoint to IO1 |
| R3 | (3,10) R1 | (7,17) U2 Vin, VBAT |
| R4 | (5,10) R2 | (1,4) ESP GND |

## Cables to parts off the board

![Wiring in the enclosure](img/wiring-enclosure.png)

As HTML for zooming: [img/wiring-enclosure.html](img/wiring-enclosure.html).

Everything on the board is soldered. Anything that has to come apart when the box is opened, or that may be replaced later, gets a connector: JST-XH at the board, Dupont at modules with a pin header. In the power section everything is soldered, only the battery gets a connector.

The cable side always carries the XH housing with crimped contacts, which plugs onto the headers J1–J4. Wire 26 AWG, contacts crimped with the SN-28B in the smallest die they fit. Before filling a housing, plug the empty housing onto its header and mark pin 1 on both. See [build guide step 5](build-guide/05-cables.md).

| Cable | Length | Board side | Other end |
|---|---|---|---|
| K1 lid controls | approx. 20 cm | XH 7-pin on J1 | KY-040: Dupont 5-pin in header order (CLK, DT, SW, +, GND). Buttons: soldered to PREV or NEXT and GND, heat shrink |
| K2 RC522 | approx. 20 cm | XH 7-pin on J4 | Dupont 4-pin (SDA, SCK, MOSI, MISO) and Dupont 3-pin (GND, RST, 3.3V), IRQ unused |
| K3 power | approx. 10 cm | XH 3-pin on J2 | soldered: VBAT to the node behind the switch, 3V3 to the converter output, GND to the converter ground |
| K4 USB data | approx. 10 cm | XH 3-pin on J3, only D+ and D- used | soldered to D+ and D- of the USB-C breakout, wires twisted |
| K5 speaker | exists | screw terminal on the MAX98357A | soldered to the speaker |
| K6 battery | approx. 5 cm | XH 2-pin on the battery lead | XH 2-pin on wires from `B+`/`B-` of the TP4056. Measure the polarity first and mark plus on the housing |

K1 runs a single GND wire to the lid. At the lid it splits to both buttons and the KY-040. Insulate that joint with heat shrink.

For K4 the GND pin of J3 stays unused. The ground of the USB-C breakout is tied to the TP4056 input and with it to the battery minus before the protection circuit. A second link to the board ground would bypass the protection. USB data still works because both grounds are joined through the protection MOSFET.

### Power section (soldered)

| From | To |
|---|---|
| USB-C breakout `V` | TP4056 `IN+` |
| USB-C breakout `G` | TP4056 `IN-` |
| Battery (through K6) | TP4056 `B+` / `B-` |
| TP4056 `OUT+` | switch, contact 1 |
| switch, contact 2 | VBAT node: converter `IN+`, capacitor 470 µF (+), K3 VBAT |
| TP4056 `OUT-` | GND node: converter `IN-`/`GND`, capacitor (−), K3 GND |
| converter `OUT+` | K3 3V3 |

Only connect the converter once it measures 3.2–3.4 V.

## Order

1. Mark the corner (top left, both sides).
2. ESP32 female headers: plug both headers onto the ESP32, set it on the board, solder the two corner pins of each header, pull the ESP32 off, solder the rest.
3. Female headers for U2 and U3, then J1–J4.
4. Bare jumpers.
5. Insulated wires, GND first, then 3V3, VBAT, and S1–S4 last.
6. Check with the multimeter, without the ESP32 and without modules: continuity for every row of the tables. No continuity between GND, 3V3 and VBAT. No continuity between neighboring jumpers.
7. Trim protruding pins and wire ends on the underside, the board sits above the battery.

While J2 is connected and the box is switched on, do not power the ESP32 through its own USB socket as well. Switch the box off to flash through `COM`.
