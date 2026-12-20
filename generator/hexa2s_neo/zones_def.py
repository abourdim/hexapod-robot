# High-current copper, board-relative mm (see locked_copper.py for how these are used).
import neo_ring
from placement import RING, SERVO_Y, LED_X, HDR_X, BUS_X, W, BT1_Y, BT2_Y
BAR0, BAR1 = 28.3, 31.3              # 5 V bar across the board, under the front edge of the BT1 holder
BAR = 29.6
POWER_ZONES = [
    # battery after Q1: from its vias to C1, C13, C2 and the TPS565208's VIN pin
    ('VBAT', [(13.7, 14.1), (18.9, 14.1), (18.9, 9.2), (26.9, 9.2), (26.9, 14.2), (20.0, 14.2), (20.0, 15.5), (13.7, 15.5)]),
    # 5 V rail: L1's output, C11/C12, C3, then down to the bar that feeds both servo columns and the ring
    ('VSERVO', [(9.4, 23.5), (16.9, 23.5), (16.9, 19.9), (19.35, 19.9), (19.35, 23.7), (17.0, 23.7), (17.0, BAR0),
                (21.9, BAR0), (21.9, 24.1), (24.5, 24.1), (24.5, BAR0), (W - 2.5, BAR0), (W - 2.5, BAR1), (2.5, BAR1),
                (2.5, BAR0), (9.4, BAR0)]),
]
# (net, x0, y0, x1, y1, width[, layer])
LOCKED_TRACKS = [
    # battery +, bottom layer: BT1 pad 1, right under the holder, straight up to the JST's pin 1, across to the screw
    # terminal, and to Q1's drain
    ('/BAT_IN', 4.5, BT1_Y, 4.5, 34.2, 2.5, 'B'), ('/BAT_IN', 4.5, 34.2, 20.3, 34.2, 2.5, 'B'),
    ('/BAT_IN', 20.3, 34.2, 20.3, 10.5, 2.5, 'B'), ('/BAT_IN', 20.3, 10.5, 20.3, 9.2, 2.5, 'B'),
    ('/BAT_IN', 20.3, 9.2, 20.3, 6.8, 1.9, 'B'), ('/BAT_IN', 20.3, 10.5, 22.7, 10.5, 1.6, 'B'),
    ('/BAT_IN', 13.7, 3.65, 14.9, 4.85, 1.5, 'B'), ('/BAT_IN', 14.9, 4.85, 19.45, 4.85, 1.5, 'B'),
    ('/BAT_IN', 19.45, 4.85, 20.3, 5.7, 1.2, 'B'), ('/BAT_IN', 20.3, 5.7, 20.3, 6.8, 1.2, 'B'),
    # VBAT: Q1's source to its four vias
    ('VBAT', 25.7, 11.45, 25.7, 12.6, 1.6, 'B'), ('VBAT', 25.1, 12.6, 26.3, 12.6, 1.2, 'B'),
    ('VBAT', 25.1, 13.6, 26.3, 13.6, 1.2, 'B'), ('VBAT', 25.1, 12.6, 25.1, 13.6, 1.0, 'B'), ('VBAT', 26.3, 12.6, 26.3, 13.6, 1.0, 'B'),
    # middle of the pack: BT1 - to BT2 + at the right-hand end
    ('Net-(BT1--)', 75.5, BT1_Y, 75.5, BT2_Y, 3.0),
    # TPS565208 switch node (narrow between the pins, then wide), boot capacitor, GND pin to its vias
    ('/TPS_SW', 13.1, 14.95, 13.1, 16.9, 0.6), ('/TPS_SW', 13.1, 16.9, 13.1, 19.5, 1.5),
    ('/TPS_SW', 13.1, 16.9, 9.6, 16.9, 0.5), ('/TPS_SW', 9.6, 16.9, 9.6, 10.2, 0.5),
    ('/TPS_BST', 12.14, 9.9, 12.14, 12.25, 0.3),
    ('GND', 12.15, 15.1, 10.95, 15.1, 0.6), ('GND', 10.95, 14.4, 10.95, 15.7, 0.6),
    # 5 V, joined end to end: L1's output, C11/C12 and C3 to the bar, and the bar to both servo buses
    ('VSERVO', 13.1, 25.1, 11.2, 25.1, 1.4), ('VSERVO', 11.2, 25.1, 11.2, BAR, 1.4), ('VSERVO', 11.2, BAR, BUS_X, BAR, 1.2),
    ('VSERVO', 18.15, 20.84, 18.15, 22.76, 1.0), ('VSERVO', 18.15, 22.76, 16.3, 23.9, 0.8), ('VSERVO', 16.3, 23.9, 13.1, 25.1, 0.8),
    ('VSERVO', 11.2, BAR, 23.2, BAR, 1.2), ('VSERVO', 23.2, 25.8, 23.2, BAR, 1.4), ('VSERVO', 23.2, BAR, 40.0, BAR, 1.2),
    ('VSERVO', 40.0, BAR, W - BUS_X, BAR, 1.2),
    # 5 V to the feedback divider: R18 down to C11/C12 on the bottom layer
    ('VSERVO', 17.85, 12.2, 18.2, 13.4, 0.4), ('VSERVO', 18.2, 13.4, 18.2, 21.8, 0.4, 'B'),
    # 5 V to the 3.3 V regulator under the Super Mini: from the right servo bus, between two LEDs and two header pins
    ('VSERVO', W - BUS_X, 8.2, 70.8, 8.2, 0.6), ('VSERVO', 70.8, 8.2, 67.35, 8.2, 0.4), ('VSERVO', 67.35, 7.25, 67.35, 8.2, 0.4),
    ('VSERVO', 67.35, 8.2, 67.35, 9.15, 0.4), ('VSERVO', 67.35, 9.15, 67.35, 11.2, 0.4),
    ('VSERVO', 67.35, 7.25, 66.1, 7.25, 0.4), ('VSERVO', 67.35, 9.15, 66.1, 9.15, 0.4),
    # 5 V to the ring: bottom layer, from the bar between LED5 and LED6 to the ring's 5 V circle; C15 on the way
    ('VSERVO', 40.0, 30.4, 40.0, BAR, 1.6, 'B'), ('VSERVO', 40.0, BAR, 40.0, RING[1] + 12.8, 1.6, 'B'),
    ('VSERVO', 40.0, RING[1] + 12.8, 40.0, RING[1] + 5.2, 1.6, 'B'), ('VSERVO', 40.0, RING[1] + 12.8, 38.34, RING[1] + 12.8, 0.8, 'B'),
]
LOCKED_VIAS = [('VSERVO', x, y) for x in (39.3, 40.0, 40.7) for y in (BAR, 30.4)]
LOCKED_VIAS += [('VSERVO', 18.2, 13.4), ('VSERVO', 18.2, 21.8)]
LOCKED_VIAS += [('VBAT', x, y) for x in (25.1, 26.3) for y in (12.6, 13.6)]
cx, cy, first = RING
LOCKED_VIAS += [('VSERVO', *neo_ring.at(cx, cy, 90.0, neo_ring.R_5V, t)) for t in (-0.7, 0.0, 0.7)]
_t, _v = neo_ring.copper(cx, cy, first)
LOCKED_TRACKS += _t; LOCKED_VIAS += _v
# servo columns: a 5 V bus between the headers and the LEDs, with each header's V+ pin, each LED's VDD pad, and a via to
# the LED's capacitor on the back
for x, s, e in ((0, 1, 1), (W, -1, -1)):
    LOCKED_TRACKS.append(('VSERVO', x + s * BUS_X, SERVO_Y[0], x + s * BUS_X, BAR, 1.25))
    for y in SERVO_Y:
        LOCKED_TRACKS += [('VSERVO', x + s * HDR_X, y, x + s * BUS_X, y, 1.4),
                          ('VSERVO', x + s * BUS_X, y + e * 2.45, x + s * (LED_X - 1.65), y + e * 2.45, 0.8),
                          ('VSERVO', x + s * BUS_X, y, x + s * (LED_X - 1.04), y, 0.5, 'B')]
        LOCKED_VIAS += [('VSERVO', x + s * BUS_X, y)]
