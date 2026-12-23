# Agent instructions

Storycube is an offline RFID audio box: ESP32-S3 firmware (PlatformIO, Arduino), a parametric enclosure (build123d) and build documentation.

## Rules

- Everything in the repository is English: code, comments, docs, drawing labels, commit messages.
- Keep the repository publishable: no names of people the box is built for, no personal data, no real card UIDs, no local user paths, no artwork from films or audio books. Use neutral examples. Commit with a GitHub noreply address.
- Agents may commit and push to `main` without asking. Use conventional commits (`feat:`, `fix:`, `docs:`, `build:`, `chore:`, ...).
- Docs that describe steps not yet done on real hardware say so ("Written from the plan, not yet carried out").
- When pins, wiring or dimensions change, update the matching reference doc (`docs/hardware.md`, `docs/board.md`, `docs/enclosure.md`) and the drawing in `docs/img/` in the same commit.

## Commands

```
uvx platformio run                                  # build the firmware (add -e test_tone etc. for the test programs)
uvx platformio run -e storycube -t upload --upload-port COM6
uv run --with build123d python cad/storycube.py     # STEP/STL to cad/out/
python cad/slice.py                                 # sliced .3mf to cad/out/print/
uv run tools/strip_covers.py <SD drive>/cards       # remove cover pictures, changes files in place
```

Environments: `storycube` (firmware), `test_tone`, `test_rfid`, `test_sd`.

## Gotchas

- Flash and read the console through the ESP32 socket labeled COM (CH343, 1A86:55D3). Each ESP32 gets its own COM number (breadboard COM6, main boards COM7 and COM8 so far); check with `uvx platformio device list` before flashing. The native USB socket (303A:4001) shows no output from the test programs.
- MFRC522 is pulled from GitHub (`miguelbalboa/rfid#1.4.12`) because the PlatformIO registry was unreachable from this machine.
- The ESP32 clone in use (HW678) has 25.4 mm between its pin rows, not 22.86 mm like the original DevKitC-1. Board positions in `docs/board.md` use the labels printed on the perfboard (columns 1–24, rows A–R), headers in O and E.
- Card folders on the SD card are `/cards/<UID>/`.
- `tools/patch_audio.py` patches ESP32-audioI2S before each `storycube` build and stops the build if the library source does not match. Check both patches when you change the library version.
- `src/app/loudness.cpp` must not include `Audio.h`: the header declares `audio_process_i2s` as weak, which would disable the limiter.
- License: MIT, but `tools/patch_audio.py` and compiled firmware are GPL-3.0 because of ESP32-audioI2S. Do not commit compiled firmware or library source.
- Drawings in `docs/img/*.html` are rendered to PNG with headless Chromium from `%LOCALAPPDATA%\ms-playwright\chromium-*`. Use a fresh `--user-data-dir` and a `?v=<random>` query on every render, otherwise Chrome serves the cached old page. Do not name JS functions `top` or other window globals.
- PowerShell: run native tools through `cmd /c "... 2>&1"`, otherwise stderr output turns into errors. Set `PYTHONIOENCODING=utf-8` for PlatformIO.
