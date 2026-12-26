# Parts list

Everything you need to buy for one KNTRL.

> **Draft.** I haven't built one yet, so no part has been tested in the device. If you order these parts, you do it at your own risk.

## Electronics

| Part | Amount | Good to know |
|---|---|---|
| [Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3](https://www.waveshare.com/esp32-p4-wifi6-touch-lcd-4.3.htm) | 1 | Screen and processor. Number 33874, the version without a camera |
| [Gateron KS-33 Low Profile 2.0](https://www.gateron.com/products/gateron-ks-33-low-profile-20-switch-set) | 12 | I chose Red, which is linear |
| [Gateron Low Profile Hot-swap PCB 2.0 Socket](https://www.gateron.com/products/gateron-low-profile-switch-hot-swap-pcb-socket) | 12 | Must be type **KS-2P02B01-02**, not -01. The shop doesn't show the type, so ask first |
| [Bourns PEC11L-4115F-S0020](https://www.lcsc.com/product-detail/C143799.html) | 3 | Encoders below the knobs |
| [SK6812MINI-E](https://www.lcsc.com/product-detail/C5149201.html) | 20 | Colour lights. Buy a few spares |
| [Pin header 2 x 20, 2.54 mm](https://www.lcsc.com/product-detail/C124383.html) | 1 | Plug for the screen board |
| [Adafruit 4090](https://www.adafruit.com/product/4090) | 1 | USB-C board. The case is made for this one, others won't fit |

## Circuit boards

| Board | Amount | Files |
|---|---|---|
| All-in-one board | 1 | [`PCB/all-in-one`](PCB/all-in-one) |
| Top plate | 1 | [`PCB/top-plate`](PCB/top-plate) |

Both are 1.2 mm thick and black. JLCPCB makes at least 5 of each. The 38 small parts (resistor, diodes, capacitors) can be fitted there too. If you want to solder them yourself, they are in the [circuit board guide](PCB/README.md#all-in-one-board).

For the top plate, choose an outline tolerance of **0.1 mm**, because the switches clip into it.

## Case

- Printed parts, filament and resin: see the [case guide](Case/README.md)
- Screws and heat-set inserts: see [screws and small parts](Case/README.md#screws-and-small-parts)
- Stand and foot plate in aluminium: optional, see [stand and foot plate](Case/README.md#3-stand-and-foot-plate)

## Small stuff

| Part | Amount |
|---|---|
| Thin insulated wire, AWG30, several colours | About 5 m |
| Kapton tape, only for the metal stand | A few cm |
| Hot glue | A little |

Tools: soldering iron with a fine tip, solder, flux, tweezers, multimeter.

## Best order

1. Buy the electronics first.
2. Test them: a real switch has to sit firmly in the [switch opening test](Case/1-fit-tests/01-switch-opening-test.stl), a light has to fit below the switch, and the screen board has to work.
3. Only then order the circuit boards. A mistake found later means new boards.
4. Order the metal stand last, after the printed one fits.
