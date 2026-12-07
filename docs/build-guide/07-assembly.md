# Step 7: Assembly

Written from the plan, not yet carried out. Correct it while building.

## Goal

Everything sits in the enclosure, the lid is closed, the bumpers are on.

![Side view in the enclosure](../img/board-assembled.png)

## You need

- Printed parts and inserts from step 1, main board from step 4, cables from step 5, power section from step 6
- Foam 1 mm and 2 mm, damping wool
- Screws: 4× M3 × 6–8 (speaker), 4× M3 × 8 (speaker chamber), 2× M3 × 8 max (RFID clamp), 4× M3 × 10 countersunk (lid), 4× M2.5 × 6 (main board), 2× M2 × 8 with nuts (USB-C breakout)
- Allen keys, drill 2.7 mm

## Steps

### Speaker

1. Cut a ring from 2 mm foam, about 53 mm outside and 48 mm inside, and stick it on the speaker frame.
2. Lay the body on its front. Screw the speaker to the four inner inserts with M3 × 6–8 mm.
3. Cut a frame from 2 mm foam matching the chamber flange and stick it on.
4. Put a handful of damping wool into the chamber. Lead the speaker wires out through the cable hole and seal the hole with a dab of hot glue.
5. Screw the chamber to the four outer inserts with M3 × 8 mm, using the short leg of the Allen key.

### Back wall and floor

6. Back wall: power switch and USB-C breakout, if not done in step 6.
7. Put the battery into the cradle, cable towards the cut-out. A strip of foam on top keeps it from hitting the board in a fall.
8. Drill the four corner holes of the main board to 2.7 mm. Put the board on the standoffs and fix it with M2.5 × 6 mm.
9. Plug in the ESP32, the amp and the SD module (card inserted). Connect the speaker wires to the amp's screw terminal.
10. Plug in K3 (J2), K4 (J3) and K6 (battery).

### Lid

11. Screw the two buttons into their 12 mm holes.
12. KY-040 from below through the counterbored hole, nut on top. Put the knob on.
13. RC522 smooth side up under the card recess, 1 mm foam in between. Hold it with the RFID clamp and two M3 screws of at most 8 mm.
14. Connect K1 and K2 to the lid parts and plug them into J1 and J4.

### Close

15. Switch on and test before closing: place a card, press the buttons, turn the knob.
16. Put the lid on, tuck the cables in, screw it down with four countersunk M3 × 10 mm.
17. Press the bottom bumper onto the floor edge and the top bumper over the lid edge until both snap in.

## Check

- Nothing rattles when the box is shaken gently.
- The lid sits flat, no cable is pinched.
- The bumpers hold when the box is lifted by them.
- A card in the recess starts playback, see [step 8](08-final-test.md).

## Common mistakes

- **RFID screw too long.** A screw longer than M3 × 8 pushes through the card recess.
- **Rocker switch does not latch.** Some only latch in walls up to about 2 mm. Relieve the hole from the inside with a knife.
- **Speaker chamber leaks.** The sound gets thin. Check the foam frame and the cable hole.
