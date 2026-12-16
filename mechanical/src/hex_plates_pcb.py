# Hexapod frame plates as one PCB panel: bottom plate + top plate (1.6 mm FR4), joined by break-off tabs.
# Writes hexapod_plates_pcb/plates_outline.json for generator/hex_plates_board.py.
# Run: freecad.cmd hex_plates_pcb.py
import sys, os, json, math
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))   # repo root
sys.path.insert(0, os.path.join(ROOT, 'mechanical', 'src'))
from robots import *

OUT = ROOT + '/hexapod_plates_pcb'
os.makedirs(OUT, exist_ok=True)
H = Hex('pcb', 'pcb')
T = H.PT
GAP, BAR_W, BITE_D, BAR_X = 2.0, 5.0, 0.6, (-40.0, 0.0, 40.0)

bot, top = H.plates(PILOT_LASER)
top = top.translated(V(0, 0, -H.TOP_Z))
ymax = max(y for x, y in H.PTS)
DY = 2 * ymax + GAP                                # top plate sits above the bottom plate in the panel
top.translate(V(0, DY, 0))

bars, bites = [], []
for x in BAR_X:
    bars.append(box(x - BAR_W / 2, x + BAR_W / 2, ymax - 1.0, ymax + GAP + 1.0, 0, T))
    for y in (ymax, ymax + GAP):
        for k in range(-2, 3):
            bites.append([round(x + k * 1.0, 3), round(y, 3)])
panel = fuse([bot, top] + bars)
print('HP solids', len(panel.Solids))
bb = panel.BoundBox
print('HP panel', round(bb.XLength, 1), round(bb.YLength, 1))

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

# --- silkscreen (top face = the face that points up on the robot)
lines, texts = [], []
def rect(x0, y0, x1, y1, w=0.2):
    c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4): lines.append(dict(a=list(c[i]), b=list(c[(i + 1) % 4]), w=w, back=False))
def text(s, x, y, size, ang=0.0, back=False): texts.append(dict(s=s, x=x, y=y, ang=ang, size=size, back=back))
bx, by, _ = H.BATTERY
rect(-bx / 2, -by / 2, bx / 2, by / 2)
text('HEXAPOD  BOTTOM PLATE', 0, 4, 2.0)
text('battery 2S LiPo  %d x %d' % (bx, by), 0, -4, 1.4)
xs = [H.board_xy(*c)[0] for c in ((0, 0), (H.BOARD['w'], H.BOARD['h']))]
ys = [H.board_xy(*c)[1] for c in ((0, 0), (H.BOARD['w'], H.BOARD['h']))]
rect(min(xs), min(ys) + DY, max(xs), max(ys) + DY)
text('HEXAPOD  TOP PLATE', 0, DY + 4, 2.0)
text('controller board', 0, DY - 4, 1.4)
for y0 in (0, DY):
    text('FRONT >', 65, y0, 1.6, 90)
for (n, sx, sy) in H.CORNERS:
    text(n, sx * 59.6, sy * 27.0, 1.4)

json.dump(dict(edges=edges, bites=bites, bite_d=BITE_D, pads=[], texts=texts, lines=lines, thickness=T,
               size=[round(bb.XLength, 2), round(bb.YLength, 2)], origin=[bb.XMin, bb.YMax]),
          open(OUT + '/plates_outline.json', 'w'), indent=1)
Part.makeCompound(list(H.plates(PILOT_LASER))).exportStep(OUT + '/plates_pcb.step')    # plates in robot position
print('HP edges', len(edges), 'bites', len(bites))
