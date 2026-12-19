# High-current copper on F.Cu, board-relative mm: the quadruped_controller_2s copper moved by (+17, +4) mm.
POWER_ZONES = [
    ('VBAT', [(35.2, 37.9), (39.3, 37.9), (39.3, 42.9), (47.4, 42.9), (47.4, 46.75), (49.5, 46.75), (49.5, 48.4),
              (44.3, 48.4), (44.3, 44.5), (35.2, 44.5)]),
    ('/LM_SW', [(36.4, 48.6), (49.4, 48.6), (49.4, 50.0), (43.3, 50.0), (43.3, 53.0), (36.4, 53.0)]),
    # 5 V servo rail: L1 pad 2 down into a bar across the board, a strip up each column of header V+ pins (the right
    # one steps left round H4), and tabs
    # down to the + pads of C3 and C11
    ('VSERVO', [(3.9, 31.6), (6.6, 31.6), (6.6, 60.6), (26.9, 60.6), (26.9, 48.3), (30.0, 48.3), (30.0, 60.6),
                (74.0, 60.6), (74.0, 53.0), (77.6, 53.0), (77.6, 31.6), (80.1, 31.6), (80.1, 55.0), (76.6, 55.0),
                (76.6, 63.2), (65.2, 63.2), (65.2, 67.6), (61.4, 67.6),
                (61.4, 63.2), (46.2, 63.2), (46.2, 67.6), (42.4, 67.6), (42.4, 63.2), (3.9, 63.2)]),
]
LOCKED_TRACKS = [
    # battery +: BT1 pad 1 up and right on the bottom layer, up a free column and right to two vias into VBAT
    ('VBAT', 5.55, 88.2, 5.55, 80.0, 2.5, 'B'), ('VBAT', 5.55, 80.0, 17.0, 80.0, 2.0, 'B'),
    ('VBAT', 17.0, 80.0, 17.0, 43.7, 2.0, 'B'), ('VBAT', 17.0, 43.7, 36.2, 43.7, 2.0, 'B'),
    ('VBAT', 36.2, 43.7, 38.2, 43.7, 2.0, 'B'),
    # middle of the pack: BT1 - to BT2 + at the right-hand end
    ('BAT_M', 78.45, 88.2, 78.45, 110.6, 3.0),
    # LM2596 feedback (pin 4) to the 5 V bar
    ('VSERVO', 45.5, 52.7, 44.0, 52.7, 0.5), ('VSERVO', 44.0, 52.7, 44.0, 61.9, 0.5, 'B'),
]
LOCKED_VIAS = [('VBAT', 36.2, 43.7), ('VBAT', 38.2, 43.7), ('VSERVO', 44.0, 52.7), ('VSERVO', 44.0, 61.9)]
GND_VIAS = [(53.0, 48.0), (53.0, 54.0), (59.0, 48.0), (59.0, 54.0), (56.0, 51.0), (41.9, 59.0),
            (31.8, 41.6), (52.6, 66.6), (71.6, 66.6)]
