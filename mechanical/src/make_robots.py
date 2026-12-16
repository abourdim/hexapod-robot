# Build every CAD output:  freecad.cmd make_robots.py   (or ./build.sh)
import sys, os, json, math, time, itertools
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))   # repo root
sys.path.insert(0, os.path.join(ROOT, 'mechanical', 'src'))
import FreeCAD as App, Part
from robots import *

MECH = ROOT + '/mechanical'
VIEW = ROOT + '/robot_3d/cad'
QUICK = '--quick' in sys.argv
report = {}


def mk(*p):
    d = os.path.join(*p)
    os.makedirs(d, exist_ok=True)
    return d


def board_shape(R, z):
    """KiCad STEP of the controller, rotated/centred onto the top plate standoffs."""
    s = Part.read(os.path.join(ROOT, R.BOARD['step']))
    w, h = R.BOARD['w'], R.BOARD['h']
    sub = [so for so in s.Solids if abs(so.BoundBox.XLength - w) < 0.5 and abs(so.BoundBox.YLength - h) < 0.5
           and so.BoundBox.ZLength < 2.0]
    bb = (sub[0] if sub else s).BoundBox
    s.translate(V(-(bb.XMin + bb.XMax) / 2, -(bb.YMin + bb.YMax) / 2, -bb.ZMin))
    s.rotate(V(0, 0, 0), V(0, 0, 1), -90)        # PCB +x -> robot -Y, PCB down (y) -> robot back
    s.translate(V(0, 0, z))
    return s


def mass(shape, infill=0.45):
    return shape.Volume / 1000 * 1.24 * infill  # PLA, rough (walls+infill)


# ------------------------------------------------------------------ parts
def export_parts(name, items, plates):
    d_stl, d_step, d_dxf = mk(MECH, name, 'stl'), mk(MECH, name, 'step'), mk(MECH, name, 'dxf')
    rows = []
    for (fn, shape, qty, pose) in items:
        s = to_print_pose(shape, **pose)
        write_stl(s, os.path.join(d_stl, fn + '.stl'))
        s.exportStep(os.path.join(d_step, fn + '.step'))
        bb = s.BoundBox
        rows.append(dict(part=fn, qty=qty, size='%.0f x %.0f x %.0f' % (bb.XLength, bb.YLength, bb.ZLength),
                         grams=round(mass(s), 1)))
    for (fn, shape) in plates:
        n = write_dxf(shape, os.path.join(d_dxf, fn + '_3mm.dxf'))
        rows.append(dict(part=fn + '_3mm.dxf', entities=n))
    return rows


def export_assembly(name, P, R, z_board):
    comp = [s for (n, s, g, j) in P]
    try:
        comp.append(board_shape(R, z_board))
        board_ok = True
    except Exception as e:
        board_ok = str(e)
    Part.makeCompound(comp).exportStep(os.path.join(MECH, name, name + '_assembly.step'))
    return board_ok


def export_viewer(key, R, P0, extra):
    d = mk(VIEW, key)
    parts = []
    for (n, s, g, j) in P0:
        fn = n + '.stl'
        write_stl(s, os.path.join(d, fn), fine=0.12)
        parts.append(dict(name=n, file=key + '/' + fn, group=g, joint=j))
    out = dict(parts=parts, joints=R.joints(), board=dict(w=R.BOARD['w'], h=R.BOARD['h'], tex=R.BOARD['tex'],
               z=TOP_Z + PLATE_T + BOARD_STANDOFF,
               holes=[R.board_xy(*h) for h in R.BOARD['holes']],
               supermini=R.board_xy(*R.BOARD['supermini'])))   # plug-in ESP32-C3 Super Mini, 8.5 mm headers
    out.update(extra)
    return out


t0 = time.time()
viewer = {}

# ================= HEXAPOD =================
H = Hex()
hb, ht = H.plates(PILOT_PRINT)
hbl, htl = H.plates(PILOT_LASER)
report['hex_parts'] = export_parts('hexapod', [
    ('plate_bottom', hb, 1, {}), ('plate_top', ht, 1, {}),
    ('mid_bracket', H.mid_bracket(), 2, dict(flip=True)),
    ('corner_leg', H.corner_leg(), 4, dict(side=True)),
    ('mid_leg', H.mid_leg(), 2, dict(flip=True))],
    [('plate_bottom', hbl), ('plate_top', htl)])
PH = H.assembly(0, 0)
report['hex_board_step'] = export_assembly('hexapod', PH, H, H.BOARD_Z)

hits = {}
for ac, am in itertools.product([-30, -15, 0, 15, 30] if not QUICK else [-30, 30],
                                [-30, -15, 0, 15, 30] if not QUICK else [-30, 30]):
    P = H.assembly(ac, am)
    h = clash([(n, s) for n, s, g, j in P], H.ignore())
    if h:
        hits['corner %d mid %d' % (ac, am)] = h
report['hex_clash'] = hits or 'none'
# foot heights of the middle legs vs rotation (find which sign pushes down)
report['hex_mid_foot_z'] = {a: round(H.mid_foot('ML', a).z, 1) for a in (-30, -20, -10, 0, 10, 20, 30)}
report['hex_corner_foot'] = {a: [round(c, 1) for c in H.corner_foot('FL', a)] for a in (-25, 0, 25)}
corner_fwd = {n: (1 if H.corner_foot(n, 5).x > H.corner_foot(n, 0).x else -1) for (n, _, _) in H.CORNERS}
mid_down = {n: (1 if H.mid_foot(n, 5).z < H.mid_foot(n, 0).z else -1) for (n, _) in H.MIDS}
viewer['hex'] = export_viewer('hex', H, PH, dict(standoffs=H.STANDOFFS, footZ=H.FOOT_Z, cornerFwd=corner_fwd, midDown=mid_down,
                                                 midFoot={n: list(H.mid_foot(n, 0)) for (n, _) in H.MIDS},
                                                 cornerFoot={n: list(H.corner_foot(n, 0)) for (n, _, _) in H.CORNERS}))
print('hex done', round(time.time() - t0, 1))

# ================= fit test =================
plate = cut(box(BODY_CX - 21, BODY_CX + 21, -10, 10, -3, 0), servo_mount_cuts(PILOT_PRINT))
pad = cut(box(-8, 22, -8.5, 8.5, HORN_MATE, HORN_MATE + 5), horn_pocket(0))
a, b = to_print_pose(plate), to_print_pose(pad, flip=True)
b.translate(V(0, 24, 0))
fit = Part.makeCompound([a, b])
mk(MECH, 'fit_test')
write_stl(fit, MECH + '/fit_test/fit_test.stl')
fit.exportStep(MECH + '/fit_test/fit_test.step')

json.dump(viewer, open(VIEW + '/robots.json', 'w'), indent=1, default=lambda v: [v.x, v.y, v.z])
json.dump(report, open(MECH + '/build_report.json', 'w'), indent=1, default=str)
print(json.dumps(report, indent=1, default=str))
print('total', round(time.time() - t0, 1))
