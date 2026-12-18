# Parametric frame for the hexapod (6x SG90).
# World frame: X forward, Y left, Z up, origin = centre of the bottom plate underside.
import math
import FreeCAD as App
import Part
from cadlib import *

PLATE_T, GAP = 3.0, 20.0                 # plate thickness, gap between plates (M3 x 20 standoffs)
TOP_Z = PLATE_T + GAP                    # underside of top plate
BOARD_STANDOFF = 10.0                    # M3 x 10 standoffs under the PCB
M3_CLEAR, M3_INSERT, M3_INSERT_DEPTH = 3.3, 4.0, 4.6



# =====================================================================
# HEXAPOD - 4 corner legs swing fore/aft, 2 middle legs rock to lift a side
# =====================================================================
class Hex:
    PTS = [(82, 28), (74, 48), (-74, 48), (-82, 28), (-82, -28), (-74, -48), (74, -48), (82, -28)]
    R = 5.0
    CX, CY = 65.0, 38.0                  # corner yaw shafts
    CORNER_DIR = 40.0                    # neutral leg direction, degrees from lateral toward front/rear
    YM, ZM, XW = 50.0, -12.5, 15.7       # middle shaft Y, Z, wall plane |X|
    FOOT_Z = -55.0
    # 84 x 100 board; the 18650 holder sits on its rear strip, and the holder's own centre hole (42, 88.2) is the
    # fifth standoff
    BOARD = dict(w=84.0, h=100.0, holes=[(4, 72), (80, 72), (4, 22), (80, 58), (42, 88.2)],
                 step='hexapod_controller/fab/hexapod_controller.step',
                 tex='hex_board.jpg',
                 supermini=(42.0, 10.76))
    CELL = (42.0, 88.2, 9.3, 65.2)       # 18650 in the on-board holder: PCB centre x, y, radius, length (along PCB x)
    CORNERS = [('FL', 1, 1), ('RL', -1, 1), ('FR', 1, -1), ('RR', -1, -1)]
    MIDS = [('ML', 1), ('MR', -1)]
    STANDOFFS = [(45, 20), (45, -20), (-45, 20), (-45, -20), (76, 0), (-76, 0)]
    PCB_T = 1.6
    # PCB leg option (hexapod_legs_pcb/): corner leg = arm (2 glued layers, horn cut through layer A) +
    # a vertical blade whose tab goes through a slot in the arm and is soldered to copper pads on both sides.
    ARM_END = 30.0                       # arm capsule end (centre), x
    SLOT = (20.5, 30.5)                  # blade tab / arm slot along x
    BLADE_R, FOOT_X = 4.5, 58.0

    def __init__(self, legs='print', frame='print'):
        self.pcb = legs == 'pcb'
        self.MID_T = 2 * self.PCB_T if self.pcb else 5.0
        # PCB frame option (hexapod_plates_pcb/): both plates 1.6 mm FR4. The bottom plate's underside stays at
        # z = 0 (all servos hang from it) and the gap stays 20 mm (same M3 x 20 standoffs), so only the top plate
        # and the controller board move down by 1.4 mm.
        self.fpcb = frame == 'pcb'
        self.PT = self.PCB_T if self.fpcb else PLATE_T
        self.TOP_Z = self.PT + GAP
        self.BOARD_Z = self.TOP_Z + self.PT + BOARD_STANDOFF

    @staticmethod
    def board_xy(bx, by):
        return (Hex.BOARD['h'] / 2 - by, Hex.BOARD['w'] / 2 - bx)

    def corner_S(self, sx, sy):
        return frame((sx * self.CX, sy * self.CY, 0), (sx, 0, 0), (0, 0, -1))

    def corner_O(self, sx, sy, a):
        return self.corner_S(sx, sy).multiply(rotz(-sx * sy * (90 - self.CORNER_DIR) + a))

    def mid_S(self, sy):
        return frame((-sy * self.XW, sy * self.YM, self.ZM), (0, sy, 0), (sy, 0, 0))

    def mid_O(self, sy, a):
        return self.mid_S(sy).multiply(rotz(a))

    def corner_leg_pcb_parts(self):      # output frame; returns arm layer A, arm layer B, blade
        z0, t = HORN_MATE, self.PCB_T
        s0, s1 = self.SLOT
        slot = capsule((s0, 0), (s1, 0), 0.9, -30, 30)
        arm = lambda za, zb: capsule((0, 0), (self.ARM_END, 0), 6.0, za, zb)
        A = cut(arm(z0, z0 + t), [horn_pocket(0), slot])
        B = cut(arm(z0 + t, z0 + 2 * t), [horn_pocket(0), slot])
        d1 = -self.FOOT_Z - self.BLADE_R            # foot centre depth (foot bottom at -FOOT_Z)
        prof = fuse([box(s0, s1, z0, z0 + 2 * t, -t / 2, t / 2),                 # tab, in (x, depth)
                     box(s0 - 2.0, s1 + 2.5, z0 + 2 * t, z0 + 2 * t + 6.6, -t / 2, t / 2),   # shoulder
                     capsule((s0 + 5.0, z0 + 2 * t + 4.6), (self.FOOT_X, d1), self.BLADE_R, -t / 2, t / 2)])
        prof.rotate(V(0, 0, 0), V(1, 0, 0), 90)     # profile y (depth) -> frame z, thickness -> y
        return A, B, prof

    def mid_leg_pcb_parts(self):
        t, ml = self.PCB_T, self.mid_leg()
        big = lambda za, zb: box(-30, 100, -80, 30, za, zb)
        return ml.common(big(HORN_MATE, HORN_MATE + t)), ml.common(big(HORN_MATE + t, HORN_MATE + 2 * t))

    def corner_leg(self):                # corner output frame: z = down, x = radial
        if self.pcb:
            return fuse(list(self.corner_leg_pcb_parts()))
        z0 = HORN_MATE
        arm = capsule((0, 0), (24, 0), 6.0, z0, z0 + 6)
        strut = capsule((20, z0 + 3.3), (58, -self.FOOT_Z - 4.2), 4.2, -6, 6)  # (x, depth) profile
        strut.rotate(V(0, 0, 0), V(1, 0, 0), 90)
        return cut(fuse([arm, strut]), horn_pocket(0))

    def mid_leg(self):                   # middle output frame: x outward, y up, z along shaft
        z0, z1 = HORN_MATE, HORN_MATE + self.MID_T
        dz = -self.FOOT_Z + self.ZM      # 42.5 below the axis
        a = capsule((0, 0), (30, -8), 6.5, z0, z1)
        b = capsule((30, -8), (45, -(dz - 4.5)), 4.5, z0, z1)
        return cut(fuse([a, b]), horn_pocket(math.degrees(math.atan2(-8, 30))))

    def insert_pts_local(self):          # heat-set insert spots in the middle bracket flange (S frame)
        return [(-20, -5.3), (-20, -19.8), (-6, -19.8), (-6, -5.3)]

    def mid_bracket(self):               # in middle servo frame S (x = outward Y, y = up Z, z = along X)
        xc = BODY_CX
        top = -self.ZM                   # plate underside in local y (12.5)
        wall = box(xc - 18.8, xc + 18.8, -9, top, -3, 0)
        flange = box(-24, -3, top - 5, top, -23.8, 0)
        g = Part.Face(Part.makePolygon([V(-24, top - 5, -3), V(-24, top - 5, -20), V(-24, -5, -3), V(-24, top - 5, -3)]))
        gusset = g.extrude(V(3, 0, 0))
        ins = [cyl(M3_INSERT / 2, (x, top + 1, z), (0, -1, 0), M3_INSERT_DEPTH + 1) for (x, z) in self.insert_pts_local()]
        return cut(fuse([wall, flange, gusset]), servo_mount_cuts(PILOT_PRINT) + ins)

    def plates(self, pilot):
        if self.fpcb: pilot = PILOT_LASER            # M2 bolt + nut through FR4
        bot = rounded_poly_plate(self.PTS, 0, self.PT, self.R)
        top = rounded_poly_plate(self.PTS, self.TOP_Z, self.TOP_Z + self.PT, self.R)
        sc = [placed(c, self.corner_S(sx, sy)) for (n, sx, sy) in self.CORNERS for c in servo_mount_cuts(pilot)]
        if self.fpcb:                                # corner reliefs: a PCB router can't cut sharp inside corners
            w, hl = SG90_W / 2 + FIT, SG90_L / 2 + FIT
            sc += [placed(zcyl(0.75, BODY_CX + i * hl, j * w, -30, 30), self.corner_S(sx, sy))
                   for (n, sx, sy) in self.CORNERS for i in (-1, 1) for j in (-1, 1)]
        mid_holes = []
        for (n, sy) in self.MIDS:
            S = self.mid_S(sy)
            for (x, z) in self.insert_pts_local():
                p = apply(S, (x, 0, z))
                mid_holes.append(zcyl(M3_CLEAR / 2, p.x, p.y, -1, 40))
        so = [zcyl(M3_CLEAR / 2, x, y, -1, 40) for (x, y) in self.STANDOFFS]
        midwire = [capsule((-33, 22), (-23, 22), 2.5, -1, 40), capsule((23, -22), (33, -22), 2.5, -1, 40)]
        boardh = [zcyl(1.6, *self.board_xy(*h), -1, 40) for h in self.BOARD['holes']]
        slots = [capsule((s * 56, -12), (s * 56, 12), 3.0, -1, 40) for s in (-1, 1)] + \
                [capsule((-46, -8), (-46, 8), 3.0, -1, 40)]
        return cut(bot, sc + mid_holes + so + midwire), cut(top, so + boardh + slots)

    def assembly(self, a_corner=0.0, a_mid=0.0, pilot=PILOT_PRINT):
        P = []
        bot, top = self.plates(pilot)
        P += [('plate_bottom', bot, 'frame', None), ('plate_top', top, 'frame', None)]
        cx, cy, r, ln = self.CELL                    # cell axis along PCB x = robot Y, 1.2 mm above the board top
        x, y = self.board_xy(cx, cy)
        zc = self.BOARD_Z + 1.6 + 1.2 + r
        P.append(('battery', cyl(r, (x, y - ln / 2, zc), (0, 1, 0), ln), 'battery', None))
        cl, ml, mb, sv, hn = self.corner_leg(), self.mid_leg(), self.mid_bracket(), sg90_model(), horn_model(0)
        hn_mid = horn_model(math.degrees(math.atan2(-8, 30)))
        for (n, sx, sy) in self.CORNERS:
            a = a_corner[n] if isinstance(a_corner, dict) else a_corner
            S, O = self.corner_S(sx, sy), self.corner_O(sx, sy, a)
            P += [(n + '_servo', placed(sv, S), 'servo', None),
                  (n + '_horn', placed(hn, O), 'horn', n),
                  (n + '_leg', placed(cl, O), 'leg', n)]
        for (n, sy) in self.MIDS:
            a = a_mid[n] if isinstance(a_mid, dict) else a_mid
            S, O = self.mid_S(sy), self.mid_O(sy, a)
            P += [(n + '_bracket', placed(mb, S), 'frame', None),
                  (n + '_servo', placed(sv, S), 'servo', None),
                  (n + '_horn', placed(hn_mid, O), 'horn', n),
                  (n + '_leg', placed(ml, O), 'leg', n)]
        return P

    def ignore(self):
        return {(n + '_servo', n + '_horn') for n in ['FL', 'RL', 'FR', 'RR', 'ML', 'MR']}

    def joints(self):
        J = []
        for (n, sx, sy) in self.CORNERS:
            S = self.corner_S(sx, sy)
            J.append(dict(id=n, parent=None, pivot=list(apply(S, (0, 0, 0))), axis=list(apply(S, (0, 0, 1)) - apply(S, (0, 0, 0)))))
        for (n, sy) in self.MIDS:
            S = self.mid_S(sy)
            J.append(dict(id=n, parent=None, pivot=list(apply(S, (0, 0, 0))), axis=list(apply(S, (0, 0, 1)) - apply(S, (0, 0, 0)))))
        return J

    def corner_foot(self, n, a):
        sx, sy = [(s1, s2) for (m, s1, s2) in self.CORNERS if m == n][0]
        return apply(self.corner_O(sx, sy, a), (58, 0, -self.FOOT_Z))

    def mid_foot(self, n, a):
        sy = [s for (m, s) in self.MIDS if m == n][0]
        return apply(self.mid_O(sy, a), (45, self.FOOT_Z - self.ZM, HORN_MATE + self.MID_T / 2))
