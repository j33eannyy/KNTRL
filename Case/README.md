# The case

All files to print KNTRL, sorted in the order you need them. The stand and the foot plate can be printed or milled from aluminium.

> **Draft.** Nothing has been printed or tested yet. Print the fit tests first.

| Folder | What it's for |
|---|---|
| [`1-fit-tests`](1-fit-tests) | Print these first. They show if everything fits and are not part of the finished device |
| [`2-parts`](2-parts) | The parts of the device |
| [`3-stand/3d-print`](3-stand/3d-print) | Stand and foot plate for printing |
| [`3-stand/cnc-optional`](3-stand/cnc-optional) | The same two parts for CNC milling, optional |
| [`source`](source/README.md) | The editable CAD files, if you want to change something |

Times and weights are estimates for one piece from PrusaSlicer: Prusa CORE One, HF 0.4 nozzle, `0.15mm SPEED`, PETG. "3x" or "12x" in a file name is how many you need. No supports, unless the table says so.

## 1. Fit tests

| File | Amount | Material | Time | Weight | Shows |
|---|---|---|---|---|---|
| `01-switch-opening-test.stl` | 1 | Any | 6 min | 2 g | If a real switch clips in firmly |
| `02-keycap-fit-test-resin.stl` | 1 | The resin of the keycaps | | | Which of five sizes fits the switch. Three dots is the size used in the keycap |
| `03-top-plate-test.stl` | 1 | Any | 29 min | 10 g | Stands in for the [black circuit board](../PCB/README.md) |
| `04-dummy-screen-board.stl` | 1 | Any, **with supports** | 59 min | 27 g | Stands in for the screen |
| `05-dummy-key-12x.stl` | 12 | Any | 10 min | 2 g | Stands in for switch and keycap |
| `06-dummy-encoder-3x.stl` | 3 | Any | 11 min | 1 g | Stands in for the encoder below a knob |

## 2. Parts

| File | Amount | Material | Time | Weight |
|---|---|---|---|---|
| `01-case-bottom.stl` | 1 | Opaque PETG or ASA | 1 h 17 min | 41 g |
| `02-rim-translucent.stl` | 1 | Clear PETG, [own settings](#rim-and-light-spine) | 1 h 55 min | 19 g |
| `03-light-spine-translucent.stl` | 1 | Clear PETG, [own settings](#rim-and-light-spine) | 4 min | 1 g |
| `04-light-channel-white.stl` | 1 | White | 9 min | 1 g |
| `05-knob-3x.stl` | 3 | 2 neutral, 1 in blue | 18 min | 3 g |
| `06-stops.stl` | 1, contains four discs | Any | 1 min | under 1 g |
| `07-grip-ring-tpu.stl` | 1 | TPU, or cut it from self-adhesive rubber | | |
| `08-keycap-12x-resin.stl` | 12 | Tough or ABS-like resin | | |

- **Measure the USB-C board before you print the case bottom.** The opening is made for the [Adafruit 4090](https://www.adafruit.com/product/4090), but its size comes from the board file and not from a real one.
- **Keycaps:** print one first and try it. Tilt it by 20 to 30 degrees and put all supports on the inside, but not into the cross.

### Rim and light spine

Print both from the same spool of clear or natural PETG, without any colour. Printed PETG looks frosted, not like glass, and that is the look I want. The rim has no lights of its own. Only the light spine and the keys glow.

| Setting | Value | Why |
|---|---|---|
| Perimeters | 10 | Solid lines all the way through, so no infill pattern shows |
| Infill | 100 % | No hollow spots |
| Speed | 30 mm/s outside, 40 mm/s inside | Fewer bubbles, clearer look |
| Seam | Rear | Hidden at the back |
| Supports | Off | Not needed |

- Dry the filament first. Moisture makes bubbles and haze.
- Print the light spine first. It takes 4 minutes and shows if you like the look.
- Planned filament: Prusament PETG Clear for these two, Prusament PETG Signal White for the case, the light channel and two knobs.
- These settings slice without errors, but I haven't printed them yet.

## 3. Stand and foot plate

**Start with the printed ones.** They have the same shape as the milled ones, so you can check the fit before you pay for metal.

| | 3D print | CNC, optional |
|---|---|---|
| Stand | `stand.stl`, 1 h 14 min, 35 g, **with organic supports** | `stand.step` and `stand-drawing.pdf`, about 223 g |
| Foot plate | `foot-plate.stl`, 39 min, 24 g | `foot-plate.step` and `foot-plate-drawing.pdf`, about 79 g |
| Screws | Cut their own thread. Only good for a few times | Real threads |
| Weight | Light, so the device tips more easily | Heavy, stands more firmly |

Settings for the CNC order:

| | Stand | Foot plate |
|---|---|---|
| Size | 154 x 57 x 20 mm | 140 x 80 x 3 mm |
| Material | Aluminium 6061 | Aluminium 6061 |
| Threads | 5 x M2.5 and 4 x M3, see the drawing | None |
| Finish | Bead blasted and anodised, silver | The same |

- Upload the STEP file and the drawing together. The threads are only on the drawing.
- The stand has undercuts all around and very likely needs 5-axis milling. I don't know the price yet.
- **Metal stand:** put two layers of Kapton tape into the pocket for the plug. The pins of the plug end 0.3 mm above the metal and could cause a short circuit.

## Screws and small parts

Everything else you need to buy is in the [parts list](../PARTS.md).

| Part | Amount | Where |
|---|---|---|
| Heat-set insert M2.5, 3 mm long, for 3.5 mm holes | 6 | Case |
| Socket head screw M2.5 x 6 | 6 | Top plate |
| Screw M2.5 x 4 | 3 | Screen board |
| Countersunk screw M2.5 x 6 | 5 | Case to stand |
| Countersunk screw M3 x 8 | 4 | Foot plate to stand |

## Assembly

1. Metal stand only: put the Kapton tape into the pocket. Screw the stand to the case bottom from the inside. Leave the foot plate off for now.
2. Solder the wires to the USB-C board, press it onto its two pegs at the rear and fix it with hot glue.
3. Lay the cable of the [all-in-one board](../PCB/README.md) to the right, put the white light channel over it and press it onto its two rests.
4. Lead the single wires along the rear wall to the right.
5. Cut the soldered pins of the plug to about 2 mm and push the plug onto the screen board. **Check 5 V and GND with a multimeter first.**
6. Lay the screen board in from above, so that the plug goes into the pocket of the stand. Tighten its three screws from below.
7. Put on the rim and the top plate and tighten the six screws.
8. Screw on the foot plate and stick the grip ring below it.

**Never plug a cable into the rear USB port and into a port on the screen board at the same time.** Both are connected inside.
