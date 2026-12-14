# Step 6: Power section

In progress. Checks 1–3 and steps 5–7 are done: K6 is built, the converter jumper is reworked to 3V3, and charging through the back wall socket works (about 4 W from a USB-C charger, red LED on the TP4056). Steps 8–12 and 14 are done as well: with the switch on, the ESP32 boots from the battery. Step 13 (measuring 3V3 and VBAT before plugging K3 in) was skipped and is still to be done. On battery the box plays a card through the speaker, and the buttons and the knob work.

On this build the wire from the switch to `VIN` is black, not yellow. Mark it (tape or yellow heat shrink) so it cannot end up on `GND`: there the switch would short the battery. Check with continuity before the first switch-on: `VIN` beeps against `OUT+` only with the switch on, never against `OUT-`; converter `GND` beeps against `OUT-`.

## Goal

The box runs from its battery, charges through the USB-C socket on the back wall, and the switch cuts all power.

## You need

- 18650 pack 1S2P with JST-PH plug
- TP4056 USB-C charger module with protection (six pads)
- USB-C breakout (VISSQH)
- 3.3 V buck-boost converter XL63070 (TPS63070 clone), pads `VIN`, `GND`, `VOUT`, `GND`, `EN`, jumpers `9V`/`5V`/`3V3`. The VGOL module is the fallback.
- Round rocker switch
- 2× 5.1 kΩ resistors, only if the breakout lacks them
- 470 µF electrolytic capacitor, at least 10 V (optional, can be added later)
- JST-XH 2- and 3-pin housings and contacts, silicone wire, heat shrink
- Multimeter

## Checks before soldering

![Multimeter checks](../img/power-checks.png)

1. **Battery polarity.** DC voltage mode, probes on the two contacts of the PH plug. With red on plus the meter shows 3.6–4.2 V, a minus sign means the probes are swapped. Mark plus on the plug.
2. **CC resistors.** Resistance mode on the USB-C breakout: CC1 to G and CC2 to G. About 5.1 kΩ on both means fine. If the meter shows open (OL), solder a 5.1 kΩ resistor from CC1 to G and one from CC2 to G.
3. **Converter output jumper.** Look at the solder jumpers marked `9V`, `5V`, `3V3` under a magnifier. Only `3V3` may be closed. If `9V` or `5V` is bridged from the factory, open it with desoldering braid and close `3V3` with a dot of solder. 9 V on the 3V3 pin destroys the ESP32. The modules bought for this build were sold as "9V" and came with `9V` bridged, so expect to rework this jumper.
4. **Converter at 5 V.** Connect `VIN` and `GND` to 5V and GND of the expansion board, nothing on the output. `VOUT` to `GND` must read 3.2–3.4 V. If it reads nothing, the `EN` pad may need a bridge to `VIN`. Anything else: do not use this module.

## Steps

![Power section wiring](../img/power-section.png)

Every pad of the XL63070 has two holes. Use one hole per wire: the switch wire and the K3 VBAT wire both go onto `VIN`, TP4056 `OUT-` and the K3 GND wire both onto the input `GND`. That forms the VBAT and GND nodes without splices.

5. Cut the PH plug off the battery lead, one wire at a time. Solder the battery lead to the pins of an XH 2-pin header and cover each joint with heat shrink (done this way on both batteries). The charger side gets a crimped XH 2-pin housing on two wires (cable K6). Keep the polarity from check 1, mark plus on header and housing, and measure at the free charger-side wires before soldering them: about 3.7 V with no minus sign. The header pins of an unplugged battery are live: keep it away from metal.
6. Solder the charger side of K6 to `B+` and `B-` of the TP4056.
7. USB-C breakout `V` to TP4056 `IN+`, breakout `G` to TP4056 `IN-`. The breakout pads are printed `V`, `D-`, `D+`, `G` in that order; `D+`/`D-` take the K4 wires. Details and wire lengths: `docs/img/breakout-wiring.png`. The TP4056's own USB socket stays unused.
8. TP4056 `OUT+` to switch contact 1.
9. Switch contact 2 is the VBAT node. Connect converter `VIN`, the capacitor's plus lead and the VBAT wire of cable K3 there.
10. TP4056 `OUT-` is the GND node. Connect converter `GND` (input side), the capacitor's minus lead and the GND wire of K3 there.
11. Converter `VOUT` to the 3V3 wire of K3. The second `GND` pad next to `VOUT` stays unused, it is the same ground.
12. Mount the breakout in the back wall pocket with two M2 × 8 mm screws and nuts, and the switch in its hole. Solder the wires to the breakout only after it sits in the wall.
13. Repeat check 3 with the battery as input (switch on, K3 not plugged in): 3.3 V at the converter output.
14. Plug K3 into J2.

## Check

- Switch off: no voltage at J2.
- Switch on: J2 reads VBAT 3.6–4.2 V and 3V3 3.2–3.4 V. The ESP32 boots.
- A USB-C charger with a C-to-C cable starts charging (red LED on the TP4056). Try a USB-A to C cable too.
- After charging the TP4056 LED turns blue or green.

## Common mistakes

- **Charging while switched on.** The TP4056 has no load sharing. With the box playing it never finishes the charge. Charge with the box switched off.
- **USB and battery at the same time.** While the box is on, do not also power the ESP32 through its own USB socket. Switch the box off to flash through `COM`.
- **Charger does not start with C-to-C.** The CC resistors are missing, see check 2.
- **Parallel batteries.** The second pack is a spare. Never connect both.
