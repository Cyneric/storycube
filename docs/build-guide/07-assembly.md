# Step 7: Assembly

Carried out on two boxes.

## Goal

Everything sits in the enclosure, the lid is closed, the bumpers are on.

![Side view in the enclosure](../img/board-assembled.png)

## You need

- Printed parts and inserts from step 1, main board from step 4, cables from step 5, power section from step 6
- Foam 1 mm and 2 mm, damping wool
- Screws: 4× M3 × 6 (speaker), 4× M3 × 8 (speaker chamber), 2× M3 × 8 max (RFID clamp), 4× M3 × 10 countersunk (lid), 4× M2.5 × 6 (main board), 2× M2 × 8 with nuts (USB-C breakout)
- Allen keys, drill 2.7 mm

## Before you start

The SD card and the ESP32's COM socket are out of reach once the lid is closed. Do these first, or you will open the box again:

- Flash the current `storycube` firmware.
- Fill the SD card, see [Cards and stories](../cards.md).

## Steps

### Speaker

![Mounting the speaker and its chamber](../img/speaker-mount.png)

1. Take the speaker wires out of the amp's screw terminal. They have to go through the chamber's cable hole with free ends.
2. Cut a ring from 2 mm foam, about 53 mm outside and 48 mm inside, and stick it on the front of the speaker frame (the cone side). Pierce the four screw holes.
3. Lay the body on its front. Put the speaker cone down onto the four inner inserts, solder tabs towards the bottom of the body (towards the main board). Screw it down with **M3 × 6**, crosswise, until the foam is evenly compressed. Do not use 8 mm screws: the inserts sit in 5 mm blind holes with only 1 mm of wall in front, a longer screw can bottom out and bulge the front. With only M3 × 8 at hand, put a washer under each head.
4. Cut a frame from 2 mm foam matching the chamber flange and stick it on, leaving the four tabs free.
5. Thread the speaker wires from inside through the chamber's cable hole. Put a loose handful of damping wool into the chamber, do not pack it, and keep it off the back of the speaker. Seal the cable hole with a dab of hot glue.
6. Set the chamber over the speaker with the cable hole pointing down. Screw it to the four outer inserts with M3 × 8 through the tabs, using the short leg of the Allen key.

### Back wall and floor

7. Back wall: power switch and USB-C breakout, if not done in step 6. The charger and the converter have no holder. Fix them to the back wall with double-sided tape or hot glue so that no pad touches another board.
8. Put the battery into the cradle, cable towards the cut-out. A strip of foam on top keeps it from hitting the board in a fall.
9. Drill the four corner holes of the main board to 2.7 mm. Put the board on the standoffs and fix it with M2.5 × 6 mm.
10. Plug in the ESP32, the amp and the SD module (card inserted). Connect the speaker wires to the amp's screw terminal.
11. With the switch off, plug in K3 (J2), K4 (J3) and K6 (battery).

### Lid

12. Screw the two buttons into their 12 mm holes.
13. KY-040 from below through the counterbored hole, nut on top. Put the knob on. Leave 1–2 mm between knob and lid, otherwise it cannot be pressed.
14. RC522 smooth side up under the card recess, 1 mm foam in between. Hold it with the RFID clamp and two M3 screws of at most 8 mm.
15. Connect K1 and K2 to the lid parts. With the switch still off, plug **K1 into J1** (back wall side) and **K2 into J4** (speaker side). Both plugs fit both headers, swapping them pulls down the 3.3 V supply.

### Close

16. Switch on and test before closing: place a card, press both buttons, turn and press the knob, listen at full volume. A thin sound means the speaker chamber leaks.
17. Put the lid on and tuck the cables in. Screw it down crosswise with four countersunk M3 × 10 mm, only hand-tight, so the inserts do not turn in the plastic.
18. Press the bottom bumper onto the floor edge and the top bumper over the lid edge until both snap in. The top bumper covers the lid screws, so put it on last.

## Check

- Nothing rattles when the box is shaken gently.
- The lid sits flat, no cable is pinched.
- The bumpers hold when the box is lifted by them.
- A card in the recess starts playback, see [step 8](08-final-test.md).

## Common mistakes

- **RFID screw too long.** A screw longer than M3 × 8 pushes through the card recess.
- **K1 and K2 swapped.** The box does not start or the knob does nothing. Switch off and compare with [step 5](05-cables.md).
- **Rocker switch does not latch.** Some only latch in walls up to about 2 mm. Relieve the hole from the inside with a knife.
- **Speaker chamber leaks.** The sound gets thin. Check the foam frame and the cable hole.
