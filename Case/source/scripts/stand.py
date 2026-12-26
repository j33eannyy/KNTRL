"""Makes the stand and the foot plate for CNC in aluminium 6061 and checks them against all other parts: python stand.py <folder with the files of build.py>

Writes cnc/stand.step and cnc/foot-plate.step, and 03-neck.stl and 04-base-plate-for-testing.stl for a test print.
Rounded rectangles on planes that turn from the foot plate (0 deg) to the underside of the case (20 deg). Only the upper edge is
wide, so that the plug of the screen board disappears in it; below it the stand is narrow. World coordinates: desk z 0. Slab coordinates as in build.py.
The printed, hollow version is in old/stand-slim-printed.py. Needs numpy, scipy, cadquery and manifold3d.
"""
import os
import sys

import cadquery as cq
import numpy as np
import trimesh
from manifold3d import Manifold, Mesh
from OCP.BRepOffsetAPI import BRepOffsetAPI_ThruSections
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d

CO, SI = np.cos(np.radians(20)), np.sin(np.radians(20))
BOTTOM = -12.4
Y0 = (4 - 28.446 - BOTTOM * CO) / SI  # line where foot plane and underside meet
LY = 43.593 + Y0 * CO - BOTTOM * SI
# angle of the plane, half width, front and rear (distance from that line), corner radius
# concave curves stay at R1.5 or more, so that a ball cutter of 3 mm gets everywhere
SHAPE = np.array([
    (0.0, 49, 17.4, 58.8, 23),
    (3.0, 48.5, 17.4, 58.4, 23),
    (6.0, 49.5, 17.4, 58.9, 22),
    (9.0, 53.5, 17.4, 61.2, 20),
    (12.0, 66, 17.4, 67.5, 15),
    (14.8, 76.6, 17.4, 72.9, 10),
    (20.0, 77, -20 - Y0, 35.9 - Y0, 9),
])
ANGLES = np.linspace(0, 20, 161)
CURVES = gaussian_filter1d(PchipInterpolator(SHAPE[:, 0], SHAPE[:, 1:])(ANGLES), 8, axis=0, mode="nearest")
NECK_SCREWS = [(47.896, 6.456), (-47.896, 6.456), (40, -13), (-40, -13), (0, 17.629)]
FOOT_SCREWS = [(41, 46), (-41, 46), (18, 62), (-18, 62)]
POCKET = (20.9, 73.6, 22.7, 30.8)  # room for the plug, x and y in the slab
DEPTH = 4.9


LIP = 0.8  # upright edge at the foot, instead of a sharp one that milling cannot make
WALL = 0.8  # smallest metal wall JLCCNC recommends
# thread, core hole, depth of thread, depth of hole
M25, M3 = (2.05, 5.0, 6.3), (2.5, 6.0, 7.5)


def wire(k):
    (w, r0, r1, r), th = CURVES[k], np.radians(ANGLES[k])
    m, h = (r0 + r1) / 2, (r1 - r0) / 2
    r = min(r, h - 0.05)
    c = r * (1 - np.sqrt(0.5))
    p = cq.Workplane(cq.Plane((0, LY + m * np.cos(th), 4 + m * np.sin(th)), (1, 0, 0), (0, -np.sin(th), np.cos(th))))
    p = p.moveTo(r - w, -h).lineTo(w - r, -h).threePointArc((w - c, c - h), (w, r - h)).lineTo(w, h - r).threePointArc((w - c, h - c), (w - r, h))
    p = p.lineTo(r - w, h).threePointArc((c - w, h - c), (-w, h - r)).lineTo(-w, r - h).threePointArc((c - w, c - h), (r - w, -h)).close()
    return p.wire().val()


def slab(s):
    """from slab to world coordinates"""
    return s.rotate((0, 0, 0), (1, 0, 0), 20).translate((0, 43.593, 28.446))


def cyl(x, y, z0, z1, d):
    return cq.Workplane("XY", origin=(x, y, z0)).circle(d / 2).extrude(z1 - z0)


def drill(x, y, z, depth, d, up):
    """blind hole with the 118 degree tip of a drill"""
    s = 1 if up else -1
    return cyl(x, y, z - 1, z + 1, d).union(cq.Workplane("XZ", origin=(x, y, z)).polyline([(0, 0), (d / 2, 0), (d / 2, s * depth), (0, s * (depth + d / 2 * 0.601))]).close().revolve(360, (0, 0), (0, 1)))


def pocket(w=0.0):
    x0, x1, y0, y1 = POCKET
    return slab(cq.Workplane("XY", origin=((x0 + x1) / 2, (y0 + y1) / 2, BOTTOM - DEPTH - w)).rect(x1 - x0 + 2 * w, y1 - y0 + 2 * w).extrude(DEPTH + w + (0 if w else 1)).edges("|Z").fillet(1.5 + w))


loft = BRepOffsetAPI_ThruSections(True, False, 1e-4)
for k in range(0, 161, 4):
    loft.AddWire(wire(k).wrapped)
