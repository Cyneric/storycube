# Step 8: Final test

Playback, controls, volume and charging work on the first two boxes. Current draw, runtime and the drop test have not been measured yet.

## Goal

The box works without a PC and is safe to hand over.

## Checklist

### Playback

- [ ] Switch on, place a known card: playback starts within about a second.
- [ ] Remove the card: playback pauses. Place it again: it resumes at the same spot.
- [ ] Next and back each change the track by one. Back after 3 seconds restarts the current track.
- [ ] A chapter plays to its last word and the next one follows without a gap or a click.
- [ ] The knob changes the volume in both directions, pressing it pauses and resumes.
- [ ] Switch off while playing, switch on, place the card: it resumes within about 30 seconds of where it stopped.
- [ ] An unknown card creates a new folder under `/cards/` and plays nothing.

### Volume

- [ ] Set the maximum volume in the closed box and listen from about 30 cm. If it is too loud for a child, lower `kMaxVolume` in `src/app/main.cpp` and flash again.
- [ ] Nothing scratches or rattles at full volume.
- [ ] No hum or hiss in pauses.

### Power

- [ ] Current draw at room volume, measured in series in the battery line. Compare it with the estimate in [hardware.md](../hardware.md).
- [ ] A USB-C charger with a C-to-C cable charges the box. A USB-A to C cable does too.
- [ ] Watch one full charge. The LED on the charger module changes color at the end, and nothing gets hot.
- [ ] Play a full battery down at room volume and note the runtime. The estimate is about 20 hours.

### Enclosure

- [ ] No sharp edges, no loose parts, all screws covered by the bumpers or flush.
- [ ] The box survives a drop from table height onto a carpet without a reset or a loose connector.

### Content and hand-over

- [ ] Every card in the set has its folder with MP3s and a `name.txt`, see [Cards and stories](../cards.md).
- [ ] Every card has a cover.
- [ ] [User manual](../user-manual.md) printed and in the box.
