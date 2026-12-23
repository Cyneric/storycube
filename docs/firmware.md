# Firmware

Current state: three test programs and the main firmware. The main firmware recognizes cards, plays their folders, and saves the position per card. Not yet done: USB drive mode, voice prompts, auto power-off and the low battery warning.

## Platform

- PlatformIO with the Arduino framework for ESP32-S3, platform [pioarduino](https://github.com/pioarduino/platform-espressif32) 55.03.313 (Arduino core 3.3)
- Wi-Fi and Bluetooth stay off
- Libraries:
  - [ESP32-audioI2S](https://github.com/schreibfaul1/ESP32-audioI2S) 3.4.7 for MP3 playback over I2S
  - [MFRC522](https://github.com/miguelbalboa/rfid) 1.4.12 for the RC522. PlatformIO fetches it from GitHub, not from the PlatformIO registry, because the registry was unreachable here.
  - KY-040 without a library, read by interrupt and a state table (`src/app/input.cpp`)
  - TinyUSB (part of the Arduino core) for the planned drive mode

## Build and flash

Install PlatformIO, for example as the VS Code extension, or run it through `uvx platformio`. Connect the board at the socket labeled "COM".

```
uvx platformio run -e test_tone -t upload -t monitor
```

| Environment | What it does |
|---|---|
| `test_tone` | 440/880 Hz test tone on the MAX98357A |
| `test_rfid` | Prints the RC522 version and the UID of each card |
| `test_sd` | Lists the SD card and plays the first MP3 at full volume |
| `storycube` | The actual firmware (default) |

The SD card must be formatted FAT32. The pins are defined in `include/pins.h`.

## Code layout

```
include/pins.h          pin assignment
src/tests/*.cpp         one test program each
src/app/main.cpp        playback, folders, controls
src/app/cards.cpp       RC522: card placed / removed
src/app/input.cpp       rotary encoder and buttons
src/app/progress.cpp    saved position per card (NVS)
src/app/loudness.cpp    mono mix, boost and limiter
```

## Controls

| Action | Result |
|---|---|
| Place a card | plays the card's folder, resumes where it stopped |
| Remove the card | pauses |
| Turn the knob | volume, with an upper limit |
| Press the knob | play/pause |
| Next / back button | next / previous track. Back after more than 3 s jumps to the start of the current track |

## Cards and folders

The SD card holds one folder per card:

```
/cards/<UID>/01.mp3
/cards/<UID>/02.mp3
/cards/<UID>/name.txt   (optional, e.g. "Bedtime stories, part 1")
```

When an unknown card is placed, the box creates `/cards/<UID>/`. Copy the MP3s into that folder on a PC. Tracks play in alphabetical order, so number the files.

Strip embedded cover pictures from the copies on the SD card: `uv run tools/strip_covers.py <SD drive>/cards`. Audio book chapters often carry a 0.5–1 MB cover in every file, and the box reads the whole tag from the card before it plays, which put 1.5 s of silence between chapters (measured with 1 MB covers; without them the gap is the file switch only).

### Gapless chapters

`tools/patch_audio.py` patches ESP32-audioI2S before each `storycube` build. The stock library restarts the I2S output at the first frame of every file and drops up to 186 ms of sound still in the DMA buffer, which cuts off the end of a chapter. The patch restarts it only when the sample rate changes, and reads less from the SD card while parsing the header, so the next chapter can start before the buffer runs empty. All files on a card should share one sample rate. Measured on the box with stripped covers: the next file is ready 120–122 ms after the last frame of the old one, inside the 186 ms buffer.

## Saved position

The box stores the file name and the second per card in the ESP32's NVS flash. It saves when the card is removed, 2 seconds after every track change, when another card is placed, and every 30 seconds during playback, so a power cut loses at most 30 seconds. On resume it goes back 3 seconds. Because the file name is stored and not its number, adding files to the folder does not shift the position. If the saved file is gone, the card starts from the beginning. After the last track the position is cleared.

The volume is not saved yet. After a restart it is 12 of 21.

## Volume

The library volume runs from 0 to 21 on a logarithmic curve, and the knob uses all of it. An equalizer (-6 dB bass, +3 dB midrange) keeps the small speaker from rattling.

`src/app/loudness.cpp` then mixes both channels to mono, adds 6 dB and limits peaks to -3 dB of full scale. The mono mix is needed because the MAX98357A plays only the left channel while its SD pin is at 3.3 V. The limit sits where the amp would start to clip on battery, so connecting GAIN for 12 or 15 dB would not give more clean volume. Simulated with one chapter each from eight audio books, the top step is 8 to 9 dB louder than step 18 without the limiter.

If the box is too loud for a child, lower `kMaxVolume` in `src/app/main.cpp`.

## Planned

- USB drive mode: only through the socket labeled "USB". As soon as a PC is connected, playback pauses and the SD card appears as a drive. After ejecting, the box rescans the card.
- Voice prompts, e.g. "new card"
- Auto power-off after a configurable idle time
- Low battery warning by voice prompt and LED
- Save the volume
