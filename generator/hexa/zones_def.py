# High-current copper on F.Cu (board-relative mm). Zone fill clears around other nets automatically.
POWER_ZONES = [
    # rail A: header V+ bus (x=5.24) + L1 output + C7/C8 + bulk C9
    ('VSERVO_A', [(3.9, 30.6), (6.6, 30.6), (6.6, 50.6), (26.6, 50.6), (26.6, 59.6), (11.4, 59.6), (11.4, 62.2), (3.9, 62.2)]),
    # rail B: L2 output + C14/C15 bar, header V+ bus (x=78.76), link down to bulk C16
    ('VSERVO_B', [(56.6, 29.8), (80.1, 29.8), (80.1, 34.4), (56.6, 34.4)]),
    ('VSERVO_B', [(77.6, 29.8), (79.9, 29.8), (79.9, 53.8), (70.6, 53.8), (70.6, 60.2), (65.4, 60.2), (65.4, 51.2), (77.6, 51.2)]),
    # battery input: XT30 + to Q1 drains
    ('/VBAT_IN', [(43.2, 48.6), (47.4, 48.6), (47.4, 64.4), (43.2, 64.4)]),
    # protected battery, left branch: Q1 sources -> C1, C3/C4/C5, U1 VIN, D2
    ('VBAT', [(25.2, 40.4), (27.3, 40.4), (27.3, 44.0), (41.0, 44.0), (41.0, 52.8), (34.6, 52.8), (34.6, 67.8),
              (28.6, 67.8), (28.6, 48.0), (25.2, 48.0)]),
    # right branch: over the top of Q1 to C10/C11/C12 and U2 VIN
    ('VBAT', [(38.0, 44.0), (50.4, 44.0), (50.4, 40.4), (55.2, 40.4), (55.2, 42.2), (59.6, 42.2), (59.6, 44.2),
              (50.4, 44.2), (50.4, 47.0), (38.0, 47.0)]),
]
