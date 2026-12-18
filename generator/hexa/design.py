# Hexapod 6-servo controller: parts, values, footprints, pin->net map, schematic position
R0603 = 'Resistor_SMD:R_0603_1608Metric'
C0603 = 'Capacitor_SMD:C_0603_1608Metric'
C0805 = 'Capacitor_SMD:C_0805_2012Metric'
C1206 = 'Capacitor_SMD:C_1206_3216Metric'
CPE = 'Capacitor_SMD:CP_Elec_8x10.5'
HDR3 = 'Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical'

PARTS = []  # (ref, lib_id, value, footprint, (x,y), {pin: net}, extra_fields)

def P(ref, lib, val, fp, pos, nets, **extra):
    PARTS.append((ref, lib, val, fp, pos, nets, extra))

def R(ref, val, a, b, pos, **e): P(ref, 'Device:R', val, R0603, pos, {'1': a, '2': b}, **e)
def C(ref, val, a, b, pos, fp=C0603, **e): P(ref, 'Device:C', val, fp, pos, {'1': a, '2': b}, **e)
def CP(ref, val, a, b, pos, **e): P(ref, 'Device:C_Polarized', val, CPE, pos, {'1': a, '2': b}, **e)

G = 'GND'
# ---------------- Battery input (2x 18650 in series), reverse protection, on/off switch, sense ----------------
# Same inputs as the pwr_18650_ip5306 board: a JST PH 2.0 lead (J1) or a 2.54 mm screw terminal (J12), pin 1 = +.
# Use one at a time. JST PH is rated 2 A, the terminal 6 A: use the terminal when the servos work hard.
BATJ = {'1': 'VBAT_IN', '2': G}
P('J1', 'Connector_Generic:Conn_01x02', 'JST PH BAT', 'Connector_JST:JST_PH_S2B-PH-K_1x02_P2.00mm_Horizontal',
  (30.48, 45.72), BATJ)
P('J12', 'Connector_Generic:Conn_01x02', 'PHOENIX BAT', 'TerminalBlock_Phoenix:TerminalBlock_Phoenix_MPT-0,5-2-2.54_1x02_P2.54mm_Horizontal',
  (30.48, 60.96), BATJ)
# Two P-FETs back to back, sources joined: Q1 blocks a reversed battery, Q3 switches. SW1 (SK12D07VG4, 0.5 A) only
# pulls the joined gates to GND (ON, COM-1); R1 holds them at the sources (OFF). Gate drive is -6..-8.4 V.
P('Q1', 'Transistor_FET:FDS9435A', 'AO4407A', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm', (50.8, 40.64),
  {'4': 'PWR_G', **{k: 'VBAT_IN' for k in '5678'}, **{k: 'VBAT_S' for k in '123'}})
P('Q3', 'Transistor_FET:FDS9435A', 'AO4407A', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm', (73.66, 40.64),
  {'4': 'PWR_G', **{k: 'VBAT_S' for k in '123'}, **{k: 'VBAT' for k in '5678'}})
R('R1', '100k', 'VBAT_S', 'PWR_G', (60.96, 58.42))
P('SW1', 'BattParts:SK12D07VG4', 'SK12D07VG4', 'BattParts:SK12D07VG4', (68.58, 71.12), {'1': 'PWR_G', '2': None, 'COM': G})
CP('C1', '470uF 16V', 'VBAT', G, (81.28, 50.8))
R('R2', '100k', 'VBAT', 'VBAT_SENSE', (35.56, 88.9))
R('R3', '33k', 'VBAT_SENSE', G, (50.8, 88.9))
C('C2', '100nF', 'VBAT_SENSE', G, (66.04, 88.9))

