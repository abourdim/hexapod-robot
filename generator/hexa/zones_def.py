# High-current copper on F.Cu (board-relative mm). prep_route.py hands these to the router as planes (other nets
# keep out, own pads connect through them); post_route.py adds them as zones after routing.
# The battery input and IP5306 copper is the quadruped's (the IP5306 part moved by +17, -4.5 mm).
POWER_ZONES = [
    # battery input (top edge): JST pin 1 down to Q1's drains (pins 5-8, top row); the terminal joins on the bottom layer
    ('BAT_IN', [(23.9, 6.0), (26.9, 6.0), (26.9, 10.95), (22.4, 10.95), (22.4, 9.6), (23.9, 9.6)]),
    # battery after reverse protection: Q1 sources (bottom row) to the VBAT trunk via
    ('VBAT', [(22.2, 15.4), (25.65, 15.4), (25.65, 17.6), (22.2, 17.6)]),
    # VBAT at the IP5306 inductor: L1 pad 1, C6/C5 (their GND pads stay out) and the VBAT trunk via
    ('VBAT', [(27.4, 36.7), (33.3, 36.7), (33.3, 46.2), (28.1, 46.2), (28.1, 44.75), (30.3, 44.75), (30.3, 41.9),
              (27.4, 41.9)]),
    # IP5306 5 V output: VOUT pin 8 down to the C8-C10 row and left to Q3's source
    ('VBOOST', [(37.6, 43.4), (40.6, 43.4), (40.6, 45.4), (45.8, 45.4), (45.8, 47.45), (35.75, 47.45), (35.75, 46.4),
                (37.6, 46.4)]),
    # servo rail, one piece: Q3's drain down into a bar across the board (above H4) and a strip up each column of
    # header V+ pins; C12/C13 sit on the bar, and a tab down reaches the + pad of the bulk cap C14 below it
    ('VSERVO', [(3.9, 30.6), (6.6, 30.6), (6.6, 52.1), (33.3, 52.1), (33.3, 47.65), (35.45, 47.65), (35.45, 52.1),
                (77.6, 52.1), (77.6, 30.6), (80.1, 30.6), (80.1, 54.7), (67.6, 54.7), (67.6, 59.8),
                (64.4, 59.8), (64.4, 54.7), (3.9, 54.7)]),
]

# Short locked tracks placed before routing: (net, x0, y0, x1, y1, width[, layer]), layer F (default) or B
LOCKED_TRACKS = [
    # IP5306 SW (pin 7) straight left to L1 pad 2, between the BAT and VOUT pins
    ('Net-(U1-SW)', 39.52, 42.64, 36.35, 42.64, 0.8),
    # IP5306 BAT (pin 6, 0.6 mm as on the power board) out left, up and over to L1 pad 1 (VBAT)
    ('VBAT', 39.52, 41.36, 38.0, 41.36, 0.6), ('VBAT', 38.0, 41.36, 38.0, 38.3, 0.6),
    ('VBAT', 38.0, 38.3, 31.65, 38.3, 0.6), ('VBAT', 31.65, 38.3, 31.65, 39.4, 0.6),
    # VBAT trunk on the bottom layer, 1.5 mm: from Q1's sources (via at the top left) straight down, then right to the
    # via in the VBAT copper at L1; the battery bulk cap C1 taps onto it on the top layer
    ('VBAT', 23.4, 17.0, 23.4, 26.5, 1.5, 'B'), ('VBAT', 23.4, 26.5, 23.4, 34.0, 1.5, 'B'),
    ('VBAT', 23.4, 34.0, 26.7, 37.3, 1.5, 'B'),
    ('VBAT', 26.7, 37.3, 30.0, 37.3, 1.5, 'B'),
    ('VBAT', 21.2, 26.5, 23.4, 26.5, 1.0),
]
LOCKED_TRACKS += [
    # battery +: terminal pin 1 to JST pin 1 on the bottom layer (both through-hole), above the JST's pin 2
    ('BAT_IN', 17.8, 3.65, 19.0, 4.85, 1.0, 'B'), ('BAT_IN', 19.0, 4.85, 23.75, 4.85, 1.0, 'B'),
    ('BAT_IN', 23.75, 4.85, 24.6, 5.7, 1.0, 'B'), ('BAT_IN', 24.6, 5.7, 24.6, 6.8, 1.0, 'B'),
    # battery -: both connectors' pin 2 to the 8205A S1 pins (2, 3), coming in from the right between G1 and D
    ('BAT_N', 22.6, 6.8, 21.0, 8.4, 0.8), ('BAT_N', 21.0, 8.4, 19.3, 8.4, 0.8),
    ('BAT_N', 15.26, 3.65, 15.26, 6.4, 0.8), ('BAT_N', 15.26, 6.4, 17.26, 8.4, 0.8), ('BAT_N', 17.26, 8.4, 19.3, 8.4, 0.8),
    ('BAT_N', 19.3, 8.4, 19.3, 11.3, 0.8), ('BAT_N', 19.3, 11.3, 17.46, 11.3, 0.6),
]
# other locked vias: (net, x, y)
# 18650 holder BT1 (bottom strip) to the battery inputs, both on the bottom layer up the free column left of the
# VBAT trunk (the servo-rail bar crosses the board on the top layer).
LOCKED_TRACKS += [
    # +: pad 1 (left) up and right under the holder (3 mm), up the column (2 mm) into the terminal's pin 1
    ('BAT_IN', 5.55, 88.2, 5.55, 80.0, 3.0, 'B'), ('BAT_IN', 5.55, 80.0, 17.3, 80.0, 3.0, 'B'),
    ('BAT_IN', 17.3, 80.0, 17.3, 6.0, 2.0, 'B'), ('BAT_IN', 17.3, 6.0, 17.8, 5.5, 1.4, 'B'),
    ('BAT_IN', 17.8, 5.5, 17.8, 3.65, 1.4, 'B'),
    # -: pad 2 (right) down and left under the holder, below its centre hole (4 mm), up the column (2.4 mm) and
    # into J1 pin 2
    ('BAT_N', 78.45, 88.2, 78.45, 94.5, 3.0, 'B'), ('BAT_N', 78.45, 94.5, 20.4, 94.5, 4.0, 'B'),
    ('BAT_N', 20.4, 94.5, 20.4, 11.6, 2.4, 'B'), ('BAT_N', 20.4, 11.6, 22.6, 9.4, 1.2, 'B'),
    ('BAT_N', 22.6, 9.4, 22.6, 6.8, 1.2, 'B'),
]
LOCKED_VIAS = [('VBAT', 23.4, 17.0), ('VBAT', 30.0, 37.3), ('VBAT', 23.4, 26.5)]
# GND vias placed before routing: between the VBOOST caps' GND pads, beside C6/C5, and at the 8205A
GND_VIAS = [(40.65, 50.9), (43.15, 50.9), (27.0, 43.5), (29.0, 48.8), (9.9, 11.3), (9.9, 10.0)]
