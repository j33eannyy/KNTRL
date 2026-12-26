# Editable CAD files

If you only want to print KNTRL, you don't need this folder. It's for changing the design.

| File | What it is |
|---|---|
| `case.sc` | The case, for SolidCraft |
| `case.step` | The same model, for any other CAD program |
| `keycap.sc` | Keycap and fit test, for SolidCraft. `fit` sets how tight the cap sits on the switch, `top` and `dish` change the shape |
| `keycap.step` | The keycap, for any other CAD program |
| `scripts/build.py` | All sizes and steps of the case |
| `scripts/stand.py` | Makes the stand and the foot plate |
| `scripts/cnc/drawing.py` | Makes the two CNC drawings |

- The stand is not in `case.sc` and `case.step`. Open [`stand.step`](../3-stand/cnc-optional/stand.step) instead.
- The screen, the boards, the keys and the knobs in `case.sc` and `case.step` are only simple stand-ins. The real knob and the grip ring are only here as print files.
- Some comments in the scripts mention older mock-ups. They are not in this repository.

## Run the scripts

You need [Python](https://www.python.org) with `numpy`, `scipy`, `trimesh`, `cadquery`, `manifold3d` and `matplotlib`, and SolidCraft with its command line tool `solidcraft-cli`. Run this in the folder `scripts`:

```
mkdir out
python build.py out
solidcraft-cli run out/v14.json
python stand.py out
python cnc/drawing.py
```

The print files land in `out`, the CNC files in `cnc`. The names differ from the ones in the case guide.
