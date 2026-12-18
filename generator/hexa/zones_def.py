# High-current copper on F.Cu (board-relative mm). prep_route.py hatches each polygon with locked tracks before routing
# (so the polygons must keep clear of every other net's pads); post_route.py adds the zones themselves.
POWER_ZONES = [
    # rail A: header V+ bus (x=5.24) + L1 output + C7/C8 (their GND pads stay outside) + bulk C9
    ('VSERVO_A', [(3.9, 30.6), (6.6, 30.6), (6.6, 50.4), (26.0, 50.4), (26.0, 57.4), (11.6, 57.4), (11.6, 62.2),
                  (3.9, 62.2)]),
    # rail B: L2 output, a strip above R22 to the header V+ bus (x=78.76), and down to bulk C16
    ('VSERVO_B', [(56.6, 29.8), (80.1, 29.8), (80.1, 53.8), (70.6, 53.8), (70.6, 60.2), (65.4, 60.2), (65.4, 51.2),
                  (77.6, 51.2), (77.6, 31.9), (64.0, 31.9), (64.0, 34.4), (56.6, 34.4)]),
    # battery input: XT30 + to Q1 drains
    ('/VBAT_IN', [(43.2, 48.6), (47.4, 48.6), (47.4, 64.4), (43.2, 64.4)]),
    # protected battery, one piece: Q1 sources, D2, C1 (down the left), buck A input caps (C3/C4/C5) and, along a
    # strip under D2, buck B input caps (C10/C11/C12)
    ('VBAT', [(25.9, 39.0), (32.4, 39.0), (32.4, 43.4), (35.0, 43.4), (35.0, 45.6), (52.1, 45.6), (52.1, 41.55),
              (58.1, 41.55), (58.1, 45.0), (53.6, 45.0), (53.6, 47.5), (40.8, 47.5), (40.8, 52.4), (34.6, 52.4),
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
