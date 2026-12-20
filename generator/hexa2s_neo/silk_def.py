from placement import MX, W, SERVO_Y
SILK = []
legs = ['FL', 'ML', 'RL', 'FR', 'MR', 'RR']
for i, y in enumerate(SERVO_Y):
    for x, s, n in ((0, 1, i), (W, -1, i + 3)):
        SILK += [('-', x + s * 3.25, y - 2.7, 0.6), (f'S{n+1}', x + s * 4.55, y - 2.9, 0.75)]
        SILK += [(c, x + s * 3.5, y + dy, 1.0, {'back': True}) for c, dy in (('-', -2.54), ('+', 0), ('S', 2.54))]
        SILK += [(f'S{n+1} {legs[n]}', x + s * 6.85, y, 0.8, {'back': True})]
SILK += [
    ('ON', 30.2, 5.4, 0.6), ('OFF', 26.2, 5.4, 0.6),
    ('+', 14.2, 7.9, 0.8), ('-', 11.66, 7.9, 0.8), ('+', 20.8, 9.0, 0.8), ('-', 18.8, 8.7, 0.8),
    ('3V3 GND SDA SCL', 63.0, 23.6, 0.6),
    ('2S PACK 6-8.4V OR 2 CELLS, NOT BOTH', 48.0, 35.3, 0.9, {'back': True}),
    ('HEXAPOD-6 CTRL 2S NEO  rev C', 40.5, 48.4, 1.0, {'bold': True, 'back': True}),
    ('2 x 18650 in series, no charging: charge the cells outside', 40.5, 50.1, 0.9, {'back': True}),
    ('Capacitor beside each LED: 100 nF', 40.5, 51.6, 0.8, {'back': True}),
]
# names the automatic placement has no room for
BY_HAND = [('C1', 27.85, 14.9, 90), ('C3', 27.85, 19.3, 90), ('C12', 18.65, 26.4, 0), ('R18', 19.7, 12.0, 90), ('J10', 23.9, 7.2, 90), ('Q1', 31.8, 26.3, 0)]
SILK += [(r, x, y, 0.6, {'rot': a}) for r, x, y, a in BY_HAND]
REFS_BOTH_SIDES = True
# no printed name: servo headers (S1..S6 printed), the LEDs (all the same part) and their capacitors (all 100 nF)
HIDE_REFS = [f'J{n}' for n in range(2, 8)] + [f'LED{n}' for n in range(1, 15)] + [f'C{n}' for n in range(21, 35)] + [b[0] for b in BY_HAND]
