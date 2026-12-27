# Enclosure

Parametric model in `cad/storycube.py` (build123d). All part dimensions were measured on the delivered parts.

![Enclosure with bumpers](img/enclosure-preview.png)

## Generate the model

```
uv run --with build123d python cad/storycube.py
uv run --with build123d --with matplotlib python cad/storycube.py --preview
```

The script writes to `cad/out/`: one STEP and one STL file per part (STL in print orientation), small test parts, `assembly.step` with every part in place, and with `--preview` a preview image.

## Product image

![Rendered Storycube with a card on top, next to a card box](img/storycube.jpg)

`cad/render.py` renders this picture with Blender Cycles. It uses the real body, lid, bumpers and card box, and adds simple models of the knob, buttons and speaker. The pictures on the cards are drawn by `cad/render_cards.py`.

```
uv run --python 3.13 --with build123d --with bpy --with pillow python cad/render.py --draft
uv run --python 3.13 --with build123d --with bpy --with pillow python cad/render.py
```

`--draft` writes a small, noisy version to `cad/out/render-draft.jpg`. The full render runs on the CPU for several minutes and writes `docs/img/storycube.jpg`. The filament colors are constants at the top of the script.

## Print

The enclosure was printed on an Elegoo Centauri Carbon 2. Any other printer works too if it has:

- a build plate of at least 135 × 135 mm (the body is 130 × 130 × 125 mm, the bumpers 134.4 × 134.4 mm)
- PETG and TPU 95A support. TPU prints best with a direct drive extruder.

The STL files in `cad/out/` are already in print orientation and need no supports. Load them into your own slicer and use the settings listed under the table below. Only `slice.py` is specific to the Elegoo printer.

Hole sizes vary a little between printers. Print `1_test_petg` (or the `test_*.stl` parts) first and check the heat-set inserts, the buttons and the USB-C pocket. If they are too tight or too loose, adjust `INSERT_M3_D`, `INSERT_M25_D` or the other hole sizes at the top of `cad/storycube.py` and export again.

### With ElegooSlicer

```
uv run --with build123d python cad/storycube.py
python cad/slice.py
```

`slice.py` takes the system profiles of the installed ElegooSlicer (Centauri Carbon 2, 0.4 mm nozzle, 0.20mm Standard, Textured PEI Plate), applies the settings below and writes one sliced project file per plate to `cad/out/print/`. Open the file in ElegooSlicer, check it and send it to the printer from there.

| File | Parts | Filament | Time | Material |
|---|---|---|---|---|
| `1_test_petg.3mf` | Test parts: top corner, lid corner, back wall, lid strip, standoff | Elegoo PETG | 1.2 h | 30 g |
| `2_test_tpu.3mf` | Corner of the top bumper | Elegoo TPU 95A | 0.4 h | 5 g |
| `3_body_petg.3mf` | Body | Elegoo PETG | 7.8 h | 284 g |
| `4_lid_cup_clamp_petg.3mf` | Lid, speaker chamber, RFID clamp | Elegoo PETG | 3.1 h | 110 g |
| `5_bumper_top_tpu.3mf` | Top bumper | Elegoo TPU 95A | 2.4 h | 32 g |
| `6_bumper_bottom_tpu.3mf` | Bottom bumper | Elegoo TPU 95A | 2.3 h | 31 g |
| `9_card_box_pla.3mf` | One card box with lid | Elegoo PLA | 1.9 h | 75 g |
| `9_card_box_x2_pla.3mf` | Two card boxes with lids | Elegoo PLA | 3.8 h | 149 g |
| `9_card_box_x4_pla.3mf` | Four card boxes with lids | Elegoo PLA | 7.6 h | 297 g |

