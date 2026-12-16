# Hexapod PCB legs: one panel = one corner leg (arm A + arm B + blade) + one middle leg (A + B), joined by
# break-off tabs. Writes hexapod_legs_pcb/legs_outline.json for generator/hex_legs_board.py.
# Run: freecad.cmd hex_legs_pcb.py
import sys, os, json, math, itertools
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))   # repo root
sys.path.insert(0, os.path.join(ROOT, 'mechanical', 'src'))
from robots import *

OUT = ROOT + '/hexapod_legs_pcb'
H = Hex('pcb')
T = H.PCB_T
GAP, BAR_W, BITE_D = 2.0, 3.0, 0.6

A, B, bl = H.corner_leg_pcb_parts()
mA, mB = H.mid_leg_pcb_parts()
flat = lambda s, z: s.translated(V(0, 0, -z))
bl2 = bl.copy(); bl2.rotate(V(0, 0, 0), V(1, 0, 0), -90); bl2.translate(V(0, 0, T / 2))   # (x, depth, thickness)
pieces = {'arm_A': flat(A, HORN_MATE), 'arm_B': flat(B, HORN_MATE + T), 'blade': bl2,
          'mid_A': flat(mA, HORN_MATE), 'mid_B': flat(mB, HORN_MATE + T)}

def place(s, rot, dx, dy):
    s = s.copy(); s.rotate(V(0, 0, 0), V(0, 0, 1), rot); s.translate(V(dx, dy, 0)); return s
def face(s): return Part.Face(s.slice(V(0, 0, 1), T / 2)[0]) if len(s.slice(V(0, 0, 1), T / 2)) == 1 else \
    Part.Face(sorted(s.slice(V(0, 0, 1), T / 2), key=lambda w: -Part.Face(w).Area)[0])

# --- nest the two middle legs: B turned 180 deg, as close as GAP allows, smallest bounding box
fa = face(pieces['mid_A'])
fb0 = face(place(pieces['mid_B'], 180, 0, 0))
bx0, by0 = fa.BoundBox.XMin - fb0.BoundBox.XMin, fa.BoundBox.YMin - fb0.BoundBox.YMin   # bbox corners matched
best = None
NEST = None if '--nest' in sys.argv else (43.0, -51.0)   # cached result of the search below
for dx in [] if NEST else [i * 0.5 for i in range(-12, 13)]:
    for dy in range(-70, 1):
        fb = fb0.copy(); fb.translate(V(bx0 + dx, by0 + dy, 0))
        if fa.distToShape(fb)[0] < GAP: continue
        bb = App.BoundBox(fa.BoundBox); bb.add(fb.BoundBox)
        key = bb.XLength * bb.YLength
        if best is None or key < best[0]: best = (key, bx0 + dx, by0 + dy, bb)
if NEST:
    fb = fb0.copy(); fb.translate(V(*NEST, 0)); mbb = App.BoundBox(fa.BoundBox); mbb.add(fb.BoundBox)
    assert fa.distToShape(fb)[0] >= GAP
    mdx, mdy = NEST
else:
    _, mdx, mdy, mbb = best
print('HL nest', mdx, mdy, round(mbb.XLength, 1), round(mbb.YLength, 1))

# --- layout: middle pair on the left, arm A / arm B / blade (turned 90) stacked on the right
lay = {'mid_A': (0, -mbb.XMin, -mbb.YMin), 'mid_B': (180, mdx - mbb.XMin, mdy - mbb.YMin)}
xr = mbb.XLength + GAP
ab = pieces['arm_A'].BoundBox
top = max(mbb.YLength, 12 + GAP + 12 + GAP + 44.5)
lay['arm_A'] = (0, xr - ab.XMin, top - ab.YMax)
lay['arm_B'] = (0, xr - ab.XMin, top - ab.YMax - ab.YLength - GAP)
bb_bl = place(pieces['blade'], 90, 0, 0).BoundBox
lay['blade'] = (90, xr - bb_bl.XMin, top - 2 * (ab.YLength + GAP) - bb_bl.YMax)
P = {k: place(pieces[k], *lay[k]) for k in pieces}
F = {k: face(P[k]) for k in P}
bbp = App.BoundBox()
for k in P: bbp.add(P[k].BoundBox)
print('HL panel', round(bbp.XLength, 1), round(bbp.YLength, 1))