# ---------------- Servo buck A / B (TPS565208, 5 A, ~5.5 V) ----------------
# Vout = 0.760 V x (1 + 62k/10k) = 5.47 V. Max duty is ~85 % (280 ns min off-time at ~550 kHz), so the rail stays
# in regulation down to about 6.7 V of battery; at the earlier 5.9 V it dropped out below ~7.2 V.
def buck(n, x0, y0, U, cin, cb, cbst, L, rt, rb, co, cbulk):
    P(U, 'Regulator_Switching:TPS565208', 'TPS565208', 'Package_TO_SOT_SMD:SOT-23-6', (x0, y0),
      {'3': 'VBAT', '5': 'SERVO_EN', '1': G, '2': f'SW_{n}', '6': f'BST_{n}', '4': f'FB_{n}'})
    C(cin[0], '10uF 25V', 'VBAT', G, (x0 - 38.1, y0 + 2.54), C1206)
    C(cin[1], '10uF 25V', 'VBAT', G, (x0 - 27.94, y0 + 2.54), C1206)
    C(cb, '100nF', 'VBAT', G, (x0 - 17.78, y0 + 20.32))
    C(cbst, '100nF', f'BST_{n}', f'SW_{n}', (x0 + 25.4, y0 - 12.7))
    P(L, 'Device:L', '4.7uH 6.5A', 'Inductor_SMD:L_Bourns_SRP7028A_7.3x6.6mm', (x0 + 38.1, y0 - 12.7),
      {'1': f'SW_{n}', '2': f'VSERVO_{n}'})
    R(rt, '62k', f'VSERVO_{n}', f'FB_{n}', (x0 + 25.4, y0 + 15.24))
    R(rb, '10k', f'FB_{n}', G, (x0 + 38.1, y0 + 15.24))
    C(co[0], '22uF 16V', f'VSERVO_{n}', G, (x0 + 53.34, y0 + 2.54), C1206)
    C(co[1], '22uF 16V', f'VSERVO_{n}', G, (x0 + 63.5, y0 + 2.54), C1206)
    CP(cbulk, '470uF 16V', f'VSERVO_{n}', G, (x0 + 76.2, y0 + 2.54))

buck('A', 152.4, 45.72, 'U1', ('C3', 'C4'), 'C5', 'C6', 'L1', 'R4', 'R5', ('C7', 'C8'), 'C9')
buck('B', 152.4, 106.68, 'U2', ('C10', 'C11'), 'C12', 'C13', 'L2', 'R6', 'R7', ('C14', 'C15'), 'C16')
R('R8', '100k', 'SERVO_EN', G, (129.54, 160.02))

# ---------------- 3.3 V logic (AP63203, 2 A) with USB/battery OR-ing ----------------
P('D1', 'Device:D_Schottky', 'B5819W', 'Diode_SMD:D_SOD-123', (40.64, 129.54), {'2': 'VBUS', '1': 'VSYS'})
P('D2', 'Device:D_Schottky', 'B5819W', 'Diode_SMD:D_SOD-123', (40.64, 144.78), {'2': 'VBAT', '1': 'VSYS'})
P('U3', 'Regulator_Switching:AP63200WU', 'AP63200WU', 'Package_TO_SOT_SMD:TSOT-23-6', (76.2, 137.16),
  {'3': 'VSYS', '2': 'VSYS', '4': G, '5': 'SW_3V3', '6': 'BST_3V3', '1': 'FB_3V3'})
# AP63200 (adjustable, in stock) replaces the fixed AP63203: Vout = 0.8 V x (1 + 75k/24k) = 3.30 V
R('R25', '75k', '+3V3', 'FB_3V3', (88.9, 177.8))
R('R26', '24k', 'FB_3V3', G, (101.6, 177.8))
C('C25', '100pF', '+3V3', 'FB_3V3', (114.3, 177.8))     # feed-forward, optional per datasheet
C('C17', '10uF 25V', 'VSYS', G, (55.88, 160.02), C1206)
C('C18', '100nF', 'BST_3V3', 'SW_3V3', (101.6, 124.46))
P('L3', 'Device:L', '6.8uH SWPA4030S6R8MT', 'Inductor_SMD:L_Sunlord_SWPA4030S', (88.9, 116.84), {'1': 'SW_3V3', '2': '+3V3'})
C('C19', '22uF 10V', '+3V3', G, (96.52, 160.02), C0805)
C('C20', '22uF 10V', '+3V3', G, (106.68, 160.02), C0805)

