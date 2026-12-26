"""Writes the building steps of mock-up 14 as a SolidCraft batch file: python build.py <folder>

Coordinates of the slab: x to the right, y to the rear, z up, 0/0/0 in the middle of the face plate's upper side.
"""
import json
import math
import os
import sys

S = []
DX = -4.45  # the case is 8.9 mm wider than mock-up 13 and grows on the right, so everything on the left moves
W = 210.4
LEFT, RIGHT, SPINE = -99.8, 99.8, -14.65 + DX
BOLTS = {f"{r}{n}": (x, y) for n, x in (("L", LEFT), ("M", SPINE), ("R", RIGHT)) for r, y in (("F", -40.0), ("R", 40.0))}
# Waveshare board: glass 114.4 x 66.8, pin socket at the rear, so the USB sockets point to the light spine
GLASS_X = 42.1  # middle
PCB_X0 = GLASS_X - 57.2 + 3.7
POSTS = [(GLASS_X - 57.2 + a, b) for a in (8.95, 100.95) for b in (-25.0, 25.0)]
REAR = 45.4
FLOOR, BOTTOM = -11.2, -12.4  # the screw posts of the board end at -11.15


def do(c, **p):
    S.append({"command": c, "params": p})


def box(name, x0, x1, y0, y1, z0, z1, op="new", target=None, body=None):
    p = dict(length=round(x1 - x0, 4), width=round(y1 - y0, 4), height=round(z1 - z0, 4), corner=[round(x0, 4), round(y0, 4), round(z0, 4)], operation=op, name=name)
    if target:
        p["targets"] = [target]
    if body:
        p["body_name"] = body
    do("solid.box", **p)


def cyl(name, x, y, z0, z1, d, op, target=None, body=None):
    p = dict(base=[round(x, 4), round(y, 4), z0], diameter=d, height=round(z1 - z0, 4), operation=op, name=name)
    if target:
        p["targets"] = [target]
    if body:
        p["body_name"] = body
    do("solid.cylinder", **p)


def corners(name, body, x0, x1, y0, y1, z, r):
    do("solid.fillet", body=body, edges=[[x, y, z] for x in (x0, x1) for y in (y0, y1)], radius=r, name=name)


def cut(name, target, tool):
    do("solid.combine", target=target, tools=[tool], operation="cut", name=name)


# ---- top plate: black circuit board (electronics/tools/top_plate.py), or 3D-printed for a test. 1.2 mm because the switches clip into it
box("PlateBlank", -W / 2 + 2.6, W / 2 - 2.6, -42.8, 42.8, -1.2, 0, body="Plate")
corners("PlateCorners", "Plate", -W / 2 + 2.6, W / 2 - 2.6, -42.8, 42.8, -0.6, 3.3)
box("ScreenTool", GLASS_X - 57.5, GLASS_X + 57.5, -33.7, 33.7, -4, 2, body="ScreenTool")
corners("ScreenToolCorners", "ScreenTool", GLASS_X - 57.5, GLASS_X + 57.5, -33.7, 33.7, -1, 2.8)
cut("ScreenOpening", "Plate", "ScreenTool")
box("SpineSlot", SPINE - 1.4, SPINE + 1.4, -34.2, 34.2, -4, 2, "cut", "Plate")
corners("SpineSlotCorners", "Plate", SPINE - 1.4, SPINE + 1.4, -34.2, 34.2, -0.6, 0.5)
for r in range(3):
    for c in range(4):
        x, y = -92.375 + DX + 19.05 * c, 1.075 - 19.05 * r
        box(f"KeyOpening{4 * r + c + 1}", x, x + 14.1, y, y + 14.1, -4, 2, "cut", "Plate")
        corners(f"KeyOpeningCorners{4 * r + c + 1}", "Plate", x, x + 14.1, y, y + 14.1, -0.6, 0.5)
for n in range(3):
    cyl(f"KnobHole{n + 1}", -82.15 + DX + 25.4 * n, 29, -4, 2, 17.2, "cut", "Plate")

