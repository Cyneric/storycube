# Storycube

Storycube is a homemade audio box for kids. Put an RFID card on top and it plays the stories or music that belong to that card. Take the card off and it pauses, put it back and it continues where it stopped. It needs no Wi-Fi, no app and no account.

It is a custom build, neither TonUINO nor ESPuino. Both projects served as inspiration, but the box runs its own, smaller firmware.

![Finished Storycube with a card on top, next to the open card box](docs/img/storycube-photo.jpg)

<p>
  <img src="docs/img/storycube.jpg" width="63%" alt="Rendered Storycube with a card on top, next to a card box with more cards">
  <img src="docs/img/enclosure-preview.png" width="35.4%" alt="Enclosure drawings: front, back, open and without bumpers">
</p>

## How it works

- An ESP32-S3 reads the card with an RC522 RFID reader and plays MP3s from a microSD card through a MAX98357A amplifier and a 5 cm speaker.
- Every card has its own folder on the SD card, `/cards/<card UID>/`. Placing an unknown card creates its folder. Copy MP3s into it and the card is ready.
- A knob sets the volume and pauses, two buttons skip chapters. Chapters follow each other without a gap. The box remembers the position in every story, also after switching off.
- An 18650 battery pack lasts an estimated 20 hours and charges over a USB-C socket on the back.
- The enclosure is a 3D-printed PETG cube of 13 cm with TPU bumpers on the edges.

## Status

Two boxes are built, closed and working from the battery.

Not done yet:

- **USB drive mode.** The data wires from the back socket to the ESP32 are in place but untested, and the firmware part is missing. Until then, MP3s go onto the SD card with a card reader, and both the SD card and the flashing socket are inside the box.
- Voice prompts, auto power-off, low battery warning, saving the volume.
- Measured values for current draw and runtime. The 20 hours are an estimate.

## Where to start

| You want to | Read |
|---|---|
| build a box | [Build guide](docs/build-guide/README.md), step by step from printing to the final test |
| order parts | [Parts list](docs/parts-list.md) |
| fill cards with stories, print covers | [Cards and stories](docs/cards.md) |
| use the box | [User manual](docs/user-manual.md), one page to print and put in with the box |
| change the firmware | [Firmware](docs/firmware.md): build, flash, controls, sound |
| look up a pin or a wire | [Hardware](docs/hardware.md) and [Main board](docs/board.md) |
| change the enclosure | [Enclosure](docs/enclosure.md): 3D model, print files, inserts, card box |

Quick commands, from the repository root:

```
uvx platformio run -e storycube -t upload          # build and flash the firmware
uv run --with build123d python cad/storycube.py    # export the enclosure to cad/out/
python cad/slice.py                                # slice it for the Elegoo Centauri Carbon 2
```

The enclosure was printed on an Elegoo Centauri Carbon 2, but any printer with at least 135 × 135 mm of build plate that handles PETG and TPU works. Load the STL files into your own slicer, see [Enclosure](docs/enclosure.md#print).

## Safety

This is a hobby project, not a certified toy. You build and use it at your own risk.

- The box contains a lithium-ion battery without a fuse of its own beyond the protection circuit on the charger module. Check the polarity and the converter voltage as described in [step 6](docs/build-guide/06-power-section.md) before you connect anything. A short circuit gets hot within seconds.
- Children should not open the box. Four screws under the top bumper hold the lid.
- Do not leave the box charging unattended until you have watched a full charge.
- The card box has small, strong magnets. They are dangerous when swallowed. Glue them in firmly and keep the box away from small children if one comes loose.

## Repository layout

```
src/app/        firmware
src/tests/      test programs for the single modules
include/pins.h  pin assignment
cad/            3D models (build123d) and slicing script
tools/          cover builder, MP3 cleanup, library patch for the build
docs/           documentation, build guide, user manual
docs/img/       drawings, each as PNG and most as HTML for zooming
```

## Drawings

| File | Content |
|---|---|
| [wiring-breadboard.png](docs/img/wiring-breadboard.png) | Breadboard prototype on the expansion board |
| [header-orientation.png](docs/img/header-orientation.png) | Which pin header goes on which side of each module |
| [board.png](docs/img/board.png) | Perfboard: top side with parts, underside with wiring |
| [board-assembled.png](docs/img/board-assembled.png) | Assembled board, top view and side view in the enclosure |
| [board-checks.png](docs/img/board-checks.png) | Numbered continuity checks on the finished board |
| [wiring-enclosure.png](docs/img/wiring-enclosure.png) | All cables in the enclosure |
| [cables.png](docs/img/cables.png) | All cables K1-K6 with connectors, pin order and wire colors |
| [cable-k2.png](docs/img/cable-k2.png) | Cable K2 from J4 to the RC522 |
| [crimp.png](docs/img/crimp.png) | Crimping JST-XH and Dupont contacts |
| [power-checks.png](docs/img/power-checks.png) | Multimeter checks before building the power section |
| [power-section.png](docs/img/power-section.png) | Power section: charger, switch, converter, K3/K4/K6, step by step |
| [breakout-wiring.png](docs/img/breakout-wiring.png) | USB-C breakout with wire lengths |
| [speaker-mount.png](docs/img/speaker-mount.png) | Mounting the speaker and its chamber |
| [speaker-cup-v2.png](docs/img/speaker-cup-v2.png) | Speaker chamber with tabs |
| [enclosure-preview.png](docs/img/enclosure-preview.png) | Enclosure with bumpers, open, and without bumpers |

## License

The source code, 3D models, drawings and documentation in this repository are under the [MIT License](LICENSE), except `tools/patch_audio.py`.

The firmware links [ESP32-audioI2S](https://github.com/schreibfaul1/ESP32-audioI2S), which is under GPL-3.0. PlatformIO downloads it during the build, it is not part of this repository. A compiled firmware contains that library, so anyone who passes on a compiled firmware has to follow the GPL-3.0 for it. `tools/patch_audio.py` quotes and changes lines of that library and is under GPL-3.0 as well.

The cover builder downloads artwork from TMDB. That artwork belongs to its rights holders and is not part of this repository, see [Cards and stories](docs/cards.md#covers).
