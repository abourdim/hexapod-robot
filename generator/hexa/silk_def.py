import pcbnew
R = pcbnew.GR_TEXT_H_ALIGN_RIGHT
SILK = []
for i, y in enumerate((33, 41, 49)):
    SILK += [('-', 2.7, y - 2.5, 0.9), ('+', 5.24, y - 2.5, 0.9), ('S', 7.78, y - 2.5, 0.9), (f'S{i+1}', 10.0, y - 2.5, 0.9, {'bold': True}),
             ('-', 81.3, y - 2.5, 0.9), ('+', 78.76, y - 2.5, 0.9), ('S', 76.22, y - 2.5, 0.9), (f'S{i+4}', 74.0, y - 2.5, 0.9, {'bold': True})]
SILK += [
    ('LEFT LEGS', 5.5, 28.2, 0.8), ('RIGHT LEGS', 78.5, 28.2, 0.8),
    ('PWR', 77.0, 3.5, 0.7, {'just': pcbnew.GR_TEXT_H_ALIGN_LEFT}),
    ('CHARGE', 64.0, 10.6, 0.7), ('CHARGE', 41.2, 72.5, 0.6, {'just': pcbnew.GR_TEXT_H_ALIGN_LEFT}),
    ('AUX 1:3V3 GND SDA SCL', 83.4, 10.6, 0.7, {'just': R}),
    ('18650', 20.3, 20.4, 0.7),
    ('+', 17.8, 8.1, 0.8), ('-', 15.26, 8.1, 0.8), ('+', 27.9, 8.6, 0.8), ('-', 21.2, 8.6, 0.8),
    ('ON', 10.5, 5.6, 0.7), ('OFF', 6.5, 5.6, 0.7),
    ('HEXAPOD-6 CTRL', 61.0, 70.0, 1.2, {'bold': True}),
    ('ESP32-C3 Super Mini  rev B  2026-12', 61.0, 72.2, 0.8),
]
