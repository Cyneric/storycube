# Hardware and pin assignment

## Components

| Component | Purpose | Notes |
|---|---|---|
| ESP32-S3 DevKitC-1 N16R8 | Controller, USB drive | 16 MB flash, 8 MB octal PSRAM. Two USB-C sockets: "USB" (native USB, for drive mode) and "COM" (UART, for flashing and the serial console). No charger IC on board, the regulator is an AMS1117. The clone used here (diymore, marked HW678 on the back) has its pin rows 25.4 mm apart, not 22.86 mm like the Espressif original. |
| MAX98357A | I2S amplifier, mono, 3 W | Vin 2.5–5.5 V. GAIN unconnected = 9 dB. The SD pin switches the amp off and is wired to a GPIO. |
| Speaker 5.1 cm, 4 Ω | Sound | Needs a sealed volume of about 150–300 ml. |
| RC522 | RFID reader, 13.56 MHz | Clone chips report version 0x82, 0x88 or 0xB2, which is fine. Reads reliably through 4 mm. |
| MF S50 cards | MIFARE Classic 1K | The box only uses the card's UID and never writes to the card. |
| microSD module 3.3 V | Audio storage | Connect to 3V3. Check the pin order printed on the module before wiring. |
| KY-040 | Volume, press = play/pause | Connect "+" to 3V3, never to 5V. SW uses the internal pull-up. |
| 2× push button 12 mm | Next and back | Between GPIO and GND, internal pull-up. |

## Pin assignment

The SD card and the RC522 sit on separate SPI buses so that reading cards does not interrupt playback. The RC522 uses the default bus (SPI2) because the MFRC522 library always uses `SPI`. The SD card gets its own `SPIClass(HSPI)`.

| Component | Signal | GPIO |
|---|---|---|
| MAX98357A | BCLK | 4 |
| MAX98357A | LRC | 5 |
| MAX98357A | DIN | 6 |
| MAX98357A | SD (shutdown) | 7 |
| microSD (SPI3) | CS | 10 |
| microSD (SPI3) | MOSI | 11 |
| microSD (SPI3) | SCK | 12 |
| microSD (SPI3) | MISO | 13 |
| RC522 (SPI2) | SCK | 15 |
| RC522 (SPI2) | MISO | 16 |
| RC522 (SPI2) | MOSI | 17 |
| RC522 (SPI2) | SDA/SS | 18 |
| RC522 (SPI2) | RST | 8 |
| KY-040 | CLK (A) | 39 |
| KY-040 | DT (B) | 40 |
| KY-040 | SW (play/pause) | 41 |
| Button | Back | 2 |
| Button | Next | 42 |
| Battery divider 2× 100 kΩ | ADC1 | 1 |
| Onboard LED | RGB | 48 (38 on some revisions) |

Spare: 9, 14, 21, 47.

Do not use:

- 0, 3, 45, 46: strapping pins that affect booting
- 19, 20: native USB (D-/D+), needed for drive mode
- 35, 36, 37: used by the octal PSRAM
- 43, 44: UART0, wired to the COM socket

![Breadboard wiring](img/wiring-breadboard.png)

## Power supply

On the breadboard everything runs from USB. RC522, SD module and KY-040 are on 3V3, the MAX98357A on 5V.

In the finished box:

- Battery: 18650 pack 1S2P, 3.7 V, 5200 mAh. At about 250 mA that is roughly 20 hours. The current draw is an estimate, it has not been measured.
- Charger: TP4056 with protection (DW01), 1 A. The battery goes to `B+`/`B-`, the box to `OUT+`/`OUT-`. Every USB charger delivers 1 A, so a faster charger brings nothing.
- The module has no load sharing. If the box plays while charging, the module never finishes the charge cleanly. Switch the box off to charge.
- A buck-boost module (XL63070, a TPS63070 clone, 2–16 V in, output set to 3.3 V by solder jumper) feeds 3V3 directly: `VIN` from `OUT+` behind the switch, `VOUT` to 3V3, `GND` to the common ground. The AMS1117 on the ESP32 board drops too much voltage for battery use. A VGOL SEPIC module (3–15 V to 3.3 V) is a possible replacement, not tested in a box.
- The MAX98357A runs directly from the battery voltage behind the switch.
- Optional: a 470 µF electrolytic capacitor between the battery voltage behind the switch and GND. In loud passages the amp draws short current peaks, and the voltage dips on the thin wires. The capacitor covers these peaks. Without it, a weak battery can cause crackling or a restart at high volume. Both boxes run without it so far.
- Optional: a 2× 100 kΩ divider from the battery voltage to GPIO 1, to measure it. The holes are planned on the board, the firmware does not use it yet.
- A real power switch sits between `OUT+` and the rest of the box.

### One USB-C socket for charging and data

The box has a single socket, a USB-C breakout with 5.1 kΩ resistors on CC1 and CC2. Without them, USB-C chargers with a C-to-C cable do not switch on their 5 V. The socket on the TP4056 module may lack these resistors, so it stays unused inside the box.

| Breakout | Goes to |
|---|---|
| V | TP4056 input `+` |
| G | TP4056 input `-` |
| D- | GPIO 19 |
| D+ | GPIO 20 |

Keep the data wires short and twisted. The data wires are soldered on both boxes but untested, because the firmware has no drive mode yet.

## Connectors

Inside the box, JST-XH 2.54 mm for the cables between the board and the lid, the power section and the USB socket. The battery pack comes with JST-PH 2.0. Details in [board.md](board.md).
