"""Makes the two drawings for the threads: python cnc/drawing.py (after stand.py)"""
import os

import cadquery as cq
import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
plt.rcParams["font.size"] = 7.5


def page(name, title, notes, table, head, views, size):
    f = plt.figure(figsize=(11.69, 8.27))
    for shape, edges, (u, v), rect, caption, marks in views:
        a = f.add_axes(rect)
        for e in edges:
            q = [e.positionAt(s) for s in np.linspace(0, 1, 40)]
            a.plot([u(p) for p in q], [v(p) for p in q], "k-", lw=0.8)
        for n, x, y in marks:
            a.plot([x - 4, x + 4], [y, y], "b-.", lw=0.4), a.plot([x, x], [y - 4, y + 4], "b-.", lw=0.4)
            a.annotate(n, (x, y), (4, 4), textcoords="offset points", color="b", weight="bold")
        a.set_aspect("equal"), a.margins(0.06), a.set_title(caption, fontsize=8.5, loc="left"), a.tick_params(labelsize=6), a.grid(lw=0.2)
        a.set_xlabel("mm", fontsize=6)
    a = f.add_axes([0.05, 0.04, 0.5, 0.2]); a.axis("off")
    t = a.table(cellText=table, colLabels=head, loc="upper left", cellLoc="center"); t.auto_set_font_size(False), t.set_fontsize(7), t.scale(1, 1.05)
    f.text(0.6, 0.24, title + "\n\n" + notes, va="top", fontsize=8, linespacing=1.45)
    f.savefig(f"{HERE}/{name}.pdf")
    f.savefig(os.environ.get("PREVIEW", HERE) + f"/{name}.png", dpi=130) if "PREVIEW" in os.environ else None


C, S = np.cos(np.radians(20)), np.sin(np.radians(20))
st = cq.importers.importStep(f"{HERE}/stand.step")
# in the file the top face lies on z = 0 and y runs to the front; the foot face is inclined by 20 degrees
top = [f for f in st.faces().vals() if f.geomType() == "PLANE" and abs(f.normalAt().z + 1) < 1e-4 and abs(f.Center().z) < 1e-3]
foot = [f for f in st.faces().vals() if f.geomType() == "PLANE" and f.normalAt().z > 0.9 and abs(f.normalAt().z - C) < 1e-3 and f.Area() > 1000]
assert len(top) == len(foot) == 1
top, foot = top[0], foot[0]
n = foot.normalAt()
cone = lambda face: sorted([w.Center() for w in face.innerWires() if w.BoundingBox().DiagonalLength < 5], key=lambda p: (round(p.y, 1), -p.x))
T, F = cone(top), cone(foot)
assert (len(T), len(F)) == (5, 4)
fy = lambda p: p.y * n.z - p.z * n.y  # along the foot face
ref, refy = T[[abs(p.x) < 0.1 for p in T].index(True)], fy(F[0])
tt = [[f"T{i + 1}", "M2.5 x 0.45", "5.0", "2.05 x 6.3", f"{p.x:+.2f}", f"{ref.y - p.y:+.2f}"] for i, p in enumerate(T)]
tf = [[f"F{i + 1}", "M3 x 0.5", "6.0", "2.5 x 7.5", f"{p.x:+.2f}", f"{refy - fy(p):+.2f}"] for i, p in enumerate(F)]
side = st.intersect(cq.Workplane("XY").box(0.02, 300, 300)).edges().vals()
page("stand", "KNTRL stand, 1 piece", "Material: aluminium 6061\nFinish: bead blasted and anodised, silver (natural)\nGeometry: see stand.step, the 3D file governs\n9 blind threaded holes, core holes are modelled\nT1 to T5 square to the top face, F1 to F4 square to the foot face\nThe two faces are inclined by 20 degrees to each other\nTolerance: ISO 2768-m, position of the holes +/-0.1 mm\nTop face and foot face flat, edges deburred\nThreads free of blasting media and coating\nx from the centre line, y to the rear, from T1 and from the row F1/F2",
     tt + tf, ["Hole", "Thread, 6H", "Thread depth", "Core hole", "x", "y"],
     [(st, top.Edges(), (lambda p: p.x, lambda p: ref.y - p.y), [0.05, 0.62, 0.55, 0.32], "Top face (rear is up), with plug pocket 52.7 x 8.1 x 4.9 mm deep, R1.5", [(f"T{i + 1}", p.x, ref.y - p.y) for i, p in enumerate(T)]),
      (st, foot.Edges(), (lambda p: -p.x, lambda p: refy - fy(p)), [0.05, 0.29, 0.55, 0.3], "Foot face (rear is up, x runs to the left)", [(f"F{i + 1}", -p.x, refy - fy(p)) for i, p in enumerate(F)]),
      (st, side, (lambda p: -p.y, lambda p: -p.z), [0.65, 0.45, 0.32, 0.45], "Section in the middle, top face up", [])], None)
pl = cq.importers.importStep(f"{HERE}/foot-plate.step")
low = pl.faces("<Z").val(); P = sorted([w.Center() for w in low.innerWires()], key=lambda p: (p.y, -p.x))
assert len(P) == 4
page("foot-plate", "KNTRL foot plate, 1 piece", "Material: aluminium 6061, 3 mm\nFinish: bead blasted and anodised, silver (natural)\nGeometry: see foot-plate.step, the 3D file governs\n140 x 80 x 3 mm, ends R40, chamfer 0.3 x 45 degrees on both sides\n4 countersinks on the LOWER face for ISO 10642 M3\nTolerance: ISO 2768-m, position of the holes +/-0.1 mm\nEdges deburred\nx and y from the centre of the plate, y to the rear",
     [[f"P{i + 1}", "3.4 through", "6.6 x 90 deg", f"{p.x:+.2f}", f"{p.y:+.2f}"] for i, p in enumerate(P)], ["Hole", "Diameter", "Countersink", "x", "y"],
     [(pl, low.Edges() + pl.faces(">Z").edges().vals(), (lambda p: -p.x, lambda p: p.y), [0.05, 0.33, 0.6, 0.6], "Lower face (rear is up, x runs to the left)", [(f"P{i + 1}", -p.x, p.y) for i, p in enumerate(P)]),
      (pl, pl.intersect(cq.Workplane("XY").box(0.02, 300, 300).translate((41, 0, 0))).edges().vals(), (lambda p: p.y, lambda p: p.z), [0.7, 0.5, 0.27, 0.25], "Section at x = 41", [])], None)
