from placement import W, SERVO_Y, BT1_Y
SILK = []
legs = ['FL', 'ML', 'RL', 'FR', 'MR', 'RR']
for i, y in enumerate(SERVO_Y):
    for x, s, n in ((0, 1, i), (W, -1, i + 3)):
        SILK += [(c, x + s * 3.3, y + dy, 0.7) for c, dy in (('-', -2.54), ('S', 2.54))]
        SILK += [(f'S{n+1} {legs[n]}' if s > 0 else f'{legs[n]} S{n+1}', x + s * 6.7, y + 3.85, 0.7)]
        SILK += [(c, x + s * 3.5, y + dy, 1.0, {'back': True}) for c, dy in (('-', -2.54), ('+', 0), ('S', 2.54))]
SILK += [
    ('ON', 29.7, 5.4, 0.6), ('OFF', 25.7, 5.4, 0.6),
    ('+', 13.7, 7.9, 0.8), ('-', 11.16, 7.9, 0.8), ('+', 20.3, 9.0, 0.8), ('-', 18.3, 8.7, 0.8),
    ('R18', 19.2, 12.0, 0.6, {'rot': 90}), ('C6', 57.0, 3.5, 0.7),
    ('3V3 GND SDA SCL', 66.3, 23.6, 0.6),
    ('2S PACK 6-8.4V OR 2 CELLS, NOT BOTH', 46.0, 35.3, 0.9, {'back': True}),
    ('HEXAPOD-6 CTRL 2S NEO  rev B', 40.0, 48.4, 1.0, {'bold': True, 'back': True}),
    ('2 x 18650 in series, no charging: charge the cells outside', 40.0, 50.4, 0.9, {'back': True}),
]
REFS_BOTH_SIDES = True
HIDE_REFS = [f'J{n}' for n in range(2, 8)] + [f'LED{n}' for n in range(9, 15)] + ['R18', 'C6']       # servo headers and their LEDs: S1..S6 printed