# ---- rim
box("RimBlank", -W / 2, W / 2, -45.4, 45.4, -5, 1.5, body="Rim")
corners("RimCorners", "Rim", -W / 2, W / 2, -45.4, 45.4, -1.75, 5.9)
do("solid.fillet", body="Rim", edges=[[0, -45.4, 1.5]], radius=0.8, name="RimOuterEdge")
box("PocketTool", -W / 2 + 2.4, W / 2 - 2.4, -43, 43, -1.2, 6.8, body="PocketTool")
corners("PocketCorners", "PocketTool", -W / 2 + 2.4, W / 2 - 2.4, -43, 43, 2.8, 3.5)
cut("PlatePocket", "Rim", "PocketTool")
box("OpeningTool", LEFT, RIGHT, -40, 40, -8, 0, body="OpeningTool")
for k, (x, y) in BOLTS.items():
    cyl(f"Pad{k}", x, y, -20, 10, 7.5, "cut", "OpeningTool")
for k, y0, yc in (("Rear", 34, 40.5), ("Front", -40, -40.5)):  # room for the corners of the control board
    box(f"Corner{k}", LEFT, LEFT + 6, y0, y0 + 6, -8, 0, body=f"Corner{k}")
    cyl(f"Corner{k}Round", -95.85 + DX, yc, -20, 10, 7.6, "cut", f"Corner{k}")
    do("solid.combine", target="OpeningTool", tools=[f"Corner{k}"], operation="join", name=f"Corner{k}Join")
box("SpineClear", SPINE - 4, SPINE + 4, 34, 36.95, -8, 0, "join", "OpeningTool")
cut("RimOpening", "Rim", "OpeningTool")

# ---- pan
box("PanFlange", -W / 2 + 0.6, W / 2 - 0.6, -44.8, REAR, -6.2, -5, body="Pan")  # rear wall flush with the rim
corners("FlangeCorners", "Pan", -W / 2 + 0.6, W / 2 - 0.6, -44.8, REAR, -5.6, 5.3)
box("Belly", -W / 2 + 2.25, W / 2 - 2.25, -44.3, REAR, BOTTOM, -5.6, body="Belly")
corners("BellyCorners", "Belly", -W / 2 + 2.25, W / 2 - 2.25, -44.3, REAR, -9, 5.5)
do("solid.chamfer", body="Belly", edges=[[0, -44.3, BOTTOM]], distance=4.5, tangent_chain=False, name="BellyChamfer")
do("solid.combine", target="Pan", tools=["Belly"], operation="join", name="PanSolid")
box("Cavity", -W / 2 + 4.25, W / 2 - 4.25, -38.1, REAR - 2, FLOOR, -3, body="Cavity")
corners("CavityCorners", "Cavity", -W / 2 + 4.25, W / 2 - 4.25, -38.1, REAR - 2, -7, 3.6)
do("solid.chamfer", body="Cavity", edges=[[0, -38.1, FLOOR]], distance=3.1, tangent_chain=False, name="CavityChamfer")
for k in ("RL", "RM", "RR"):
    cyl(f"Keep{k}", *BOLTS[k], -16, -2, 6, "cut", "Cavity")
cut("PanHollow", "Pan", "Cavity")
for k, (x, y) in BOLTS.items():
    cyl(f"Boss{k}", x, y, -6.2, -3.2, 6, "join", "Pan")
do("sketch.create", plane="YZ", name="NoseSlope")
do("sketch.line", points=[[-47, -6.605], [-33, -13.682], [-33, -18], [-47, -18], [-47, -6.605]])
do("sketch.finish")
do("solid.extrude", distance=240, direction="symmetric", operation="cut", targets=["Pan"], name="NoseCut")
for y in (-20.45, -1.4, 17.9):  # low, so that the hand-soldered wires of the control board pass
    box(f"Rib{y}", -101.2, -56 if y > 0 else -26, y - 1, y + 1, -11.5, -8, "join", "Pan")
for n, (x, y) in enumerate([(-75.8, -1.4), (-37.7, -1.4), (-56.75, -20.45), (-37.7, -20.45), (-75.8, -20.45), (-56.75, -1.4), (-92.2, 29), (-69.45, 29), (-44.05, 29), (-27.3 - DX, 29)]):
    cyl(f"KeyPost{n + 1}", x + DX, y, -11.5, -3.9, 3.4 if n == 9 else 5, "join", "Pan")