# GND vias: at the TPS565208's GND pin, its input and output capacitors, on both sides of the battery + track (the top
# layer carries the ground across it), beside the electrolytics' - pads, and left of the cut-out for the battery return
GND_VIAS = [(10.95, 14.4), (10.95, 15.7), (16.3, 18.0), (16.3, 19.2), (18.0, 26.5),
            (25.2, 16.9), (26.3, 16.9), (25.2, 18.3), (26.3, 18.3), (25.2, 19.7), (26.3, 19.7),
            (27.0, 33.0), (28.2, 33.0), (27.0, 34.6), (28.2, 34.6)]
# hand soldering: thermal spokes on the GND pads of the NeoPixels, their capacitors and the small logic parts (the buck's
# parts keep solid copper)
SPOKE_REFS = ['C4', 'C5', 'C6', 'C7', 'C8', 'C15', 'D2', 'R3', 'R17'] + [f'LED{n}' for n in range(1, 15)]
SPOKE_REFS += [f'C{20 + n}' for n in range(1, 15)]
# no GND pour here (layer, x0, y0, x1, y1): the strips between the 5 V buses and the board edges would be cut-off islands;
# the servo GND pins join the bottom layer's pour
NO_POUR = [('F', 0.0, 0.0, 2.6, 28.0), ('F', W - 2.6, 0.0, W, 28.0)]
