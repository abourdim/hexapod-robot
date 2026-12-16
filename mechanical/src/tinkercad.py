# Hexapod assembly with PCB legs and plates, as STL files for Tinkercad (it imports STL/OBJ/SVG, not STEP).
# Tinkercad drops every imported file onto the middle of the workplane, which loses the positions between
# files. So each group file carries two tiny 0.5 mm marker cubes at the corners of the whole assembly's
# bounding box: every file then has the same box and lands in the same place, and the groups line up.
# Run: freecad.cmd tinkercad.py
import sys, os, math
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))   # repo root
sys.path.insert(0, os.path.join(ROOT, 'mechanical', 'src'))
from robots import *
import Mesh, MeshPart

def board_shape(R, z):                    # controller STEP from KiCad, on its standoffs (as make_robots.py)
    s = Part.read(os.path.join(ROOT, R.BOARD['step']))
    w, h = R.BOARD['w'], R.BOARD['h']
    sub = [so for so in s.Solids if abs(so.BoundBox.XLength - w) < 0.5 and abs(so.BoundBox.YLength - h) < 0.5
           and so.BoundBox.ZLength < 2.0]
    bb = (sub[0] if sub else s).BoundBox
    s.translate(V(-(bb.XMin + bb.XMax) / 2, -(bb.YMin + bb.YMax) / 2, -bb.ZMin))
    s.rotate(V(0, 0, 0), V(0, 0, 1), -90)
    s.translate(V(0, 0, z))
    return s

def write_groups(OUT, prefix, groups):
  os.makedirs(OUT, exist_ok=True)
  bb = App.BoundBox()
  for items in groups.values():
      for s, _ in items: bb.add(s.BoundBox)
  m0, m1 = V(bb.XMin - 1, bb.YMin - 1, bb.ZMin - 1), V(bb.XMax + 1, bb.YMax + 1, bb.ZMax + 1)
  marker = lambda p: Part.makeBox(0.5, 0.5, 0.5, p - V(0.25, 0.25, 0.25))

  def mesh_of(items, markers=True):
      m = Mesh.Mesh()
      for s, d in items + ([(marker(m0), 0.1), (marker(m1), 0.1)] if markers else []):
          m.addMesh(MeshPart.meshFromShape(Shape=s, LinearDeflection=d, AngularDeflection=0.35, Relative=False))
      return m

  allm = Mesh.Mesh()
  for k, items in groups.items():
      m = mesh_of(items)
      m.write(os.path.join(OUT, prefix + k + '.stl'))
      allm.addMesh(mesh_of(items, markers=False))
      print('TC', k, m.CountFacets, round(os.path.getsize(os.path.join(OUT, prefix + k + '.stl')) / 1e6, 2), 'MB',
            [round(m.BoundBox.XLength, 1), round(m.BoundBox.YLength, 1), round(m.BoundBox.ZLength, 1)])
  allm.write(os.path.join(OUT, prefix + 'all_in_one.stl'))
  print('TC all', allm.CountFacets, round(os.path.getsize(os.path.join(OUT, prefix + 'all_in_one.stl')) / 1e6, 2), 'MB',
        [round(allm.BoundBox.XLength, 1), round(allm.BoundBox.YLength, 1), round(allm.BoundBox.ZLength, 1)])

H = Hex('pcb', 'pcb')
PH = H.assembly(0, 0)
hg = {'1_frame': [], '2_servos': [], '3_corner_legs_pcb': [], '4_middle_legs_pcb': [], '5_battery': [], '6_controller_board': []}
for n, sh, g, j in PH:
    k = ('3_corner_legs_pcb' if (g == 'leg' and n[:2] in ('FL', 'FR', 'RL', 'RR')) else '4_middle_legs_pcb' if g == 'leg' else
         '2_servos' if g in ('servo', 'horn') else '5_battery' if g == 'battery' else '1_frame')
    hg[k].append((sh, 0.08))
hg['1_frame'] += [(zcyl(2.5, x, y, H.PT, H.TOP_Z), 0.08) for (x, y) in H.STANDOFFS]
hg['1_frame'] += [(zcyl(2.5, *H.board_xy(*hb), H.TOP_Z + H.PT, H.BOARD_Z), 0.08) for hb in H.BOARD['holes']]
hg['6_controller_board'].append((board_shape(H, H.BOARD_Z), 0.15))
write_groups(ROOT + '/mechanical/hexapod/tinkercad', 'hexapod_', hg)
print('TC hex done')
