# Main board

The main board is a 50 × 70 mm perfboard (18 × 24 holes, double-sided) from the Miuzei kit. It sits on the four standoffs above the battery. The power section (TP4056, 3.3 V converter, switch, USB-C breakout) is not on this board. It sits at the back wall and connects through J2 and J3.

![Layout and wiring](img/board.png)

The drawing as HTML for zooming in the browser: [img/board.html](img/board.html).

![Assembled board, top view and side view in the enclosure](img/board-assembled.png)

The MAX98357A and the microSD module stand upright in their female headers, component side facing the speaker chamber. For that they need a right-angle pin header (like the RC522), or straight pins bent 90° with pliers. Modules with a straight header would lie flat and hit the ESP32 or the speaker chamber. Before plugging them in, check that the labels on the component side, read left to right, match the female header.

## Grid and orientation

Positions use the labels printed on the top side of the board: columns 1–24 from left to right, rows A–R from bottom to top. Hold the board with "50X70MM" at the top: row R faces the back wall, row A the speaker chamber. A position like O5 means row O, column 5.

The underside has no labels. Flip the board like a book page (left and right swap, row R stays at the top): column 1 is then on the right, column 24 on the left. Count from the edge, or mark R1 on both sides with a pen.

The ESP32 clone used here (HW678) has its pin rows 25.4 mm apart, 10 holes. The Espressif original has 22.86 mm. With the original, header B would move to row N and the jumpers from J1 and J3 would get one hole longer.

## Parts (top side)

| Part | Position | Pins left to right |
|---|---|---|
| ESP32 header B, female header 22-pin | O2–O23 | GND TX RX 1 2 42 41 40 39 38 37 36 35 0 45 48 47 21 20 19 GND GND |
| ESP32 header A, female header 22-pin | E2–E23 | 3V3 3V3 RST 4 5 6 7 15 16 17 18 8 3 46 9 10 11 12 13 14 5V GND |
| J1 controls, JST-XH 7-pin | R4–R10 | GND, 3V3, PREV, NEXT, SW, DT, CLK |
| J2 power, JST-XH 3-pin | R13–R15 | VBAT, 3V3, GND |
| J3 USB data, JST-XH 3-pin | R19–R21 | GND, D+, D- |
| J4 RC522, JST-XH 7-pin | C9–C15 | SCK, MISO, MOSI, SDA, RST, GND, 3V3 |
| U2 MAX98357A, female header 7-pin, module stands | A2–A8 | LRC, BCLK, DIN, GAIN, SD, GND, Vin |
| U3 microSD, female header 6-pin, module stands | A16–A21 | 3V3, CS, MOSI, CLK, MISO, GND |
| R1, R2 100 kΩ (optional) | R1 L4–H4, R2 L6–H6, lying under the ESP32 | |

The ESP32 sits with the antenna on the left and the USB sockets on the right. Columns 1 and 24 stay free in rows O and E.

The pin order of U2 and U3 is read from the component side with the pins at the bottom. The U3 order is assumed. Read the labels on your own module before wiring.

U2 and U3 need a right-angle header with the plastic on the back of the module (see [step 2](build-guide/02-pin-headers.md)). The module then stands in front of its socket, towards the board edge. The other way round it would stand behind the socket and hit J4.

Insert the JST-XH headers with the latch towards the nearest board edge: up for J1–J3, down for J4. J1–J3 sit in the top row so that their plugs clear the ESP32, which reaches almost to row P.

## Wiring (underside)

### Bare jumpers

Straight connections across neighboring pads in one column, all on the underside. Column X is the X-th hole counted from the right edge there. Strip a piece of silicone wire completely, twist and tin it, lay it over the pads and solder it at every hole.

| From | To | Signal |
|---|---|---|
| R6 J1 PREV | O6 IO2 | Back button |
| R7 J1 NEXT | O7 IO42 | Next button |
| R8 J1 SW | O8 IO41 | Encoder button |
| R9 J1 DT | O9 IO40 | Encoder B |
| R10 J1 CLK | O10 IO39 | Encoder A |
| R20 J3 D+ | O20 IO20 | USB D+ |
| R21 J3 D- | O21 IO19 | USB D- |
| C9 J4 SCK | E9 IO15 | |
| C10 J4 MISO | E10 IO16 | |
| C11 J4 MOSI | E11 IO17 | |
| C12 J4 SDA | E12 IO18 | |
| C13 J4 RST | E13 IO8 | |
| A17 U3 CS | E17 IO10 | |
| A18 U3 MOSI | E18 IO11 | |
| A19 U3 CLK | E19 IO12 | |
| A20 U3 MISO | E20 IO13 | |

Do not connect these, even though they line up in the same column: R5 J1 3V3 with O5 IO1, R19 J3 GND with O19 IO21, C14 J4 GND with E14 IO3, C15 J4 3V3 with E15 IO46, A16 U3 3V3 with E16 IO9, A21 U3 GND with E21 IO14.

### Bare runs and hold points

Longer bare connections run along free pads. Each run is soldered at both ends, at every corner and at the hold points listed. Hold points are free pads where the wire gets a small dot of solder so it lies flat and cannot drift towards its neighbor.

