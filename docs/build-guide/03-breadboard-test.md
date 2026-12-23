# Step 3: Breadboard test

## Goal

Every module works on its own, and the Storycube firmware plays a card's folder on the breadboard. Wiring mistakes show up here, before anything is soldered for good.

![Breadboard wiring](../img/wiring-breadboard.png)

## You need

- ESP32 on the GPIO expansion board, modules from step 2 with straight headers, speaker
- Female-female Dupont wires, breadboard
- microSD card (4–32 GB), formatted FAT32, with a few MP3 files
- An RFID card
- The two buttons and the KY-040 for the last part
- PC with the repository and PlatformIO (`uvx platformio`)

## Ground rules

- Wire only with USB unplugged.
- Power only from USB. The DC jack of the expansion board stays empty.
- RC522, SD module and KY-040 go to **3V3, never 5V**.
- Connect signals to the pin with the matching IOxx label on the expansion board. Take power only from pins labeled `3V3`, `5V` and `GND`.
- The ESP32 has two USB-C sockets. Flash and read the console through the one labeled **COM**. On Windows it shows up as "USB-Enhanced-SERIAL CH343". The other socket (native USB, ID 303A:4001) shows no output from the test programs.

## Steps

### Power

1. Plug the ESP32 onto the expansion board and connect USB at `COM`.
2. Measure `3V3` against `GND`: about 3.3 V. Measure `5V` against `GND`: about 4.8–5.2 V. The first build measured 3.3 V and 5.2 V.
3. Unplug USB.

### Sound

4. Wire the MAX98357A: Vin to 5V, GND to GND, BCLK to IO4, LRC to IO5, DIN to IO6, SD to IO7. GAIN stays unconnected. Six wires in total.
5. Plug in USB at `COM`. Find the port with `uvx platformio device list` (CH343 device).
6. Flash and open the monitor: `uvx platformio run -e test_tone -t upload --upload-port COM6`, then `uvx platformio device monitor -p COM6 -b 115200`. Replace COM6 with your port.

Check: the console prints `[test_tone] I2S running`, the speaker plays a low and a high tone in turns.

### RFID

7. USB off. Wire the RC522: 3.3V to 3V3, GND to GND, SCK to IO15, MISO to IO16, MOSI to IO17, SDA to IO18, RST to IO8. IRQ stays unconnected. Go by the labels on the module, not by counting pins.
8. Flash `test_rfid` and open the monitor.
9. Place a card, remove it, place it again.
10. Repeat with about 4 mm between card and reader (a piece of the printed lid or a stack of cards). That is the distance in the enclosure.

Check: a version line (0x82, 0x88, 0x91, 0x92 or 0xB2 are all fine), then one UID line per placed card, for example `UID 04A1B2C3 (MIFARE 1KB)`. Write the UID down, you need it in step 15.

### SD card

11. USB off. Wire the SD module: 3V3 to 3V3, GND to GND, CS to IO10, MOSI to IO11, CLK to IO12, MISO to IO13.
12. Insert the card until it clicks, contacts facing the board.
13. Flash `test_sd`.

Check: the console lists the files on the card, then the first MP3 plays at full volume.

### Buttons and encoder

14. USB off. Back button: one wire to IO2, the other to GND. Next button: one wire to IO42, the other to GND. Which wire goes where does not matter. The button wires are loose, so either put them into breadboard rows and bridge from there, or crimp Dupont contacts on (see [step 5](05-cables.md)). KY-040: `+` to 3V3, GND to GND, CLK to IO39, DT to IO40, SW to IO41.

### Firmware

15. Put the SD card into a card reader on the PC and create the folder `cards\<UID>` with the UID from step 10, for example `cards\04A1B2C3`. Copy MP3 files into it. Number them so they sort correctly (`01 ...mp3`, `02 ...mp3`).
16. Card back into the module, flash the default environment: `uvx platformio run -e storycube -t upload --upload-port COM6`.
17. Place the card, wait, remove it, place it again. Press next and back. Turn and press the knob.
18. With the card playing, press the reset button on the ESP32 and keep the card on the reader.

Check:

- Placing the card logs `[box] Card 04A1B2C3` (your UID) and `[box] Track 1/... from 0s`, and playback starts.
- Removing it logs `[box] Card removed` and `[box] Paused`. Placing it again logs `[box] Resumed` and playback continues at the same spot.
- Next and back change the track by exactly one per press.
- After the reset, playback continues in the same track, about 3 seconds before where it stopped.

### Current draw

19. Put the multimeter in series into the 5 V supply line, red lead in the "A" socket. Note the current while playing at room volume and at full volume.
20. Move the red lead back to "V" right away. In the "A" socket a voltage measurement shorts the source and blows the fuse.

Expected is roughly 150–500 mA. The number decides the battery runtime. It was not measured on the first build, so [hardware.md](../hardware.md) only has an estimate.

![Multimeter checks](../img/power-checks.png)

## Common mistakes

- **No console output.** The cable is in the native USB socket. Use `COM`.
- **`f_mount failed: (3) The physical drive cannot work`.** The SD card does not answer at all. Usually a loose wire or MOSI/MISO swapped. On the first build, unplugging and re-seating everything fixed it. Lowering the SPI clock did not help.
- **Very quiet sound.** The library volume is logarithmic. The first test ran at 8 of 21 and was barely audible. At 21 it was fine. A speaker without an enclosure also sounds quieter and thinner, because the front and back of the membrane cancel out.
- **Noise instead of tones.** BCLK, LRC and DIN swapped.
- **Amp silent.** SD pin not connected to IO7, the amp stays off.
- **KY-040 on 5V.** The pull-ups on its board then put 5 V on the GPIOs, which damages the ESP32.
