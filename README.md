# Storycube

Storycube is a homemade audio box for kids. Put an RFID card on top and it plays the stories or music that belong to that card. Take the card off and it pauses, put it back and it continues where it stopped. It needs no Wi-Fi, no app and no account.

It is a custom build, neither TonUINO nor ESPuino. Both projects served as inspiration, but the box runs its own, smaller firmware.

![Enclosure](docs/img/enclosure-preview.png)

## How it works

- An ESP32-S3 reads the card with an RC522 RFID reader and plays MP3s from a microSD card through a MAX98357A amplifier and a 5 cm speaker.
- Every card has its own folder on the SD card, `/cards/<card UID>/`. Placing an unknown card creates its folder. Copy MP3s into it and the card is ready.
- A knob sets the volume and pauses, two buttons skip chapters. The box remembers the position in every story, also after switching off.
- An 18650 battery pack lasts an estimated 20 hours and charges over a USB-C socket on the back.
- The enclosure is a 3D-printed PETG cube of 13 cm with TPU bumpers on the edges.

For now, MP3s go onto the SD card with a card reader. Copying them over USB with the box showing up as a drive is planned.

## Where to start

| You want to | Read |
|---|---|
| build a box | [Build guide](docs/build-guide/README.md), step by step from printing to the final test |
| use the box | [User manual](docs/user-manual.md), one page to print and put in with the box |
| order parts | [Parts list](docs/parts-list.md) |
| change the firmware | [Firmware](docs/firmware.md): build, flash, card folders |
| look up a pin or a wire | [Hardware](docs/hardware.md) and [Main board](docs/board.md) |
| change the enclosure | [Enclosure](docs/enclosure.md): 3D model, print files, inserts |

Quick commands, from the repository root:

```
uvx platformio run -e storycube -t upload          # build and flash the firmware
uv run --with build123d python cad/storycube.py    # export the enclosure to cad/out/
python cad/slice.py                                # slice it for the Elegoo Centauri Carbon 2
```

The enclosure was printed on an Elegoo Centauri Carbon 2, but any printer with at least 135 × 135 mm of build plate that handles PETG and TPU works. Load the STL files into your own slicer, see [Enclosure](docs/enclosure.md#print).

## Status

| Part | Status |
|---|---|
| Breadboard prototype | works: cards play their folders, pause and resume, the position is saved per card, the buttons work. The rotary encoder is not tested yet |
| Enclosure | body, lid and small parts printed, heat-set inserts set. Speaker chamber v2 and the TPU bumpers still to print |
| Main board | two boards built and checked. Amp and SD module play on both (`test_tone`, `test_sd`). With cables K1 and K2, the RC522 reads cards through the lid and knob and buttons work in the `storycube` firmware on both boards |
| Power section | built on both boxes: charging through the back wall socket works, the box plays from the battery with card, buttons and knob working. Still open: voltage check, and the knob press does nothing |
| Firmware still open | USB drive mode, voice prompts, auto power-off, low battery warning |

## Known risks

- The amplifier may hum or be too quiet on battery power. That only shows once the box runs from the battery.
- The SD card is connected over SPI, so USB drive mode will copy slowly, an estimated 0.5 to 1 MB/s. Enough for a few audio books.

## Repository layout

```
src/app/        firmware
src/tests/      test programs for the single modules
include/pins.h  pin assignment
cad/            enclosure model (build123d) and slicing script
docs/           documentation, build guide, user manual
docs/img/       drawings, each as PNG and as HTML for zooming
```

## Drawings

| File | Content |
|---|---|
| [wiring-breadboard.png](docs/img/wiring-breadboard.png) | Breadboard prototype on the expansion board |
| [board.png](docs/img/board.png) | Perfboard: top side with parts, underside with wiring |
| [board-assembled.png](docs/img/board-assembled.png) | Assembled board, top view and side view in the enclosure |
| [wiring-enclosure.png](docs/img/wiring-enclosure.png) | All cables in the enclosure |
| [power-section.png](docs/img/power-section.png) | Power section: charger, switch, converter, K3/K4/K6, step by step |
| [board-checks.png](docs/img/board-checks.png) | Numbered continuity checks on the finished board |
| [cable-k2.png](docs/img/cable-k2.png) | Cable K2 from J4 to the RC522 |
| [cables.png](docs/img/cables.png) | All cables K1-K6 with connectors, pin order and wire colors |
| [header-orientation.png](docs/img/header-orientation.png) | Which pin header goes on which side of each module |
| [crimp.png](docs/img/crimp.png) | Crimping JST-XH and Dupont contacts |
| [power-checks.png](docs/img/power-checks.png) | Multimeter checks before building the power section |
| [enclosure-preview.png](docs/img/enclosure-preview.png) | Enclosure with bumpers, open, and without bumpers |
| [speaker-cup-v2.png](docs/img/speaker-cup-v2.png) | Speaker chamber with tabs |
| [speaker-mount.png](docs/img/speaker-mount.png) | Mounting the speaker and its chamber |
