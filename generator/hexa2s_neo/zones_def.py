# High-current copper, board-relative mm (see locked_copper.py for how these are used).
import neo_ring
from placement import RING, SERVO_Y, CAP_X, W, BUCK
def bk(x, y): return round(x + BUCK[0], 3), round(y + BUCK[1], 3)          # the quadruped's buck copper, moved
POWER_ZONES = [
    # battery input: JST pin 1 down to Q1's drain
    ('/BAT_IN', [(23.7, 6.0), (27.2, 6.0), (27.2, 12.0), (23.7, 12.0)]),
    # battery after Q1: source down to four vias onto the bottom-layer trunk
    ('VBAT', [(24.9, 12.8), (28.1, 12.8), (28.1, 17.6), (24.9, 17.6)]),
    # VBAT at the buck: VIN pin, C2, C13 and C1, with the trunk's vias
    ('VBAT', [bk(*q) for q in ((66.1, 5.4), (71.3, 5.4), (71.3, 1.4), (77.2, 1.4), (77.2, 5.1), (72.4, 5.1), (72.4, 6.9),
                               (66.1, 6.9))]),
    # 5 V rail, one piece: a bar across the board between the first and second servo rows, through L1's output and
    # C11/C12; a column of header V+ pins at each end; the left one goes on to C3
    ('VSERVO', [(3.9, 31.2), (6.6, 31.2), (6.6, 36.0), (34.8, 36.0), (34.8, 34.9), (38.9, 34.9), (38.9, 36.0), (77.4, 36.0),
                (77.4, 31.2), (80.1, 31.2), (80.1, 52.0), (77.4, 52.0), (77.4, 39.0), (34.8, 39.0), (34.8, 39.7), (29.1, 39.7),
                (29.1, 39.0), (6.6, 39.0), (6.6, 52.9), (21.6, 52.9), (21.6, 55.3), (3.9, 55.3)]),
]
# (net, x0, y0, x1, y1, width[, layer])
LOCKED_TRACKS = [
    # battery +, bottom layer: BT1 pad 1 up past H1, up the free column beside the left headers, right to the JST's pin 1
    ('/BAT_IN', 6.5, 88.2, 6.5, 79.0, 2.5, 'B'), ('/BAT_IN', 6.5, 79.0, 10.0, 79.0, 2.0, 'B'),
    ('/BAT_IN', 10.0, 79.0, 10.0, 9.6, 2.0, 'B'), ('/BAT_IN', 10.0, 9.6, 24.6, 9.6, 2.0, 'B'),
    ('/BAT_IN', 24.6, 9.6, 24.6, 6.8, 2.0, 'B'),
    # screw terminal pin 1 to JST pin 1, above the JST's pin 2
    ('/BAT_IN', 17.8, 3.65, 19.0, 4.85, 1.5, 'B'), ('/BAT_IN', 19.0, 4.85, 23.75, 4.85, 1.5, 'B'),
    ('/BAT_IN', 23.75, 4.85, 24.6, 5.7, 1.2, 'B'), ('/BAT_IN', 24.6, 5.7, 24.6, 6.8, 1.2, 'B'),
    # VBAT, bottom layer: from Q1 below the Super Mini's antenna keepout to the buck's input
    ('VBAT', 26.3, 15.9, 26.3, 24.7, 2.0, 'B'), ('VBAT', 26.3, 24.7, 38.2, 24.7, 2.2, 'B'),
    # middle of the pack: BT1 - to BT2 + at the right-hand end
    ('Net-(BT1--)', 77.5, 88.2, 77.5, 110.6, 3.0),
    # 5 V to the ring: bottom layer, from the bar straight down to the ring's 5 V circle; C15 on the way
    ('VSERVO', 42.0, 37.0, 42.0, 47.8, 1.6, 'B'), ('VSERVO', 42.0, 38.2, 43.86, 38.2, 0.8, 'B'),
]
# TPS565208 switch node (narrow between the pins, then wide), boot capacitor, GND pin to its vias
for net, x0, y0, x1, y1, w in (('/TPS_SW', 65.5, 6.35, 65.5, 8.3, 0.6), ('/TPS_SW', 65.5, 8.3, 65.5, 10.9, 1.5),
                               ('/TPS_SW', 65.5, 8.3, 62.0, 8.3, 0.5), ('/TPS_SW', 62.0, 8.3, 62.0, 6.04, 0.5),
                               ('/TPS_BST', 64.55, 3.65, 62.3, 3.65, 0.3), ('/TPS_BST', 62.3, 3.65, 62.0, 3.96, 0.3),
                               ('GND', 64.55, 6.5, 63.35, 6.5, 0.6), ('GND', 63.35, 5.8, 63.35, 7.1, 0.6)):
    LOCKED_TRACKS.append((net, *bk(x0, y0), *bk(x1, y1), w))
LOCKED_VIAS = [('VBAT', 25.6, 15.9), ('VBAT', 26.9, 15.9), ('VBAT', 25.6, 17.0), ('VBAT', 26.9, 17.0),
               ('VBAT', 37.6, 24.1), ('VBAT', 38.8, 24.1), ('VBAT', 37.6, 25.4), ('VBAT', 38.8, 25.4),
               ('VSERVO', 41.6, 36.7), ('VSERVO', 42.4, 36.7), ('VSERVO', 41.6, 37.7), ('VSERVO', 42.4, 37.7)]
cx, cy, first = RING
LOCKED_VIAS += [('VSERVO', *neo_ring.at(cx, cy, -90, neo_ring.R_5V, t)) for t in (-0.45, 0.45)]
_t, _v = neo_ring.copper(cx, cy, first)
LOCKED_TRACKS += _t; LOCKED_VIAS += _v
# 5 V from the header V+ column to each servo LED's VDD pad, and on to its capacitor on the back
for y in SERVO_Y:
    for x, s, yy in ((0, 1, y - 1.65), (W, -1, y + 1.65)):
        LOCKED_TRACKS += [('VSERVO', x + s * 5.24, yy, x + s * 10.65, yy, 0.9), ('VSERVO', x + s * 10.65, yy, x + s * 12.2, yy, 0.5),
                          ('VSERVO', x + s * 12.2, yy, x + s * (CAP_X - 1.04), yy, 0.5, 'B')]
        LOCKED_VIAS += [('VSERVO', x + s * 12.2, yy)]
# GND vias: at the TPS565208's GND pin, at its input and output capacitors, beside the electrolytics' - pads
GND_VIAS = [bk(*q) for q in ((63.35, 5.8), (63.35, 7.1), (70.15, 8.9), (69.7, 10.2), (70.9, 10.2), (78.0, 9.0), (74.4, 9.0))]
GND_VIAS += [(27.9, 54.1), (24.7, 56.1)]
# hand soldering: thermal spokes on the GND pads of the NeoPixels, their capacitors and the small logic parts (the buck's
# parts keep solid copper)
SPOKE_REFS = ['C4', 'C5', 'C6', 'C7', 'C8', 'C15', 'D2', 'R3', 'R17'] + [f'LED{n}' for n in range(1, 15)]
SPOKE_REFS += [f'C{20 + n}' for n in range(1, 15)]