The card box and the card rack have their own model scripts, see below. Run them first, or name the plates you want: `python cad/slice.py 3_body_petg`.
PETG: 4 walls, 15 % gyroid, no supports, brim on the test parts and the body. TPU: 3 walls, 20 % gyroid. Times and weights are the slicer's estimates. The slicer warns that the bed temperature is too high for the filament on every plate. That warning comes from Elegoo's own profiles.

## Parts

| Part | File | Print orientation |
|---|---|---|
| Body, 130 × 130 × 125 mm | `body` | floor on the bed, no supports |
| Lid, 5 mm | `lid` | underside on the bed, no supports |
| Speaker chamber, 220 ml | `speaker_cup` | closed end on the bed |
| RFID clamp | `rfid_clamp` | flat side on the bed |
| Top bumper, TPU | `bumper_top` | flat side (later on the lid) on the bed |
| Bottom bumper, TPU | `bumper_bottom` | flat side (the feet) on the bed |

With both bumpers the box measures 134.4 × 134.4 × 135 mm.

## Design

- **Body.** A cube with 130 mm edges, 3 mm walls and a 20 mm radius on the vertical edges. Posts in the four corners carry M3 inserts for the lid screws.
- **Bumpers.** Two TPU 95A rings protect the eight corners and all horizontal edges. They sit in a 0.8 mm rebate, stand 2.2 mm proud and snap into a groove with a bead. The top bumper hooks under the lid edge and covers the four lid screws. To open the box, pull off the top bumper first. The bottom bumper is also the non-slip base.
- **Front.** Speaker grille of 3.5 mm holes. Around the speaker the front wall is 6 mm thick and carries the inserts for the speaker and the chamber.
- **Speaker chamber.** A separate cup (220 ml) screwed over the speaker from the inside and sealed with foam, so the lid needs no sealing surface. The cup has a flange with four tabs at the front. The M3 × 8 screws sit in 10 mm deep bores that an Allen key reaches. The first version with deep guide tubes was almost impossible to screw down.
- **Lid.** Card recess 88 × 56.5 mm, 3.5 mm deep, with a finger scoop on the right. In front of it the encoder in the middle and one button on each side. Four countersunk M3 screws in the corners.
- **RFID.** The RC522 lies under the card recess with its smooth side up, with 1 mm foam in between. The clamp is held by two M3 screws in inserts in the lid. 1.5 mm of material remains under the card.
- **Floor.** A cradle for the battery pack, above it four standoffs for a 70 × 50 mm perfboard with the ESP32, amp and SD module.
- **Back wall.** USB-C breakout on the left, rocker switch on the right (seen from the front).

![Speaker chamber with tabs](img/speaker-cup-v2.png)

## Card rack

An alternative to the card box for a shelf. Written from the plan, never printed.

`cad/card_rack.py` builds a stand for the cards. The cards lie like roof tiles, each on its own ledge, so the bottom 26 mm of every cover stays visible; the generated covers put the title there. The ledge of the next card lies across the card's face, so a card cannot tip out when the rack is shaken or carried. Cards slide in from the right and stick out 8 mm there to grab them; the left side is closed.

```
uv run --with build123d --with matplotlib python cad/card_rack.py --preview
```

| File | Content | Size standing |
|---|---|---|
| `card_rack.stl` | Module for 8 cards, three of them hold 24 | 84 × 137 × 229 mm, about 110 cm³ |
| `card_rack_test.stl` | Two slots, to check the card fit first | 84 × 47 × 73 mm |

Print lying on the closed left wall, no supports, PETG. The right rail bridges 26 mm between the ledges. `CARD_T` (0.95 mm, card plus vinyl cover) sets every slot: measure a covered card and print the test part before a full module. If cards jam, raise `CLEAR`; if they rattle, lower it.

## Card box

Printed in PLA. Cards, magnets and lid fit.

`cad/card_box.py` builds a small box with a magnetic lid to carry and store the cards. Up to 30 cards stand on their long edge one behind the other and stick out 12 mm above the rim to grab them; the lid covers that part. The thick end walls carry four 8 × 2 mm neodymium magnets in the box rim and four in the lid.

