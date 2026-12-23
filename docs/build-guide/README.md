# Build guide

This guide walks through building one Storycube from the parts list to the finished box. Each step has the same structure:

- **Goal.** What is done at the end of the step.
- **You need.** Parts and tools for this step only.
- **Steps.** One action per numbered line.
- **Check.** A reading or a visible result that proves the step worked.
- **Common mistakes.** Problems that happened on the first build.

Pin assignments, wire lists and dimensions are not repeated here. The steps link to the reference documents instead:

- [Parts list](../parts-list.md)
- [Hardware and pin assignment](../hardware.md)
- [Main board](../board.md)
- [Enclosure](../enclosure.md)
- [Firmware](../firmware.md)
- [Cards and stories](../cards.md)

## Steps

| Step | Content | Carried out on two boxes |
|---|---|---|
| [1. Enclosure](01-enclosure.md) | print the parts, set the heat-set inserts | yes |
| [2. Pin headers](02-pin-headers.md) | solder headers to the modules, speaker wires | yes |
| [3. Breadboard test](03-breadboard-test.md) | test every module, run the firmware | yes, on one breadboard |
| [4. Main board](04-main-board.md) | headers, connectors, jumpers, wires on the perfboard | yes |
| [5. Cables](05-cables.md) | crimp the cables to the lid, power section and USB socket | yes, except the data transfer over K4 |
| [6. Power section](06-power-section.md) | battery, charger, converter, switch | yes |
| [7. Assembly](07-assembly.md) | everything into the enclosure | yes |
| [8. Final test](08-final-test.md) | checklist before handing the box over | partly, see there |

Do the steps in this order. The breadboard test finds faulty modules before they are soldered in, and everything has to work before the lid goes on: the SD card and the flashing socket are inside.

The box contains a lithium-ion battery. Read the [safety notes](../../README.md#safety) first.

## Tools

- Soldering iron with a fine tip and a conical tip for the inserts, solder
- Multimeter (voltage, resistance, continuity, current up to 4 A)
- Digital caliper
- Crimper SN-28B or similar, for JST-XH and Dupont
- Side cutters, wire stripper, flat-nose pliers
- Allen keys for M3 (2 mm for countersunk, 2.5 mm for cylinder head) and M2.5
- 3D printer for PETG and TPU 95A (built with an Elegoo Centauri Carbon 2)
- PC with [PlatformIO](https://platformio.org/) or `uv`, a USB-C cable with data lines

## For the people using the box

The [user manual](../user-manual.md) explains the box to its users: switching on, cards, volume and charging. Print it and put it in with the box.
