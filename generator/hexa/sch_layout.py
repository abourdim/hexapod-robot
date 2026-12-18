# Schematic layout for gen_sch_blocks.py: parts in framed functional blocks (A3, mm).
POWER = {'GND': 'power:GND', '+3V3': 'power:+3V3', 'VBUS': 'power:VBUS',
         'VBAT': 'power:VCC', 'VSERVO_A': 'power:VCC', 'VSERVO_B': 'power:VCC'}

BLOCKS = [
    ('Battery input, reverse protection, on/off, sense', 15.24, 20.32, 91.44, 119.38),
    ('Servo rails A and B: 2x 5.9 V buck (TPS565208)', 96.52, 20.32, 251.46, 119.38),
    ('Servo outputs (1-3 on rail A, 4-6 on rail B)', 256.54, 20.32, 406.4, 119.38),
    ('3.3 V logic: USB/battery OR-ing + buck (AP63200)', 15.24, 124.46, 147.32, 170.18),
    ('Mounting holes, power flags', 15.24, 175.26, 147.32, 236.22),
    ('ESP32-C3 Super Mini, power LED, AUX I2C header', 152.4, 124.46, 276.86, 236.22),
]

PLACE = {
    'J1': (25.4, 45.72, 180), 'J12': (25.4, 60.96, 180),
    'Q1': (45.72, 33.02, 90), 'Q3': (71.12, 33.02, 90), 'R1': (58.42, 50.8, 0), 'SW1': (71.12, 66.04, 0),
    'C1': (83.82, 53.34, 0),
    'R2': (40.64, 88.9, 0), 'R3': (40.64, 101.6, 0), 'C2': (50.8, 99.06, 0),
    'R8': (124.46, 67.31, 0),
    # 3.3 V
    'D1': (35.56, 139.7, 180), 'D2': (35.56, 149.86, 180), 'U3': (78.74, 144.78, 0), 'C17': (55.88, 154.94, 0),
    'L3': (129.54, 142.24, 90), 'C18': (99.06, 144.78, 90), 'R25': (110.49, 147.32, 270), 'C25': (110.49, 154.94, 270),
    'R26': (99.06, 158.75, 0), 'C19': (124.46, 160.02, 0), 'C20': (134.62, 160.02, 0),
    'H1': (27.94, 190.5, 0), 'H2': (40.64, 190.5, 0), 'H3': (53.34, 190.5, 0), 'H4': (66.04, 190.5, 0),
    # MCU
    'U4': (205.74, 172.72, 0), 'J9': (264.16, 177.8, 0),
    'C22': (165.1, 147.32, 0), 'C23': (177.8, 147.32, 0),
    'R17': (238.76, 160.02, 0), 'R18': (248.92, 160.02, 0), 'R16': (170.18, 205.74, 90),
    'R15': (170.18, 220.98, 90), 'D4': (181.61, 220.98, 180),
}
for n, y0, U, cin, cb, cbst, L, rt, rb, co, cbulk in (
        ('A', 48.26, 'U1', ('C3', 'C4'), 'C5', 'C6', 'L1', 'R4', 'R5', ('C7', 'C8'), 'C9'),
        ('B', 99.06, 'U2', ('C10', 'C11'), 'C12', 'C13', 'L2', 'R6', 'R7', ('C14', 'C15'), 'C16')):
    PLACE.update({U: (147.32, y0, 0), cin[0]: (106.68, round(y0 - 12.7, 2), 0), cin[1]: (119.38, round(y0 - 12.7, 2), 0),
                  cb: (132.08, round(y0 - 12.7, 2), 0), cbst: (167.64, y0, 90), L: (190.5, round(y0 - 2.54, 2), 90),
                  rt: (182.88, round(y0 + 2.54, 2), 270), rb: (175.26, round(y0 + 8.89, 2), 0),
                  co[0]: (210.82, round(y0 - 12.7, 2), 0), co[1]: (223.52, round(y0 - 12.7, 2), 0),
                  cbulk: (236.22, round(y0 - 12.7, 2), 0)})
for i in range(6):
    y = 33.02 + i * 12.7
    PLACE[f'R{19 + i}'] = (300.99, round(y, 2), 90)
    PLACE[f'J{3 + i}'] = (340.36, round(y - 2.54, 2), 0)

FLAGS = {'#FLG01': ('VBAT_IN', 35.56, 53.34, 0), '#FLG04': ('VSYS', 48.26, 134.62, 0),
         '#FLG02': ('VBAT', 25.4, 223.52, 180), '#FLG03': ('GND', 43.18, 215.9, 0),
         '#FLG05': ('+3V3', 60.96, 223.52, 180), '#FLG06': ('VSERVO_A', 78.74, 223.52, 180),
         '#FLG07': ('VSERVO_B', 101.6, 223.52, 180), '#FLG08': ('VBUS', 124.46, 223.52, 180)}
PORTS = {'SERVO_EN': [(111.76, 68.58, 'left')], 'VBAT_SENSE': [(66.04, 95.25, 'right')]}
PIN_LABELS = {'SRV1_PWM': ['U4.9', 'R19.1'], 'SRV2_PWM': ['U4.10', 'R20.1'], 'SRV3_PWM': ['U4.11', 'R21.1'],
              'SRV4_PWM': ['U4.8', 'R22.1'], 'SRV5_PWM': ['U4.7', 'R23.1'], 'SRV6_PWM': ['U4.5', 'R24.1'],
              'IO2': ['U4.6', 'J9.5', 'R16.2'], 'SERVO_EN': ['U4.14'], 'VBAT_SENSE': ['U4.4']}
NOTE_POS = (17.78, 246.38)
# inductors: name and value above, clear of the feedback resistor below
FIELD_POS = {'Q1': {'Reference': (5.08, -6.35, None), 'Value': (-5.08, -6.35, None)},
             'Q3': {'Reference': (5.08, -6.35, None), 'Value': (-5.08, -6.35, None)},
             'SW1': {'Reference': (-7.62, -2.54, None), 'Value': (-7.62, 0.0, None)},
             'L1': {'Reference': (0, -5.08, None), 'Value': (0, -2.54, None)},
             'L2': {'Reference': (0, -5.08, None), 'Value': (0, -2.54, None)}}
# readable names kept on a few wired nets (small local labels)
NET_NAMES = ['VBAT_IN', 'VSYS', 'I2C_SDA', 'I2C_SCL', 'VBAT_S', 'PWR_G']