# the white light channel rests on two blocks; between them the flat cable runs to the screen board
for k, y0, y1 in (("Front", -35.1, 1.5), ("Rear", 30, 35.1)):
    box(f"ChannelRest{k}", -25, -16.6, y0, y1, -11.5, -9.8, "join", "Pan")
for n, (x, y) in enumerate([(47.896, 6.456), (-47.896, 6.456), (40, -13), (-40, -13), (0, 17.629)]):
    cyl(f"NeckBoss{n + 1}", x, y, -11.5, -10.3, 9, "join", "Pan")
    do("solid.hole", position=[x, y, -10.3], diameter=2.8, type="countersink", cs_diameter=5, cs_angle="90 deg", targets=["Pan"], name=f"NeckScrew{n + 1}")
for k, (x, y) in BOLTS.items():
    cyl(f"Insert{k}", x, y, -6.3, -2.3, 3.5, "cut", "Pan")
for n, (x, y) in enumerate(POSTS):
    if (x > 0) or y < 0:  # the rear left post only rests on the floor: its screw would sit above the wall of the stand
        cyl(f"BoardScrew{n + 1}", x, y, -14, -9, 2.9, "cut", "Pan")
box("SpeakerSocketRecess", 6.6, 14.8, -31, -22.5, -11.7, -10, "cut", "Pan")
box("PinWindow", 19.7, 74.8, 22.9, 31.5, -14, -10, "cut", "Pan")
for n in range(4):  # beside the stand
    box(f"Vent{n + 1}", 84 + 3.5 * n, 86 + 3.5 * n, -14, 14, -14, -10, "cut", "Pan")
# USB-C board, by Adafruit's own board file: 20.32 x 13.97 mm, front of the socket level with the board edge, two 2.5 mm holes
# 2.54 mm from that edge. It drops in from above onto two pegs; only a 0.6 mm skin with a rounded opening stays in front of it
UY, UZ = REAR - 0.7, FLOOR + 1.6 + 1.65  # board edge, middle of the socket
for k, x in (("L", -11.65), ("R", 10.45)):
    box(f"UsbGuide{k}", x, x + 1.2, UY - 13, REAR - 1.5, -11.5, -8.7, "join", "Pan")
box("UsbStop", 0, 8, UY - 15.3, UY - 14.2, -11.5, -8.7, "join", "Pan")
for k, x in (("L", -7.62), ("R", 7.62)):
    cyl(f"UsbPeg{k}", x, UY - 2.54, -11.5, FLOOR + 2.2, 2.3, "join", "Pan")
box("UsbPocket", -10.45, 10.45, REAR - 3, REAR - 0.6, FLOOR, -4, "cut", "Pan")
for k, x in (("L", -7.62), ("R", 7.62)):  # the pocket has cut the rear part of the pegs
    cyl(f"UsbPegAgain{k}", x, UY - 2.54, -11.5, FLOOR + 2.2, 2.3, "join", "Pan")
box("UsbHole", -4.8, 4.8, REAR - 1, REAR + 2, UZ - 1.95, UZ + 1.95, body="UsbHole")
do("solid.fillet", body="UsbHole", edges=[[x, REAR, UZ + z] for x in (-4.8, 4.8) for z in (-1.95, 1.95)], radius=1.94, name="UsbHoleRound")
cut("UsbOpening", "Pan", "UsbHole")
do("solid.chamfer", body="Pan", edges=[[0, REAR, UZ + 1.95]], distance=0.35, name="UsbOpeningEdge")

# ---- screws through rim and plate
for k, (x, y) in BOLTS.items():
    cyl(f"Seat{k}", x, y, -6, -3.2, 6.4, "cut", "Rim")
    for body in ("Rim", "Plate"):
        cyl(f"Bolt{body}{k}", x, y, -4, 2, 2.8, "cut", body)

# ---- light spine: thinner flange than in mock-up 13, because the board now ends below it
box("SpineBar", SPINE - 1.2, SPINE + 1.2, -34, 34, -1.2, 0, body="Spine")
box("SpineFlange", -21, -17, -34.9, 34.9, -2.4, -1.2, "join", "Spine")
# ---- white light channel: the pixels of the board shine down into it, the light comes up beside the edge of the board (x = -20.4)
box("Trough", -24.8, -16.8, -35, 35, -9.8, -3.8, body="Trough")
box("TroughTop", -20.2, -16.8, -35, 35, -3.8, -2.45, "join", "Trough")
box("TroughHollow", -24.1, -17.6, -34.3, 34.3, -9, 0, "cut", "Trough")

