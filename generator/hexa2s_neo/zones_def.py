# High-current copper, board-relative mm (see locked_copper.py for how these are used).
import neo_ring
from placement import RING, SERVO_Y, LED_X, CAP_X, HDR_X, BUS_X, MX, W, BT1_Y, BT2_Y
BAR0, BAR1 = 28.3, 31.3              # 5 V bar across the board, under the front edge of the BT1 holder
BAR = 29.6
POWER_ZONES = [
    # battery input: Q1's drain and its vias
    ('/BAT_IN', [(27.2, 25.9), (30.8, 25.9), (30.8, 27.95), (27.2, 27.95)]),
    # battery after Q1: source and its vias; then, through the bottom layer, C1, C13, C2 and the TPS565208's VIN pin
    ('VBAT', [(27.3, 20.8), (30.1, 20.8), (30.1, 22.3), (28.7, 22.3), (28.7, 24.0), (27.3, 24.0)]),
    ('VBAT', [(14.2, 14.1), (19.4, 14.1), (19.4, 9.2), (27.1, 9.2), (27.1, 14.2), (20.5, 14.2), (20.5, 15.5), (14.2, 15.5)]),
    # 5 V rail: L1's output, C11/C12, C3, then down to the bar that feeds both servo columns and the ring
    ('VSERVO', [(9.9, 23.5), (17.4, 23.5), (17.4, 19.9), (19.85, 19.9), (19.85, 23.7), (17.5, 23.7), (17.5, BAR0),
                (22.4, BAR0), (22.4, 24.1), (25.0, 24.1), (25.0, BAR0), (W - 2.5, BAR0), (W - 2.5, BAR1), (2.5, BAR1),
                (2.5, BAR0), (9.9, BAR0)]),
]
# (net, x0, y0, x1, y1, width[, layer])
LOCKED_TRACKS = [
    # battery +, bottom layer: BT1 pad 1, right under the holder, up to the JST's pin 1 and the screw terminal, and to
    # Q1's drain
    ('/BAT_IN', 5.0, BT1_Y, 5.0, 34.2, 2.5, 'B'), ('/BAT_IN', 5.0, 34.2, 20.8, 34.2, 2.5, 'B'),
    ('/BAT_IN', 20.8, 34.2, 20.8, 9.2, 2.5, 'B'), ('/BAT_IN', 20.8, 9.2, 20.8, 6.8, 1.9, 'B'),
    ('/BAT_IN', 14.2, 3.65, 15.4, 4.85, 1.5, 'B'), ('/BAT_IN', 15.4, 4.85, 19.95, 4.85, 1.5, 'B'),
    ('/BAT_IN', 19.95, 4.85, 20.8, 5.7, 1.2, 'B'), ('/BAT_IN', 20.8, 5.7, 20.8, 6.8, 1.2, 'B'),
    ('/BAT_IN', 20.8, 34.2, 29.0, 34.2, 2.5, 'B'), ('/BAT_IN', 29.0, 34.2, 29.0, 27.1, 2.5, 'B'),
    ('/BAT_IN', 27.7, 26.4, 30.3, 26.4, 1.0, 'B'), ('/BAT_IN', 27.7, 27.4, 30.3, 27.4, 1.0, 'B'),
    # VBAT: Q1's source vias to C1's vias
    ('VBAT', 27.8, 21.2, 29.6, 21.2, 0.8, 'B'), ('VBAT', 27.8, 22.0, 29.6, 22.0, 0.8, 'B'), ('VBAT', 28.6, 21.6, 28.6, 13.1, 2.0, 'B'),
    ('VBAT', 28.6, 13.1, 25.6, 13.1, 1.8, 'B'),
    # middle of the pack: BT1 - to BT2 + at the right-hand end
    ('Net-(BT1--)', 76.0, BT1_Y, 76.0, BT2_Y, 3.0),
    # TPS565208 switch node (narrow between the pins, then wide), boot capacitor, GND pin to its vias
    ('/TPS_SW', 13.6, 14.95, 13.6, 16.9, 0.6), ('/TPS_SW', 13.6, 16.9, 13.6, 19.5, 1.5),
    ('/TPS_SW', 13.6, 16.9, 10.1, 16.9, 0.5), ('/TPS_SW', 10.1, 16.9, 10.1, 10.2, 0.5),
    ('/TPS_BST', 12.64, 9.9, 12.64, 12.25, 0.3),
    ('GND', 12.65, 15.1, 11.45, 15.1, 0.6), ('GND', 11.45, 14.4, 11.45, 15.7, 0.6),
    # 5 V, joined end to end: L1's output, C11/C12 and C3 to the bar, and the bar to both servo buses
    ('VSERVO', 13.6, 25.1, 11.7, 25.1, 1.4), ('VSERVO', 11.7, 25.1, 11.7, BAR, 1.4), ('VSERVO', 11.7, BAR, BUS_X, BAR, 1.2),
    ('VSERVO', 18.65, 20.84, 18.65, 22.76, 1.0), ('VSERVO', 18.65, 22.76, 16.8, 23.9, 0.8), ('VSERVO', 16.8, 23.9, 13.6, 25.1, 0.8),
    ('VSERVO', 11.7, BAR, 23.7, BAR, 1.2), ('VSERVO', 23.7, 25.8, 23.7, BAR, 1.4), ('VSERVO', 23.7, BAR, 40.5, BAR, 1.2),
    ('VSERVO', 40.5, BAR, 51.2, BAR, 1.2), ('VSERVO', 51.2, BAR, W - BUS_X, BAR, 1.2), ('VSERVO', 51.2, BAR, 51.2, 26.64, 0.8),
    # 5 V to the feedback divider: R18 down to C11/C12 on the bottom layer
    ('VSERVO', 18.35, 12.2, 18.7, 13.4, 0.4), ('VSERVO', 18.7, 13.4, 18.7, 21.8, 0.4, 'B'),
    # 5 V to the 3.3 V regulator under the Super Mini: from the right servo bus on the bottom layer, between two header pins
    ('VSERVO', W - BUS_X, 8.2, 71.2, 8.2, 0.6, 'B'), ('VSERVO', 71.2, 8.2, MX + 5.2, 8.2, 0.4, 'B'),
    ('VSERVO', MX + 5.2, 7.25, MX + 5.2, 8.2, 0.4), ('VSERVO', MX + 5.2, 8.2, MX + 5.2, 9.15, 0.4), ('VSERVO', MX + 5.2, 9.15, MX + 5.2, 11.3, 0.4),
    ('VSERVO', MX + 5.2, 7.25, MX + 4.0, 7.25, 0.4), ('VSERVO', MX + 5.2, 9.15, MX + 4.0, 9.15, 0.4),
    # 5 V to the ring: bottom layer, from the bar between LED5 and LED6 to the ring's 5 V circle
    ('VSERVO', 40.5, 30.4, 40.5, BAR, 1.6, 'B'), ('VSERVO', 40.5, BAR, 40.5, RING[1] + 5.2, 1.6, 'B'),
]
LOCKED_VIAS = [('VSERVO', x, y) for x in (39.8, 40.5, 41.2) for y in (BAR, 30.4)]
LOCKED_VIAS += [('VSERVO', 18.7, 13.4), ('VSERVO', 18.7, 21.8), ('VSERVO', MX + 5.2, 8.2)]
LOCKED_VIAS += [('VBAT', x, y) for x in (25.6, 26.8) for y in (12.6, 13.6)] + [('VBAT', x, y) for x in (27.8, 28.7, 29.6) for y in (21.2, 22.0)]
LOCKED_VIAS += [('/BAT_IN', x, y) for x in (27.6, 30.4) for y in (26.25, 26.95, 27.65)]
cx, cy, first = RING
LOCKED_VIAS += [('VSERVO', *neo_ring.at(cx, cy, 90.0, neo_ring.R_5V, t)) for t in (-0.7, 0.0, 0.7)]
_t, _v = neo_ring.copper(cx, cy, first)
LOCKED_TRACKS += _t; LOCKED_VIAS += _v
# servo columns: a 5 V bus on the bottom layer under the LEDs, fed from the bar by six vias, with each header's V+ pin,
# each LED's VDD pad and each LED's capacitor
for x, s in ((0, 1), (W, -1)):
    X = lambda d: x + s * d
    LOCKED_TRACKS += [('VSERVO', X(BUS_X), SERVO_Y[0] - 1.75, X(BUS_X), BAR, 2.0, 'B'), ('VSERVO', X(BUS_X), BAR, X(BUS_X), 30.4, 2.0, 'B')]
    LOCKED_VIAS += [('VSERVO', X(BUS_X + dx), y) for dx in (-0.7, 0.0, 0.7) for y in (BAR, 30.4)]
    for y in SERVO_Y:
        LOCKED_TRACKS += [('VSERVO', X(HDR_X), y, X(BUS_X), y, 1.4, 'B'),
                          ('VSERVO', X(4.3), y - 1.75, X(CAP_X - 1.04), y - 2.75, 0.6)]
        LOCKED_VIAS += [('VSERVO', X(4.3), y - 1.75)]
        if s > 0: LOCKED_TRACKS += [('VSERVO', X(4.3), y - 1.75, X(LED_X - 2.45), y - 0.4, 0.6)]
        else:                                                  # the right LEDs are turned round: VDD at their lower end
            LOCKED_TRACKS += [('VSERVO', X(BUS_X), y + 2.8, X(5.0), y + 2.8, 0.8, 'B'), ('VSERVO', X(5.0), y + 2.8, X(LED_X - 2.45), y + 2.8, 0.6)]
            LOCKED_VIAS += [('VSERVO', X(5.0), y + 2.8)]
