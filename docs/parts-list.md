# Parts list

As of December 7, 2026. Prices are approximate Amazon prices at the time of ordering.

## Prototype

- [x] diymore ESP32-S3 DevKitC-1 N16R8, pack of 3 with pin headers
- [x] diymore ESP32-S3 GPIO expansion board with 1× ESP32-S3
- [x] GERUI 2× MAX98357A I2S amplifier with 20 Dupont wires (€7.39)
- [x] ALMOCN 4× speaker 5.1 cm, 4 Ω, 10 W (€18.99)
- [x] Binghe 2× RC522 RFID kit (€6.99)
- [x] AZDelivery 50× RFID cards MF S50 / MIFARE Classic 1K, 13.56 MHz (€6.69)
- [x] Create idea 10× microSD module, 3.3 V, SPI (€11.89)
- [x] Taiss 5× KY-040 rotary encoder with knob (€10.99). Connect `+` to 3V3, not 5V
- [x] Gebildet 5× stainless push button 12 mm with wires (€6.99)
- [x] BOJACK breadboard kit: 2× 830, 2× 400 points, jumper wires (€12.99)
- [x] JTAREA JST-XH 2.54 mm connector kit, 600 pieces (€9.99)

## Already on hand

- [x] microSD cards
- [x] Soldering iron and solder
- [x] USB-C cable with data lines
- [x] PETG filament (about 300 g) and TPU
- [x] Heat-set inserts M2.5 and M3 (Bolatus kit, 360 pieces)
- [x] Screws M2.5 and M3, countersunk, stainless
- [x] Multimeter (TANKOOL TK15, current up to 4 A)
- [x] Digital caliper
- [x] Miuzei PCB kit: 21 double-sided perfboards, pin headers, screw terminals, jumper wires
- [x] Glarks SN-28B crimper with 485 Dupont contacts (€17.89). Also crimps JST-XH.

## Power section and assembly

| Done | Part | Recommendation | Amazon search | approx. € |
|---|---|---|---|---|
| [x] | Battery | OWOAOOwl 2× 18650 pack 1S2P, 3.7 V, 5200 mAh, JST-PH 2.0, 70 × 37.5 × 19 mm including the cable exit. Lasts about 20 h at room volume. The second pack is a spare, never connect both in parallel | ordered | 17.99 |
| [x] | Charger module | Aideepen 6× TP4056 USB-C, 1 A, with short-circuit and over-discharge protection. A full charge takes about 6 h | ordered | 7.29 |
| [x] | USB-C breakout | VISSQH 10× USB-C breakout with screw flange, pads V, D-, D+, G and CC1/CC2. The only socket on the box, for charging and data. Measure CC1 and CC2 against G: if the 5.1 kΩ resistors are missing, solder one to each | ordered | 5.99 |
| [x] | 3.3 V converter | VGOL 3× DC-DC buck-boost (SEPIC), 3–15 V to 3.3 V. Replaces the ME6211, which is only sold as a bare SOT-23 chip. Measure the output at 5 V input first, only use it at 3.2–3.4 V | ordered | 12.08 |
| [x] | 3.3 V converter (spare) | XL63070/TPS63070 buck-boost from roboter-bausatz (eBay). Output set by solder jumper: close only `3V3`, keep `9V` and `5V` open. Measure the output before connecting | ordered | 6.94 |
| [x] | Power switch | LILIKAI 5× round rocker switch with wires, mounting hole about 20 mm | ordered | 5.99 |
| [ ] | M2 screws | 2× M2 × 8 mm with nuts for the USB-C breakout, its holes are 2.1 mm | `M2 screws nuts assortment` | 7 |
| [ ] | Resistors | 2× 100 kΩ for the voltage divider, 2× 5.1 kΩ as spares for the CC pins | `resistor assortment 1/4W metal film` | 8 |
| [ ] | Capacitor | 1× electrolytic 470 µF, at least 10 V, across `OUT+`/`OUT-` of the TP4056. The ESP32 and the converter already have their 3.3 V capacitors on board | `electrolytic capacitor assortment` | 8 |
| [x] | Wire | Fermerry silicone wire 26 AWG, 6 colors, 3 m each | ordered | 13.69 |
| [x] | Heat shrink | Eventronic assortment, 600 pieces, 2:1 | ordered | 7.99 |
| [x] | Foam | Connextion 9 sheets, self-adhesive, 1/2/3 mm. Use the 2 mm sheets for the speaker gasket | ordered | 8.54 |
| [ ] | Damping wool | a handful inside the speaker chamber | `speaker damping wool` or `craft wadding` | 5 |

What to check in the search results:

- The USB-C breakout must show the two 5.1 kΩ resistors (marked `512`) on CC1 and CC2 in the description or photo, and D+ and D- must be broken out as pads. Power-only breakouts with just VBUS and GND are not enough.
- Take the 3.3 V version of the converter, not the 5 V one. It says so in the title or on the board.
- The charger module with six pads (`B+`, `B-`, `OUT+`, `OUT-` and two input pads) has the protection circuit. Modules with only `B+` and `B-` do not.
- The rocker switch needs a rating of at least 2 A.

The polarity of the battery's PH plug is not standardized. Check with the multimeter which wire is plus before connecting anything.

## Optional

- [ ] Larger buttons (16 or 19 mm), easier for small hands than 12 mm
- [ ] Laminating pouches for the RFID cards, if they get painted or stickered
- [ ] A second set of parts for a second box. Most packs already contain enough for two
