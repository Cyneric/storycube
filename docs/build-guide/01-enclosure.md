# Step 1: Enclosure

## Goal

Body, lid, speaker chamber, RFID clamp and both bumpers are printed. All 18 heat-set inserts are in place.

![Enclosure](../img/enclosure-preview.png)

## You need

- About 450 g PETG and 70 g TPU 95A. The slicer reports 421 g PETG for all plates, so a single 300 g leftover is not enough.
- Heat-set inserts: 14× M3×5×5, 2× M3×4×5, 4× M2.5×5×3.5 (Bolatus kit naming: thread × length × outer diameter)
- Soldering iron, ideally with an insert tip, otherwise a blunt conical tip
- A few M3 screws, 20–30 mm long, as a guide for the front wall inserts

## Steps

### Print

1. Generate the files: `uv run --with build123d python cad/storycube.py`, then `python cad/slice.py`. Details in [enclosure.md](../enclosure.md).
   With a printer other than the Elegoo Centauri Carbon 2, skip `slice.py` and load the STL files from `cad/out/` into your own slicer with the settings from [enclosure.md](../enclosure.md). The printer needs at least 135 × 135 mm of build plate and must handle TPU 95A.
2. Open `cad/out/print/3_body_petg.3mf` in ElegooSlicer, check the filament profile matches your spool, and print. 7.8 h.
3. Print `4_lid_cup_clamp_petg.3mf` (lid and RFID clamp; skip or discard the old chamber on this plate) and `4b_speaker_cup_v2_petg.3mf` (the chamber with tabs).
4. Print `2_test_tpu.3mf` and press the TPU corner onto the body corner with the lid in place. If it holds, print `5_bumper_top_tpu.3mf` and `6_bumper_bottom_tpu.3mf`.

If you want to check fits before spending 280 g on the body, print `1_test_petg.3mf` first. It contains the top corner, a lid corner, the back wall with the USB pocket and switch hole, the lid controls strip and one standoff.

### Set the inserts

| Where | Count | Insert | Direction |
|---|---|---|---|
| Body, top of the four corner posts (lid screws) | 4 | M3×5×5 | from above, body standing |
| Body, standoffs on the floor (perfboard) | 4 | M2.5×5×3.5 | from above, body standing |
| Body, front wall inside, the 4 holes close around the grille (speaker) | 4 | M3×5×5 | from inside, see below |
| Body, front wall inside, the 4 outer holes (speaker chamber) | 4 | M3×5×5 | from inside, see below |
| Lid underside, one hole before and one behind the card recess (RFID clamp) | 2 | M3×4×5 | from below, lid upside down |

5. Set the soldering iron to about 230 °C for PETG.
6. Place the insert on the hole with the narrow end down.
7. Put the tip into the insert and let it sink in vertically with very little pressure. Let the heat do the work.
8. Stop when it is flush, pull the iron straight out.
9. Immediately press something flat and metal on it (the back of pliers) for 5 seconds so it cools level.
10. Start with a standoff on the floor. It is the easiest place to repair.

The 8 inserts in the front wall face backwards, and a soldering iron does not fit horizontally inside the body. Use a screw as a guide:

11. Turn an M3×5×5 insert 1–2 turns onto an M3 screw of 20–30 mm, narrow end away from the screw head.
12. With the body standing, put the insert into the front wall hole. The screw now points horizontally to the back.
13. Reach in through the top opening and touch the **rim of the insert** with the tip at an angle. Brass conducts well, after 5–10 seconds it is hot enough.
14. Push the screw head straight forward with your other hand or a wooden stick until the insert is flush.
15. Remove the iron, keep pushing for about 10 seconds, then unscrew.
16. Do the 4 speaker holes first, then hold the speaker against them and check that all four screws grip. Then the 4 outer chamber holes.

## Check

- Every insert is flush and straight. A screw turned in does not make the insert spin.
- The lid surface above the two RFID clamp inserts is not bulged.
- The speaker can be screwed to the front with four M3 × 6–8 mm screws.

## Common mistakes

- **M3 inserts are hard to push.** The insert has 5 mm outer diameter, the hole 4 mm, so it displaces a lot of plastic. Give it time. In the lid go very slowly, only 1 mm of material remains above the insert.
- **M2.5 inserts are loose.** 3.5 mm outer diameter in a 3.3 mm hole is not much. If one spins with the screw, push the next one deeper or add a drop of superglue.
- **Melted body wall.** When heating the front wall inserts, the iron must not touch the inner wall or the rim of the opening. A piece of aluminum foil over the rim protects it.
- **Old speaker chamber.** The chamber v1 has deep guide tubes that a normal screwdriver cannot reach. Use the v2 chamber from plate 4b.