# ---------------- ESP32-C3 Super Mini (plug-in, on 2x 1x8 female headers) ----------------
# Its own USB-C programs it; its 5V pin is USB VBUS, OR-ed into the 3.3 V buck so the logic runs from USB alone.
# The 3.3 V buck feeds the Super Mini's 3V3 pin. LED (IO8), BOOT (IO9) and RESET are on the Super Mini.
P('U4', 'RobotParts:ESP32-C3_SuperMini', 'ESP32-C3 Super Mini', 'RobotParts:ESP32-C3_SuperMini_Socket', (365.76, 76.2),
  {'1': 'VBUS', '2': G, '3': '+3V3', '4': 'VBAT_SENSE', '5': 'SRV6_PWM', '6': 'IO2', '7': 'SRV5_PWM', '8': 'SRV4_PWM',
   '9': 'SRV1_PWM', '10': 'SRV2_PWM', '11': 'SRV3_PWM', '12': None, '13': None, '14': 'SERVO_EN',
   '15': 'I2C_SDA', '16': 'I2C_SCL'})
C('C22', '10uF 10V', '+3V3', G, (335.28, 132.08), C0805)
C('C23', '100nF', '+3V3', G, (345.44, 132.08))
R('R15', '1k', '+3V3', 'LED_PWR_A', (345.44, 205.74))
P('D4', 'Device:LED', 'Green', 'LED_SMD:LED_0603_1608Metric', (360.68, 218.44), {'2': 'LED_PWR_A', '1': G})
R('R16', '10k', '+3V3', 'IO2', (393.7, 147.32))
R('R17', '4.7k', '+3V3', 'I2C_SDA', (381.0, 205.74))
R('R18', '4.7k', '+3V3', 'I2C_SCL', (393.7, 205.74))
P('J9', 'Connector_Generic:Conn_01x05', 'AUX I2C', 'Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical',
  (396.24, 116.84), {'1': '+3V3', '2': G, '3': 'I2C_SDA', '4': 'I2C_SCL', '5': 'IO2'})

# ---------------- Servo outputs (1-3 left legs on rail A, 4-6 right legs on rail B) ----------------
for i in range(6):
    n = i + 1
    rail = 'VSERVO_A' if n <= 3 else 'VSERVO_B'
    x = 152.4 + i * 38.1
    R(f'R{18 + n}', '330', f'SRV{n}_PWM', f'SRV{n}_SIG', (x, 175.26))
    P(f'J{2 + n}', 'Connector_Generic:Conn_01x03', f'SERVO{n}', HDR3, (x + 22.86, 175.26),
      {'1': G, '2': rail, '3': f'SRV{n}_SIG'})

# ---------------- Mounting holes ----------------
for i in range(4):
    P(f'H{i + 1}', 'Mechanical:MountingHole', 'M3', 'MountingHole:MountingHole_3.2mm_M3', (30.48 + i * 12.7, 190.5), {})

PWR_FLAGS = ['VBAT_IN', 'VBAT', 'GND', 'VSYS', '+3V3', 'VSERVO_A', 'VSERVO_B', 'VBUS']

PROJ = 'hexapod_controller'
TITLE = 'Hexapod 6-Servo Controller'
SUBTITLE = 'ESP32-C3 Super Mini (socketed), 2x 18650 in series, 6x servo'
NOTE_POS = (177.8, 220.98)
NOTES = [
    'Hexapod 6-servo controller - ESP32-C3, two 18650 cells in series (6.0-8.4 V). Use protected cells or a 2S protection board: there is no cell protection here.',
    'Battery: JST PH 2.0 (J1, 2 A) or 2.54 mm terminal (J12, 6 A), pin 1 = +, one at a time. Q1 blocks a reversed battery; SW1 switches Q3 (ON = COM-1).',
    'Servo rails: 2x TPS565208 (5 A each), ~5.5 V (R4/R6 62k), regulated down to ~6.7 V battery. Rail A = servos 1-3 (left legs), rail B = servos 4-6 (right legs).',
    'SERVO_EN (IO10) enables both servo bucks; 100k pull-down keeps servos unpowered during boot.',
    'Logic: AP63200 3.3 V buck (75k/24k divider) fed from VBAT or the Super Mini 5V pin (its USB) through Schottky OR-ing; output feeds the Super Mini 3V3 pin.',
    'VBAT_SENSE = VBAT x 33/133 on IO4 (ADC1_CH4), use 11 dB attenuation.',
    'Servo PWM: S1=IO5 S2=IO6 S3=IO7 S4=IO0 S5=IO1 S6=IO3 (LEDC, 50 Hz). I2C SDA=IO20 SCL=IO21. LED IO8 / BOOT IO9 / RESET on the Super Mini.',
]
