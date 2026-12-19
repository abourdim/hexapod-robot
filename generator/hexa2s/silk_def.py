import pcbnew
R = pcbnew.GR_TEXT_H_ALIGN_RIGHT
SILK = []
for i, y in enumerate((33, 41, 49)):
    SILK += [('-', 2.7, y - 2.5, 0.9), ('+', 5.24, y - 2.5, 0.9), ('S', 7.78, y - 2.5, 0.9), (f'S{i+1}', 10.0, y - 2.5, 0.9, {'bold': True}),
             ('-', 81.3, y - 2.5, 0.9), ('+', 78.76, y - 2.5, 0.9), ('S', 76.22, y - 2.5, 0.9), (f'S{i+4}', 74.0, y - 2.5, 0.9, {'bold': True})]
SILK += [
    ('LEFT LEGS', 5.5, 28.2, 0.8), ('RIGHT LEGS', 78.5, 28.2, 0.8),
    ('PWR', 77.0, 3.5, 0.7, {'just': pcbnew.GR_TEXT_H_ALIGN_LEFT}),
    ('AUX 1:3V3 GND SDA SCL', 83.4, 10.6, 0.7, {'just': R}),
    ('ON', 10.5, 5.6, 0.7), ('OFF', 6.5, 5.6, 0.7),
    ('HEXAPOD-6 CTRL 2S', 25.0, 70.0, 1.2, {'bold': True}),
    ('ESP32-C3 Super Mini  rev A  2026-12', 25.0, 72.2, 0.8),
    ('2 x 18650 in series, no charging: charge the cells outside', 42.0, 116.0, 1.0, {'back': True}),
]