| Run | Path | Hold points | Net |
|---|---|---|---|
| GND top | R15 – Q15 – Q19 – R19 | Q15, Q17, Q19 | GND |
| GND rail | Q22 – Q24, then column 24 down to A24; branches O24–O23, E24–E23, A24–A21 | Q24, N24, K24, H24, C24, A24, A22 | GND |
| GND bottom | A7 – B7 – B14 – C14 | B7, B10, B12, B14 | GND |
| 3V3 rail | R5 – Q5 – Q1, then column 1 down to G1, row G to G15; branch G2–E2 | Q5, Q3, Q1, N1, K1, G1, G4, G8, G12 | 3V3 |
| 3V3 bottom | C15 – C16 – B16 – A16 | C16, B16 | 3V3 |
| S3 DIN | A4 – D4 – D7 – E7 | C4, D4, D7 | signal |
| S4 SD | A6 – C6 – C8 – E8 | B6, C6, C8 | signal |

Hold points on the straight jumpers: P for R → O, C for A → E. C → E needs none.

The bare runs pass close to pins of other nets: Q4 under R4 (J1 GND), O1 next to O2 (ESP GND), G4 and G6 under the later resistor legs H4 and H6, C16 and B16 next to the U3 jumper in column 17. Keep the solder on those pads small and check for bridges.

### Insulated wires

Insulated wires cross the bare runs. They are soldered only at their two ends and held flat with a dab of hot glue or a strip of Kapton tape at the marked points (white squares in the drawing). Colors: GND black, 3V3 red, VBAT yellow, signals white or blue.

| No. | From | Route | To | Net |
|---|---|---|---|---|
| G1 | R4 J1 GND | along the top edge, above row R | R15 J2 GND | GND |
| G2 | Q19 | short hop over the D+/D- jumpers (columns 20, 21) | Q22 | GND |
| G3 | C14 J4 GND | up to D14, along row D | D24, GND rail | GND |
| V1 | R14 J2 3V3 | down to P14, along row P | Q5, 3V3 rail | 3V3 |
| V2 | G15, end of the 3V3 rail | straight down over E15 | C15 J4 3V3 | 3V3 |
| B1 | R13 J2 VBAT | down column 13 to row H, left to between columns 8 and 9, down | A8 U2 Vin | VBAT |
| S1 | A2 U2 LRC | up column 2, right between rows D and E | E6 IO5 | signal |
| S2 | A3 U2 BCLK | up column 3, right between rows C and D | E5 IO4 | signal |

Unused: A5 U2 GAIN, E22 ESP 5V. O2, O22 (GND) and E3 (3V3) stay unconnected on the board; the ESP32 joins them internally.

### Optional: battery measurement

Not built on the first two boxes, and the firmware does not read it yet.

| No. | From | To |
|---|---|---|
| bare | L4 – L5 – L6 | divider midpoint |
| bare | L5 – M5 – N5 – O5 | midpoint to IO1 |
| R3 | H4 R1 | A8 U2 Vin, VBAT (insulated, between columns 7 and 8) |
| R4 | H6 R2 | O2 ESP GND (insulated) |

## Cables to parts off the board

![Wiring in the enclosure](img/wiring-enclosure.png)

As HTML for zooming: [img/wiring-enclosure.html](img/wiring-enclosure.html).

Everything on the board is soldered. Anything that has to come apart when the box is opened, or that may be replaced later, gets a connector: JST-XH at the board, Dupont at modules with a pin header. In the power section everything is soldered, only the battery gets a connector.

The cable side always carries the XH housing with crimped contacts, which plugs onto the headers J1–J4. Wire 26 AWG, contacts crimped with the SN-28B in the smallest die they fit. Before filling a housing, plug the empty housing onto its header and mark pin 1 on both. See [build guide step 5](build-guide/05-cables.md).

| Cable | Length | Board side | Other end |
|---|---|---|---|
| K1 lid controls | approx. 20 cm | XH 7-pin on J1 | KY-040: Dupont 5-pin in header order (CLK, DT, SW, +, GND). Buttons: pre-wired red and black leads, red to PREV or NEXT, black into the GND splice |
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
| switch, contact 2 | VBAT node: converter `IN+`, K3 VBAT, optional capacitor 470 µF (+) |
| TP4056 `OUT-` | GND node: converter `IN-`/`GND`, K3 GND, optional capacitor (−) |
| converter `OUT+` | K3 3V3 |

Only connect the converter once it measures 3.2–3.4 V.

## Order

1. ESP32 female headers: plug both headers onto the ESP32, set it into O2–O23 and E2–E23, solder the two corner pins of each header, pull the ESP32 off, solder the rest.
2. Female headers for U2 (A2–A8) and U3 (A16–A21), then J1–J4.
3. Bare jumpers.
4. Bare runs (GND, 3V3, S3, S4) with their hold points.
5. Insulated wires last: G1–G3, V1, V2, B1, S1, S2.
6. Check with the multimeter, without the ESP32 and without modules: continuity for every row of the tables. No continuity between GND, 3V3 and VBAT. No continuity between neighboring jumpers.
7. Trim protruding pins and wire ends on the underside, the board sits above the battery.

For tests before the power section exists, a female–female Dupont jumper from J2 VBAT (R13) to J2 3V3 (R14) feeds the amp from the ESP32's 3.3 V. Remove it before K3 goes onto J2.

While J2 is connected and the box is switched on, do not power the ESP32 through its own USB socket as well. Switch the box off to flash through `COM`.
