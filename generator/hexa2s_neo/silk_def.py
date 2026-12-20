import pcbnew
from placement import W, SERVO_Y
R = pcbnew.GR_TEXT_H_ALIGN_RIGHT
SILK = []
for i, y in enumerate(SERVO_Y):
    for x, s, n in ((0, 1, i + 1), (W, -1, i + 4)):
        SILK += [('-', x + s * 2.7, y - 2.3, 0.8), ('+', x + s * 5.24, y - 2.3, 0.8), ('S', x + s * 7.78, y - 2.3, 0.8),
                 (f'S{n}', x + s * 5.24, y + 2.6, 0.9, {'bold': True})]
SILK += [
    ('LEFT LEGS', 5.5, 28.6, 0.8), ('RIGHT LEGS', 78.5, 28.6, 0.8),
    ('PWR', 77.0, 3.5, 0.7, {'just': pcbnew.GR_TEXT_H_ALIGN_LEFT}),
    ('AUX 1:3V3 GND SDA SCL', 83.4, 10.6, 0.7, {'just': R}),
    ('ON', 10.5, 5.6, 0.7), ('OFF', 6.5, 5.6, 0.7),
    ('+', 17.8, 8.1, 0.8), ('-', 15.26, 8.1, 0.8), ('+', 27.9, 8.6, 0.8), ('-', 21.2, 8.6, 0.8),
    ('2S PACK 6-8.4V', 14.6, 10.2, 0.7), ('OR 2 CELLS, NOT BOTH', 14.6, 11.5, 0.7),
    ('HEXAPOD-6 CTRL 2S NEO', 42.0, 70.5, 1.2, {'bold': True}),
    ('ESP32-C3 Super Mini  rev A  2026-12', 42.0, 72.7, 0.8),
    ('2 x 18650 in series, no charging: charge the cells outside', 42.0, 116.0, 1.0, {'back': True}),
]
REFS_BOTH_SIDES = True
HIDE_REFS = [f'J{n}' for n in range(2, 8)]        # servo headers: S1..S6 printed