```
uv run --with build123d --with matplotlib python cad/card_box.py --preview
uv run python cad/slice.py 9_card_box_pla
```

| File | Content | Size |
|---|---|---|
| `card_box.stl` | Box, printed on its floor | 112 × 38 × 44 mm |
| `card_box_lid.stl` | Lid, printed on its top | 112 × 38 × 16 mm |

Closed: 112 × 38 × 60 mm. A shallow arch on both long sides at the parting line (5 mm high, box and lid half each) takes a thumb to push the lid off against the magnets. Up to four boxes with lids fit on one plate; `9_card_box_x2_pla` holds two, one per Storycube. Glue the magnets flush with a drop of superglue. Check the polarity first: put each lid magnet on the box magnet it will face so they attract, mark the outer side, then glue. If a magnet does not fit the 8.25 mm pocket, change `MAG_D`.

## Heat-set inserts

| Where | Count | Insert (Bolatus kit) |
|---|---|---|
| Lid, RFID clamp | 2 | M3×4×5, the hole is exactly 4 mm deep |
| Body, corner posts | 4 | M3×5×5 |
| Body, front wall (speaker and chamber) | 8 | M3×5×5 |
| Body, standoffs | 4 | M2.5×5×3.5 |

The screw in the RFID clamp may be at most M3 × 8, a longer one pushes through the card recess.

## Measured

Speaker hole spacing 43.5 mm, USB-C breakout hole spacing 16 mm, battery pack 70 × 37.5 × 19 mm including the cable exit (cradle 71 mm with a cable cut-out), perfboard hole spacing 66 × 46 mm, antenna 10 mm off the board center. Inserts, switch and KY-040 match the assumed values.

## Notes and open points

- The perfboard has 2 mm holes. Drill the four corner holes to 2.7 mm for M2.5 screws.
- Depending on the model, the rocker switch only latches in walls up to about 2 mm. With the 3 mm wall, relieve the hole from the inside if needed.
- The bumpers fit on the first two boxes. Check them on your own test print. If they are loose, increase `BEAD` or scale the rings down by 0.5 %. The bead in the top bumper prints as a 0.8 mm overhang in TPU.
- At the top edge the groove leaves the body wall only 1.2 mm thick over 3.5 mm height. If that is too soft on the test print, increase `WALL`.
- The power section (charger, converter) has no holder in the enclosure. Use double-sided tape or hot glue on the back wall.
- The ESP32's COM socket is inside the box. The box has to be opened to flash it or to change the SD card.

## Requirements

- **RFID.** The RC522 sits as close to the card as possible, about 4 mm to the antenna in this design. A test on the breadboard read reliably at that distance. No metal between reader and card.
- **Card recess.** 1–2 mm clearance around the card so laminated cards fit too.
- **Speaker.** Grille printed into the front. Sealed volume of about 150–300 ml behind the speaker, sealed with foam. Some damping wool reduces boominess.
- **Buttons.** 12 mm holes in the 5 mm lid. The encoder gets a counterbore on top so its nut still grips.
- **USB-C.** One socket for charging and data. The breakout (flange 20 × 6.8 × 1.5 mm) sits from the outside in a 1.6 mm pocket in the back wall, the socket flush with the wall, so plugs with thick overmolds fit too. Two M2 screws with nuts hold it. Solder the wires only after the board is pushed through the wall.
- **Battery bay.** Keep the pack from sliding and away from sharp edges and screws.
- **Power switch.** Round rocker, mounting hole about 20 mm. Reachable from outside but hard to flip by accident.
- **Child-safe.** Nothing sticking out, rounded edges, screws that only open with a tool.

## Material

- PETG for the enclosure
- TPU 95A for the two bumpers
- M2.5 and M3 heat-set inserts so the enclosure can be opened often
- Stainless countersunk screws
