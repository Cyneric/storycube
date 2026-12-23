# Parts list

Parts used for the first two boxes. Prices are approximate Amazon prices in Germany from December 2026. Most packs contain enough for two boxes or more. The quantity column shows what one finished box needs.

The modules exist from many sellers. Pin order and size can differ, so read the labels on your own module and measure before you print or solder.

## Electronics

| Per box | Part | Bought as | approx. € |
|---|---|---|---|
| 1 | ESP32-S3 DevKitC-1 N16R8 | diymore, pack of 3 with pin headers. This clone has 25.4 mm between its pin rows, see [board.md](board.md#grid-and-orientation) | |
| 1 | MAX98357A I2S amplifier | GERUI, 2 pieces with 20 Dupont wires | 7.39 |
| 1 | Speaker 5.1 cm, 4 Ω, 10 W | ALMOCN, 4 pieces | 18.99 |
| 1 | RC522 RFID reader | Binghe, 2 pieces | 6.99 |
| 1 per story | RFID card MIFARE Classic 1K, 13.56 MHz | AZDelivery, 50 pieces | 6.69 |
| 1 | microSD module, 3.3 V, SPI | Create idea, 10 pieces | 11.89 |
| 1 | microSD card, FAT32 | any brand, 4–32 GB | |
| 1 | KY-040 rotary encoder with knob | Taiss, 5 pieces. Connect `+` to 3V3, not 5V | 10.99 |
| 2 | Push button 12 mm with wires | Gebildet, 5 pieces, stainless | 6.99 |
| 1 | Perfboard 50 × 70 mm, 18 × 24 holes, labelled | Miuzei PCB kit with pin headers and screw terminals | |
| 1 set | JST-XH 2.54 mm connectors | JTAREA kit, 600 pieces | 9.99 |
| 1 set | Dupont contacts and housings | in the crimper kit, see Tools | |

For the breadboard test you also need one extra ESP32 or the same one, a GPIO expansion board (diymore) and a breadboard kit with jumper wires (BOJACK, €12.99).

## Power section

| Per box | Part | Bought as | approx. € |
|---|---|---|---|
| 1 | Battery pack 18650 1S2P, 3.7 V, 5200 mAh, 70 × 37.5 × 19 mm including the cable exit | OWOAOOwl, 2 packs, JST-PH 2.0. One pack per box, never connect two in parallel | 17.99 |
| 1 | TP4056 charger module, 1 A, with protection | Aideepen, 6 pieces, USB-C | 7.29 |
| 1 | USB-C breakout with screw flange | VISSQH, 10 pieces, pads V, D-, D+, G and CC1/CC2 | 5.99 |
| 1 | 3.3 V buck-boost converter XL63070 (TPS63070 clone) | roboter-bausatz on eBay. Ships with the `9V` jumper closed, rework it to `3V3` | 6.94 |
| 1 | Round rocker switch, 20 mm hole, at least 2 A | LILIKAI, 5 pieces with wires | 5.99 |

What to check when you buy:

- The USB-C breakout needs 5.1 kΩ resistors (marked `512`) on CC1 and CC2, and D+ and D- as pads. Without the resistors, solder one from each CC pad to G.
- The charger module needs six pads (`B+`, `B-`, `OUT+`, `OUT-` and two input pads). Modules with only `B+` and `B-` have no protection circuit.
- The polarity of the battery's PH plug is not standardized. Measure which wire is plus before connecting anything.

Optional:

- Electrolytic capacitor 470 µF, at least 10 V. It smooths the battery voltage during loud passages. Both boxes run without it, see [hardware.md](hardware.md#power-supply).
- 2× 100 kΩ resistors to measure the battery voltage. The firmware does not use them yet.
- VGOL SEPIC converter (3–15 V to 3.3 V) as a replacement for the XL63070. Not tested in a box.

## Enclosure and small parts

| Per box | Part | Bought as | approx. € |
|---|---|---|---|
| about 400 g | PETG filament | | |
| about 65 g | TPU 95A filament | | |
| 14 | Heat-set inserts M3×5×5 | Bolatus kit, 360 pieces | |
| 2 | Heat-set inserts M3×4×5 | same kit | |
| 4 | Heat-set inserts M2.5×5×3.5 | same kit | |
| 4 | Screws M3 × 6 | speaker | |
| 4 | Screws M3 × 8 | speaker chamber | |
| 2 | Screws M3 × 8, not longer | RFID clamp | |
| 4 | Countersunk screws M3 × 10 | lid | |
| 4 | Screws M2.5 × 6 | main board | |
| 2 | Screws M2 × 8 with nuts | USB-C breakout | 7 |
| | Silicone wire 26 AWG, 6 colors | Fermerry, 3 m each | 13.69 |
| | Heat shrink 2:1 | Eventronic, 600 pieces | 7.99 |
| | Self-adhesive foam 1 mm and 2 mm | Connextion, 9 sheets | 8.54 |
| a handful | Damping wool | | 5 |

For the [card box](enclosure.md#card-box): about 75 g PLA and 8 neodymium magnets 8 × 2 mm. For the [covers](cards.md#covers): printable adhesive vinyl and a corner punch.

## Tools

- Soldering iron with a fine tip and a conical tip for the inserts
- Crimper SN-28B with Dupont contacts (Glarks, 485 pieces, €17.89). It also crimps JST-XH.
- Multimeter with a current range of at least 1 A
- Digital caliper, side cutters, wire stripper, Allen keys
- 3D printer for PETG and TPU
- microSD card reader, USB-C cable with data lines
