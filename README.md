<h1 align="center">KNTRL</h1>

<p align="center">A stream deck, but a little bit different.<br>

<p align="center"><img src="preview/hero.webp" width="900" alt="KNTRL on a dark table: the blue knob turns, the screen changes from the light start page to the dark one, and a wave runs over the glowing keys"></p>

<p align="center"><i>This is a render made from the real design files. I haven't built one yet.</i></p>

## The goal

I wanted a Stream Deck like the one from Elgato, but I also wanted to make something personal. So I took inspiration from Work Louder and Teenage Engineering and started designing my own: the case, the circuit boards, the keycaps and the screen.

## What's inside

<p align="center"><img src="preview/explode.webp" width="900" alt="Exploded view: keycaps, black top plate, clear rim, touchscreen, circuit board, 3D-printed case, aluminium stand and foot plate float apart and come back together"></p>

- **Keys:** 12 low-profile mechanical switches (Gateron KS-33) in hot-swap sockets, with my own resin keycaps
- **Knobs:** 3, they turn and click
- **Screen:** a 4.3 inch touchscreen, 800 x 480, on a ready-made board with an ESP32-P4
- **Light:** a colour light under every key and a light spine beside the screen
- **Top plate:** a real black circuit board
- **Body:** tilted 20 degrees toward you, 3D-printed case, stand and foot printed or milled from aluminium
- **Connection:** USB-C at the back, and Wi-Fi. No battery, no Bluetooth
- It should also be useful without a PC, with nothing but power

## The circuit boards

<p align="center"><img src="preview/board.webp" width="900" alt="Upper side and underside of the black all-in-one board with lights, diodes and capacitors"></p>

One board carries all keys, knobs and lights and sits right beside the screen. The second board has no parts at all: it's the black top plate with the silver lines.

<p align="center"><img src="preview/top-plate.webp" width="700" alt="Black top plate with openings for keys, knobs and screen, the name KNTRL and a few silver lines"></p>

Circuit, KiCad files and order files are in [`PCB`](PCB/README.md).

## The screen

<p align="center"><img src="preview/ui.webp" width="800" alt="Tour of the screen: start page, light control, mode selection, configuration, dark theme, key overview and focus timer"></p>

I drew the screens in Figma. The keys and knobs do something else in every mode: Home, CAD, Code or Video.

| Screen | How to get there |
|---|---|
| **Startpage**: clock, music, PC load, lamp | It's always there |
| **Light control** | Tap the small switch |
| **Mode Selection** | Tap the mode name, or use the blue knob |
| **Configuration**: gives keys and knobs their functions | Hold a mode name |
| **Peeking**: shows what every key does | Press with three fingers |
| **Focus**: a timer | Tap the clock |

The tour is recorded from the clickable prototype. Songs, values and functions are examples.

## Where it stands

KNTRL is still a design. Nothing has been built or tested on real hardware.

| Part | Status |
|---|---|
| Case | [Print files](Case/README.md) are ready, first test print is next |
| Stand and foot | Files for [printing and CNC](Case/README.md#3-stand-and-foot-plate) are ready, CNC only after the test print fits |
| Circuit boards | [Drawn in KiCad](PCB/README.md), order files are ready, not tested |
| Keycaps | Own design for resin printing, fit not tested |
| Screen | Clickable prototype with example data |
| Firmware | Starts when the parts are here |
| PC software | Not started |

## What's in this folder

| Folder | What you find there |
|---|---|
| [`PARTS.md`](PARTS.md) | What you need to buy |
| [`Case`](Case/README.md) | Print files in order, optional CNC files, assembly, editable CAD files |
| [`PCB`](PCB/README.md) | Both circuit boards: KiCad files, circuit, order files |
| [`UI/figma`](UI/figma) | All screens as pictures, light and dark |
| [`UI/preview`](UI/preview) | The widget styles |
| [`UI/prototype`](UI/prototype) | The source files of the prototype |
| [`preview`](preview) | The animations and pictures on this page |

## Made with

SolidCraft and Python for the case, KiCad for the circuit boards, Figma for the screen, Blender for the pictures, a Prusa CORE One and a resin printer for the parts.

## Disclaimer

Claude has also helped with KiCad / circuit board design, since i have no clue designing it whatsoever :)

This is a personal project and has no connection to Elgato, Work Louder or Teenage Engineering.

## License

[MIT](LICENSE)