# ---- stand-ins of the bought parts, with the sizes of Waveshare's and Adafruit's drawings
box("Glass", GLASS_X - 57.2, GLASS_X + 57.2, -33.4, 33.4, -1.45, 0, body="ScreenBoard")
corners("GlassCorners", "ScreenBoard", GLASS_X - 57.2, GLASS_X + 57.2, -33.4, 33.4, -0.7, 2.5)
box("ScreenBody", PCB_X0, PCB_X0 + 102.5, -30, 30, -7.15, -1.45, "join", "ScreenBoard")
for n, (x, y) in enumerate(POSTS):
    cyl(f"BoardPost{n + 1}", x, y, -11.15, -7.15, 5, "join", "ScreenBoard")


def part(name, a, b, c, d, h):
    """place on Waveshare's board plan in points of the picture: left, right, front, rear; height in mm"""
    box(name, PCB_X0 + (a - 29) * 0.0809, PCB_X0 + (b - 29) * 0.0809, -30 + (c - 94) * 0.0811, -30 + (d - 94) * 0.0811, -7.15 - h, -7.15, "join", "ScreenBoard")


part("PinSocket", 440, 1068, 750, 814, 5.2)
part("SpeakerSocket", 265, 342, 112, 170, 4.35)
part("BatterySocket", 342, 413, 750, 808, 3.9)
part("UsbA", 10, 108, 303, 413, 3.25)
part("UsbB", 10, 108, 515, 626, 3.25)
part("CardSlot", 562, 741, 95, 262, 2.46)
part("Processor", 745, 870, 403, 527, 2.5)
part("ScreenPlug", 418, 584, 345, 583, 3.15)
part("CoilL8", 175, 266, 660, 742, 3.0)
part("RadioModule", 1088, 1294, 204, 371, 2.5)
box("UsbBoard", -10.16, 10.16, UY - 13.97, UY, FLOOR, FLOOR + 1.6, body="UsbBoard")
box("UsbShell", -4.47, 4.47, UY - 7.35, UY, FLOOR + 1.6, FLOOR + 4.9, "join", "UsbBoard")
for k, x in (("L", -7.62), ("R", 7.62)):
    cyl(f"UsbBoardHole{k}", x, UY - 2.54, FLOOR - 1, FLOOR + 3, 2.5, "cut", "UsbBoard")
# plug on the pin socket: 2 x 20 pins, 2.54 mm of plastic, pins cut to 2 mm, wires leave to the rear and go up beside the socket
box("Plug", 21.86, 72.66, 23.2, 28.4, -17, -12.36, body="Plug")
box("PlugWires", 21.86, 72.66, 28.4, 30.3, -17, -11, "join", "Plug")
box("ControlBoard", -94.9 + DX, -20.4, -39.3, 37.6, -3.7, -2.5, body="ControlBoard")
for k, yc in (("Rear", 40.5), ("Front", -40.5)):
    cyl(f"BoardCorner{k}", -95.85 + DX, yc, -6, 0, 8.4, "cut", "ControlBoard")
    cyl(f"BoardCornerRight{k}", -19.1, math.copysign(40, yc), -6, 0, 8.4, "cut", "ControlBoard")
for r in range(3):
    for c in range(4):
        x, y = 19.05 * c + DX, 19.05 * r
        box(f"SocketA{r}{c}", -93.775 + x, -86.825 + x, -36.855 + y, -32.505 + y, -5.57, -3.7, "join", "ControlBoard")
        box(f"SocketB{r}{c}", -86.825 + x, -78.665 + x, -37.895 + y, -33.545 + y, -5.57, -3.7, "join", "ControlBoard")
        cyl(f"SwitchPost{r}{c}", -85.325 + x, -29.975 + y, -5.75, -3.7, 5.04, "join", "ControlBoard")
