# The circuit boards

KNTRL has two boards of its own, drawn in KiCad 10, revision A0. The screen, the processor and Wi-Fi are on a ready-made board, the Waveshare ESP32-P4-WIFI6-Touch-LCD-4.3.

> **Draft.** Nothing has been built or tested yet. If you order these files, you do it at your own risk.

| Board | What it does | Files |
|---|---|---|
| **All-in-one** | Keys, knobs and lights | [Circuit](all-in-one/circuit.pdf), [layout](all-in-one/layout.pdf), [KiCad and order files](all-in-one) |
| **Top plate** | The black surface you see, no parts on it | [Layout](top-plate/layout.pdf), [KiCad and order files](top-plate) |

[`library`](library) holds the parts that KiCad doesn't have. Keep the folders next to each other, otherwise KiCad can't find them.

## All-in-one board

![Upper side and underside of the all-in-one board](../preview/board.webp)

The key sockets and the encoders are missing in the picture, because they have no 3D model.

- 79.0 x 76.9 mm, 1.2 mm thick, two copper layers
- 12 hot-swap sockets and 3 knob buttons in a grid of 4 columns and 4 rows, one diode each
- 20 lights in one chain: 12 shine up through the switches, 8 light the spine beside the screen
- 20 wires to the screen board

| Part | Amount | Type |
|---|---|---|
| LED1 to LED20 | 20 | SK6812MINI-E |
| C1 to C20 | 20 | 100 nF 50 V, size 0805 |
| C21 | 1 | 10 uF 50 V, size 0805 |
| R1 | 1 | 330 ohm, size 0805 |
| D1 to D16 | 16 | 1N4148W, SOD-123 |
| Key sockets | 12 | Gateron KS-2P02B01-02 |
| ENC1 to ENC3 | 3 | Bourns PEC11L-4115F-S0020 |

### Cable to the screen board

"Pin" is the pin on the 2 x 20 header of the screen board.

| J1 | Pin | Signal | | J1 | Pin | Signal |
|---|---|---|---|---|---|---|
| 1 | 1 | 5 V | | 11 | 17, GPIO22 | Column 2 |
| 2 | 3 | 5 V | | 12 | 19 | GND |
| 3 | 5 | GND | | 13 | 20, GPIO29 | Column 4 |
| 4 | 8, GPIO2 | Light data | | 14 | 22, GPIO30 | Row 1 |
| 5 | 11, GPIO5 | Knob 3 B | | 15 | 24, GPIO31 | Row 2 |
| 6 | 12, GPIO3 | Knob 2 B | | 16 | 31, GPIO32 | Row 3 |
| 7 | 13 | GND | | 17 | 32, GPIO49 | Row 4: knob buttons |
| 8 | 14, GPIO4 | Knob 3 A | | 18 | 34, GPIO50 | Knob 1 A |
| 9 | 15, GPIO21 | Column 1 | | 19 | 36, GPIO51 | Knob 1 B |
| 10 | 16, GPIO28 | Column 3 | | 20 | 38, GPIO52 | Knob 2 A |

## Top plate

![Front of the top plate](../preview/top-plate.webp)

- 205.2 x 85.6 mm, 1.2 mm thick, two copper layers, black
- Openings for the screen, 12 keys, 3 knobs and the light spine
- No copper at the right edge, because the Wi-Fi antenna sits there
- There is an easter egg on the back

## What was checked

KiCad reports 0 errors and 0 open connections on both boards, and the order files match the drawings. That only shows that the drawings are consistent. If everything fits and works can only be seen on a real board.