loft.CheckCompatibility(False)
loft.Build()
body = cq.Workplane(cq.Shape.cast(loft.Shape()))
upper = body.intersect(cq.Workplane("XY", origin=(0, 50, 4 + LIP)).rect(300, 300).extrude(60))
body = upper.union(upper.faces("<Z").wires().toPending().extrude(-LIP))
stand = body.cut(pocket())
holes = [(slab(drill(x, y, BOTTOM, M25[2], M25[0], False)), slab(cyl(x, y, BOTTOM - M25[2] - M25[0] * 0.3 - WALL, BOTTOM, M25[0] + 2 * WALL))) for x, y in NECK_SCREWS]
holes += [(drill(x, y, 4, M3[2], M3[0], True), cyl(x, y, 4, 4 + M3[2] + M3[0] * 0.3 + WALL, M3[0] + 2 * WALL)) for x, y in FOOT_SCREWS]
for h, _ in holes:
    stand = stand.cut(h)
way = slab(cyl(42.1 - 57.2 + 8.95, -25, BOTTOM - 14, BOTTOM + 1, 5.6))  # way to the front left screw of the screen board
print("way to the front left screw cuts", round(body.intersect(way).val().Volume() if body.intersect(way).vals() else 0, 1), "mm3")
stand = stand.cut(way)

# foot plate: 140 x 80 mm, 3 mm, holes for countersunk screws M3 from below
plate = cq.Workplane("XY", origin=(0, 44, 1)).slot2D(140, 80).extrude(3).edges(">Z or <Z").chamfer(0.3)
for x, y in FOOT_SCREWS:
    plate = plate.cut(cyl(x, y, 0, 5, 3.4)).cut(cq.Workplane("XZ", origin=(x, y, 1)).polyline([(0, -1), (4.3, -1), (0, 3.3)]).close().revolve(360, (0, 0), (0, 1)))


def mesh(s):
    v, f = s.val().tessellate(0.01, 0.1)
    t = trimesh.Trimesh([p.toTuple() for p in v], f)
    t.merge_vertices(digits_vertex=3)
    t.update_faces(t.nondegenerate_faces())
    m = Manifold(Mesh(t.vertices.astype(np.float32), t.faces.astype(np.uint32)))
    assert t.is_watertight and m.volume() > 0, (t.is_watertight, m.status(), m.volume())
    return m, t


def load(f):
    t = trimesh.load(f)
    m = Manifold(Mesh(t.vertices.astype(np.float32), t.faces.astype(np.uint32)))
    assert m.volume() > 0, (f, m.status())
    return m


out, here = sys.argv[1], os.path.dirname(os.path.abspath(__file__))
(sm, st), (pm, pt) = mesh(stand), mesh(plate)
for n, s, m in (("stand", stand, sm), ("foot plate", plate, pm)):
    v = s.val().Volume()
    print(f"{n}: valid {s.val().isValid()}, solids {s.solids().size()}, {v / 1000:.1f} cm3, {v * 2.7e-3:.0f} g in aluminium, mesh differs {abs(m.volume() - v) / v:.3%}")
    assert s.val().isValid() and s.solids().size() == 1
bad = 0
WORLD = np.array([[1, 0, 0, 0], [0, CO, -SI, 43.593], [0, SI, CO, 28.446]])
for f in ("01-bottom-pan", "02-rim-translucent", "07-dummy-screen-board", "check-usb", "check-plug", "check-control", "check-cable"):
    m = load(f"{out}/{f}.stl").transform(WORLD)
    v, g = (sm ^ m).volume(), sm.min_gap(m, 5)
    bad += v > 0.5
    print(f"  {f}: overlap {v:.2f} mm3, gap {g:.2f} mm")
print("  stand and foot plate: overlap", round((sm ^ pm).volume(), 2))
for n, w in [("plug pocket", pocket(WALL))] + [(f"thread {i + 1}", h[1]) for i, h in enumerate(holes)]:
    o = w.cut(body)
    o = o.val().Volume() if o.vals() else 0
    print(f"  {n} with {WALL} mm of wall: {o:.3f} mm3 outside the stand")
    bad += o > 0.02
bad += body.intersect(way).vals() != [] and body.intersect(way).val().Volume() > 60
assert not bad
flat = stand.translate((0, -43.593, -28.446)).rotate((0, 0, 0), (1, 0, 0), -20).rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, BOTTOM))  # lying on its top
foot = plate.translate((0, -44, -1))
os.makedirs(f"{here}/cnc", exist_ok=True)
for s, f, stl in ((flat, "stand", "03-neck"), (foot, "foot-plate", "04-base-plate-for-testing")):
    cq.exporters.export(s, f"{here}/cnc/{f}.step")
    mesh(s)[1].export(f"{out}/{stl}.stl")
    b = cq.importers.importStep(f"{here}/cnc/{f}.step")
    assert abs(b.val().Volume() - s.val().Volume()) < 1 and b.val().isValid()
    print(f"cnc/{f}.step read back,", [round(q, 2) for q in (b.val().BoundingBox().xlen, b.val().BoundingBox().ylen, b.val().BoundingBox().zlen)])
