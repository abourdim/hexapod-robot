import pcbnew
R = pcbnew.GR_TEXT_H_ALIGN_RIGHT
SILK = []
for i, y in enumerate((33, 41, 49)):
    SILK += [('-', 2.7, y - 2.5, 0.9), ('+', 5.24, y - 2.5, 0.9), ('S', 7.78, y - 2.5, 0.9), (f'S{i+1}', 10.0, y - 2.5, 0.9, {'bold': True}),
             ('-', 81.3, y - 2.5, 0.9), ('+', 78.76, y - 2.5, 0.9), ('S', 76.22, y - 2.5, 0.9), (f'S{i+4}', 74.0, y - 2.5, 0.9, {'bold': True})]
SILK += [
    ('LEFT LEGS', 5.5, 28.2, 0.8), ('RIGHT LEGS', 78.5, 28.2, 0.8),
    ('PWR', 19.5, 8.0, 0.7),
    ('AUX 1:3V3 GND SDA SCL IO2', 83.4, 10.6, 0.7, {'just': R}),
    ('2S LiPo 6.0-8.4V', 40.0, 57.2, 0.9),
    ('HEXAPOD-6 CTRL', 61.0, 70.0, 1.2, {'bold': True}),
    ('ESP32-C3 Super Mini  rev B  2026-12', 61.0, 72.2, 0.8),
]
