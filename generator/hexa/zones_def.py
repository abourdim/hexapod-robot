# High-current copper on F.Cu (board-relative mm). prep_route.py hatches each polygon with locked tracks before routing
# (so the polygons must keep clear of every other net's pads); post_route.py adds the zones themselves.
POWER_ZONES = [
    # rail A: header V+ bus (x=5.24) + L1 output + C7/C8 (their GND pads stay outside) + bulk C9
    ('VSERVO_A', [(3.9, 30.6), (6.6, 30.6), (6.6, 50.4), (26.0, 50.4), (26.0, 57.4), (11.6, 57.4), (11.6, 62.2),
                  (3.9, 62.2)]),
    # rail B: L2 output, a strip above R22 to the header V+ bus (x=78.76), and down to bulk C16
    ('VSERVO_B', [(56.6, 29.8), (80.1, 29.8), (80.1, 53.8), (70.6, 53.8), (70.6, 60.2), (65.4, 60.2), (65.4, 51.2),
                  (77.6, 51.2), (77.6, 31.9), (64.0, 31.9), (64.0, 34.4), (56.6, 34.4)]),
    # battery input (top edge): JST pin 1 down to Q1's drains (pins 5-8, top row); the terminal joins on the bottom layer
    ('/VBAT_IN', [(23.9, 6.0), (26.9, 6.0), (26.9, 10.95), (22.4, 10.95), (22.4, 9.6), (23.9, 9.6)]),
    # joined sources: Q1 bottom row (pins 1-3) to Q3 top row (pins 1-3); both gates (pin 4) stay outside
    ('/VBAT_S', [(22.2, 15.0), (25.85, 15.0), (25.85, 16.6), (27.0, 16.6), (27.0, 18.2), (23.35, 18.2), (23.35, 16.75),
                 (22.2, 16.75)]),
    # switched battery from Q3's drains (bottom row), a strip down beside R4/R5 overlapping the buck A input copper
    ('VBAT', [(22.2, 21.7), (32.4, 21.7), (32.4, 42.4), (30.8, 42.4), (30.8, 39.2), (29.8, 39.2), (29.8, 24.6),
              (22.2, 24.6)]),
    # switched battery: buck A input caps (C3/C4/C5), D2, C1 (down the left) and, along a strip under D2, buck B
    # input caps (C10/C11/C12)
    ('VBAT', [(25.9, 39.0), (32.4, 39.0), (32.4, 43.4), (35.0, 43.4), (35.0, 45.6), (52.1, 45.6), (52.1, 41.55),
              (58.1, 41.55), (58.1, 45.0), (53.6, 45.0), (53.6, 47.5), (34.6, 47.5),
              (34.6, 67.8), (28.6, 67.8), (28.6, 47.0), (30.8, 47.0), (30.8, 42.45), (25.9, 42.45)]),
]
# Short locked tracks: (net, x0, y0, x1, y1, width[, layer]), layer F (default) or B
LOCKED_TRACKS = [
    # buck A: VIN pin to the input-cap copper; SW pin to L1 (narrow between the pins, then wide); boot cap C6
    ('VBAT', 24.95, 41.14, 26.2, 41.14, 0.6),
    ('Net-(U1-SW)', 24.0, 41.14, 24.0, 42.3, 0.6), ('Net-(U1-SW)', 24.0, 42.3, 24.0, 46.0, 1.2),
    ('Net-(U1-SW)', 24.0, 43.28, 20.5, 43.28, 0.5),
    ('Net-(U1-VBST)', 23.05, 38.86, 21.2, 38.86, 0.3), ('Net-(U1-VBST)', 21.2, 38.86, 20.5, 39.56, 0.3),
    ('Net-(U1-VBST)', 20.5, 39.56, 20.5, 41.72, 0.3),
    # buck B, mirrored
    ('VBAT', 59.05, 42.86, 57.8, 42.86, 0.6),
    ('Net-(U2-SW)', 60.0, 42.86, 60.0, 41.7, 0.6), ('Net-(U2-SW)', 60.0, 41.7, 60.0, 38.0, 1.2),
    ('Net-(U2-SW)', 60.0, 40.72, 63.5, 40.72, 0.5),
    ('Net-(U2-VBST)', 60.95, 45.14, 62.8, 45.14, 0.3), ('Net-(U2-VBST)', 62.8, 45.14, 63.5, 44.44, 0.3),
    ('Net-(U2-VBST)', 63.5, 44.44, 63.5, 42.28, 0.3),
]
# GND vias placed before routing: two at each buck's GND pin, between its input caps, and at the 100 nF cap
GND_VIAS = [(22.1, 40.2), (22.1, 41.5), (28.25, 44.37), (28.25, 45.6), (27.95, 38.2),
            (61.9, 43.8), (61.9, 42.5), (55.75, 39.63), (55.75, 38.4), (56.05, 45.8)]
# other locked vias: (net, x, y)
LOCKED_VIAS = []
# battery +: terminal pin 1 to JST pin 1 on the bottom layer (both through-hole), above the JST's pin 2
LOCKED_TRACKS += [('/VBAT_IN', 17.8, 3.65, 19.0, 4.85, 1.0, 'B'), ('/VBAT_IN', 19.0, 4.85, 23.75, 4.85, 1.0, 'B'),
                  ('/VBAT_IN', 23.75, 4.85, 24.6, 5.7, 1.0, 'B'), ('/VBAT_IN', 24.6, 5.7, 24.6, 6.8, 1.0, 'B')]
# battery minus pins (3-4 A): solid to the GND pours instead of thermal spokes
SOLID_PADS = ['J1.2', 'J12.2']