for n in range(3):
    x = -82.15 + DX + 25.4 * n
    box(f"Encoder{n + 1}", x - 5.9, x + 5.9, 23, 35, -2.5, 2, "join", "ControlBoard")
    box(f"EncoderPins{n + 1}", x - 2.9, x + 2.9, 21.1, 36.4, -5.5, -3.7, "join", "ControlBoard")
for r in range(3):
    for c in range(4):
        x, y = -85.325 + DX + 19.05 * c, -29.975 + 19.05 * r
        box(f"KeyPixel{r}{c}", x - 2.3, x + 0.9, y + 3.8, y + 6.6, -4.7, -3.7, "join", "ControlBoard")
        box(f"KeyDiode{r}{c}", x + 3.1, x + 7.5, y - 1.5, y + 0.5, -5.1, -3.7, "join", "ControlBoard")
for n in range(8):
    y = -29.75 + 8.5 * n
    box(f"SpinePixel{n}", -24.35, -21.55, y - 1.6, y + 1.6, -2.5, -1.55, "join", "ControlBoard")
    box(f"SpineCapacitor{n}", -23.1, -21.7, y + 2.85, y + 4.25, -5, -3.7, "join", "ControlBoard")
box("CablePins", -52.4, -27.8, 15.8, 20.1, -5.5, -1.4, "join", "ControlBoard")
box("FlatCable", -30, -15, 1.8, 27.2, -11.1, -10.2, body="FlatCable")  # behind the channel its wires go on one by one along the rear wall

SLAB = ["Plate", "Rim", "Pan", "Spine", "ScreenBoard", "UsbBoard", "Plug", "ControlBoard", "Trough", "FlatCable"]
for r in range(3):  # only for the picture and the collision check, the parts are those of mock-up 13
    for c in range(4):
        x, y = -85.325 + DX + 19.05 * c, -29.975 + 19.05 * r
        box(f"Cap{r}{c}", x - 9, x + 9, y - 9, y + 9, 3.4, 8, body=f"Cap{r}{c}")
        SLAB.append(f"Cap{r}{c}")
for n in range(3):
    cyl(f"Knob{n}", -82.15 + DX + 25.4 * n, 29, 2.2, 18, 20, "new", body=f"Knob{n}")
    SLAB.append(f"Knob{n}")

PARTS = {"01-bottom-pan": "Pan", "02-rim-translucent": "Rim", "06-face-plate": "Plate", "08-light-spine-translucent": "Spine", "16-light-channel-white": "Trough", "07-dummy-screen-board": "ScreenBoard"}
for f, b in {**PARTS, "check-usb": "UsbBoard", "check-plug": "Plug", "check-control": "ControlBoard", "check-cable": "FlatCable"}.items():  # the last four only for stand.py
    do("file.export_stl", path=f"{sys.argv[1]}/{f}.stl", bodies=[b])

# ---- onto the neck and foot of mock-up 13, which stay the same. Desk: z 0
do("solid.move", bodies=SLAB, angle="20 deg", axis=[1, 0, 0], origin=[0, 0, 0], translate=[0, 43.593, 28.446], name="PlaceOnDesk")


def pill(name, r, z0, z1, body):
    box(name, -30, 30, 43.9 - r, 43.9 + r, z0, z1, body=body)
    for k, x in (("L", -30), ("R", 30)):
        cyl(name + k, x, 43.9, z0, z1, 2 * r, "join", body)


# ---- the stand is made by stand.py: SolidCraft builds its curved surface, but does not get it out as a print file
pill("Base", 40, 1, 4, "Base")
do("file.save", path=f"{sys.argv[1]}/mockup-v14.sc")
do("file.export_step", path=f"{sys.argv[1]}/mockup-v14-assembly.step")
do("inspect.interference", budget_s=60)
do("inspect.clearance", bodies=["Pan", "Rim", "Plate", "Trough", "Spine"], against=["ScreenBoard", "UsbBoard", "ControlBoard", "FlatCable", "Plug"], clearance=2)
do("file.export_stl", path=f"{sys.argv[1]}/all-slab.stl", bodies=SLAB)
do("file.export_stl", path=f"{sys.argv[1]}/all-foot.stl", bodies=["Base"])

json.dump({"commands": S}, open(os.path.join(sys.argv[1], "v14.json"), "w"))
print(len(S), "steps")