# --- tabs: minimum spanning tree over closest points, plus the two next-shortest links
names = list(P)
links = []
for a, b in itertools.combinations(names, 2):
    d, pts, _ = F[a].distToShape(F[b])
    pts = sorted(pts, key=lambda pq: (pq[0].x + pq[1].x, pq[0].y + pq[1].y))
    p, q = pts[len(pts) // 2]
    links.append((d, a, b, p, q))
links.sort(key=lambda l: l[0])
grp = {n: n for n in names}
def root(n):
    while grp[n] != n: n = grp[n]
    return n
chosen, extra = [], []
for l in links:
    ra, rb = root(l[1]), root(l[2])
    if ra != rb: grp[ra] = rb; chosen.append(l)
    elif len(extra) < 2 and l[0] < 6: extra.append(l)
bars, bites = [], []
for d, a, b, p, q in chosen + extra:
    p, q = V(p.x, p.y, 0), V(q.x, q.y, 0)          # closest points come from the mid-plane slice
    u = (q - p); L = u.Length
    u = u * (1 / L) if L > 1e-6 else V(1, 0, 0)
    n_ = V(-u.y, u.x, 0)
    s0, s1 = p - u * 2.5, q + u * 2.5
    pts = [s0 + n_ * BAR_W / 2, s1 + n_ * BAR_W / 2, s1 - n_ * BAR_W / 2, s0 - n_ * BAR_W / 2]
    bars.append(Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(V(0, 0, T)))
    print('HL bar', a, b, round(bars[-1].Volume, 2), round(L, 2))
    for c in (p, q):
        for k in (-1, 0, 1):
            h = c + n_ * k
            bites.append([round(h.x, 3), round(h.y, 3)])
    print('HL link', a, b, round(d, 2))
panel = fuse(list(P.values()) + bars)
print('HL solids', len(panel.Solids))

def pt(v): return [round(v.x, 4), round(v.y, 4)]
edges = []
for w in panel.slice(V(0, 0, 1), T / 2):
    for e in w.Edges:
        t = type(e.Curve).__name__
        if t in ('Line', 'LineSegment'):
            edges.append(dict(t='line', a=pt(e.Vertexes[0].Point), b=pt(e.Vertexes[-1].Point)))
        elif t == 'Circle':
            if e.isClosed(): edges.append(dict(t='circle', c=pt(e.Curve.Center), r=round(e.Curve.Radius, 4)))
            else: edges.append(dict(t='arc', a=pt(e.Vertexes[0].Point), m=pt(e.valueAt((e.FirstParameter + e.LastParameter) / 2)),
                                    b=pt(e.Vertexes[-1].Point)))
        else:
            raise SystemExit('unsupported edge ' + t)

# --- solder pads, silkscreen (local piece coords -> panel)
def tf(k, x, y, ang=0.0):
    r, dx, dy = lay[k]; c, s = math.cos(math.radians(r)), math.sin(math.radians(r))
    return [round(c * x - s * y + dx, 4), round(s * x + c * y + dy, 4), round(ang + r, 2)]
s0, s1 = H.SLOT; z0 = HORN_MATE
pads = []
for k, layer, (cx, cy, w, h) in [
        ('arm_A', 'B', ((s0 + s1) / 2, 2.55, s1 - s0 + 2, 2.5)), ('arm_A', 'B', ((s0 + s1) / 2, -2.55, s1 - s0 + 2, 2.5)),
        ('arm_B', 'F', ((s0 + s1) / 2 + 0.25, 2.8, s1 - s0 + 4.5, 3.0)), ('arm_B', 'F', ((s0 + s1) / 2 + 0.25, -2.8, s1 - s0 + 4.5, 3.0)),
        ('blade', 'F', ((s0 + s1) / 2, z0 + 1.75, s1 - s0 - 1.0, 2.5)), ('blade', 'B', ((s0 + s1) / 2, z0 + 1.75, s1 - s0 - 1.0, 2.5)),
        ('blade', 'F', ((s0 + s1) / 2 + 0.25, z0 + 2 * T + 1.9, s1 - s0 + 3.5, 2.8)),
        ('blade', 'B', ((s0 + s1) / 2 + 0.25, z0 + 2 * T + 1.9, s1 - s0 + 3.5, 2.8))]:
    x, y, a = tf(k, cx, cy)
    pads.append(dict(layer=layer, x=x, y=y, w=w, h=h, ang=a))
strut_ang = math.degrees(math.atan2(-H.FOOT_Z - H.BLADE_R - (z0 + 2 * T + 4.6), H.FOOT_X - (s0 + 5.0)))
texts = []
for k, s, (x, y, a), size, back in [
        ('arm_A', 'A', (33.6, 0, 0), 1.2, True), ('arm_B', 'B', (33.6, 0, 0), 1.2, False),
        ('blade', 'CORNER LEG BLADE  x4', (43.0, 37.0, strut_ang), 0.9, False),
        ('mid_A', 'MID LEG A', (29.0, -7.0, -15.0), 1.0, True), ('mid_B', 'MID LEG B  x2', (29.0, -7.0, -15.0), 1.0, False)]:
    X, Y, A_ = tf(k, x, y, a)
    texts.append(dict(s=s, x=X, y=Y, ang=A_, size=size, back=back))
json.dump(dict(edges=edges, bites=bites, bite_d=BITE_D, pads=pads, texts=texts, thickness=T,
               size=[round(bbp.XLength, 2), round(bbp.YLength, 2)], origin=[bbp.XMin, bbp.YMax]),
          open(OUT + '/legs_outline.json', 'w'), indent=1)
# assembled legs in their own frames, for checking in CAD
Part.makeCompound([A, B, bl]).exportStep(OUT + '/corner_leg_pcb.step')
Part.makeCompound([mA, mB]).exportStep(OUT + '/mid_leg_pcb.step')
print('HL edges', len(edges), 'bites', len(bites), 'pads', len(pads))