# GND pins of the left headers: each its own via, so that a signal track cannot box it in
LOCKED_TRACKS.append(('GND', HDR_X, 1.65, 2.9, 0.75, 0.4)); LOCKED_VIAS.append(('GND', 2.9, 0.75))
for y in SERVO_Y[1:]:
    LOCKED_TRACKS += [('GND', HDR_X, y - 2.54, 3.2, y - 2.54, 0.4), ('GND', 3.2, y - 2.54, 4.5, y - 3.84, 0.4), ('GND', 4.5, y - 3.84, 5.18, y - 3.84, 0.4)]
    LOCKED_VIAS.append(('GND', 5.18, y - 3.84))
# GND vias: at the TPS565208's GND pin, its input and output capacitors, on both sides of the battery + track (the top
# layer carries the ground across it), and left of the cut-out for the battery return
GND_VIAS = [(11.45, 14.4), (11.45, 15.7), (16.8, 18.0), (16.8, 19.2), (18.5, 26.5),
            (25.2, 16.9), (26.3, 16.9), (25.2, 18.3), (26.3, 18.3), (25.2, 19.7), (26.3, 19.7),
            (63.0, 24.38),                                                           # at the AUX header
            (32.0, 33.0), (33.2, 33.0), (32.0, 34.6), (33.2, 34.6)]
# hand soldering: thermal spokes on the GND pads of the NeoPixels, their capacitors and the small logic parts (the buck's
# parts keep solid copper)
SPOKE_REFS = ['C4', 'C5', 'C6', 'C15', 'D2', 'R1', 'R3', 'R17'] + [f'LED{n}' for n in range(1, 15)]
SPOKE_REFS += [f'C{20 + n}' for n in range(1, 15)]
# no GND pour here (layer, x0, y0, x1, y1): the strips between the 5 V buses and the board edges would be cut-off islands;
# the servo GND pins join the top layer's pour
NO_POUR = [('B', 0.0, 2.4, 2.6, 28.0), ('B', W - 2.6, 0.0, W, 28.0)]
