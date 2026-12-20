# Hexapod 6-servo controller, simple 2-cell version for hand soldering: two 18650 cells in series (2S, 6.0-8.4 V),
# LM2596S-5.0 buck for the 5 V servo rail, AP2112K 3.3 V LDO from the 5 V for the logic, ESP32-C3 Super Mini driving
# the six servos directly. No charger and no protection IC: charge the cells outside the robot. Every part is
# hand-solderable (0805 hand-solder pads, SOT-23, SMA, TO-263). Same power circuit as quadruped_controller_2s.
R0805 = 'Resistor_SMD:R_0805_2012Metric_Pad1.20x1.40mm_HandSolder'
C0805 = 'Capacitor_SMD:C_0805_2012Metric_Pad1.18x1.45mm_HandSolder'
CP63 = 'Capacitor_SMD:CP_Elec_6.3x7.7'
HDR3 = 'Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical'
LED = 'LED_SMD:LED_0805_2012Metric_Pad1.15x1.40mm_HandSolder'

# LCSC numbers: the parts already in the workshop stock where one fits, else an LCSC part to buy
OWN = {('R', '100k'): 'C149504', ('R', '200k'): 'C139906', ('R', '4.7k'): 'C17673', ('R', '1k'): 'C17513',
       ('C', '100nF'): 'C314285', ('C', '1uF'): 'C344178', ('C', '10uF'): 'C386085'}
PARTS = []
def P(ref, lib, val, fp, pos, nets, **extra): PARTS.append((ref, lib, val, fp, pos, nets, extra))
def R(ref, val, a, b, pos=(0, 0)): P(ref, 'Device:R', val, R0805, pos, {'1': a, '2': b}, LCSC=OWN[('R', val)])
def C(ref, val, a, b, pos=(0, 0)): P(ref, 'Device:C', val, C0805, pos, {'1': a, '2': b}, LCSC=OWN[('C', val.split()[0])])
G = 'GND'

# ---------------- 2 x 18650 in series, on-board holders ----------------
P('BT1', 'Device:Battery_Cell', '18650 top', 'BattParts:BatteryHolder_18650_Universal', (0, 0),
  {'1': 'VBAT', '2': 'BAT_M'}, LCSC='C5290175 or C49215505 or C5339083')
P('BT2', 'Device:Battery_Cell', '18650 bottom', 'BattParts:BatteryHolder_18650_Universal', (0, 0),
  {'1': 'BAT_M', '2': G}, LCSC='C5290175 or C49215505 or C5339083')
# battery sense: VBAT / 3 on IO4 (2.8 V at 8.4 V)
R('R2', '200k', 'VBAT', 'VBAT_SENSE')
R('R3', '100k', 'VBAT_SENSE', G)
C('C6', '100nF', 'VBAT_SENSE', G)

# ---------------- LM2596S-5.0: 5 V, up to 3 A, for the servos and the 3.3 V LDO ----------------
P('U1', 'Regulator_Switching:LM2596S-5', 'LM2596S-5.0', 'Package_TO_SOT_SMD:TO-263-5_TabPin3', (0, 0),
  {'1': 'VBAT', '2': 'LM_SW', '3': G, '4': 'VSERVO', '5': 'LM_ON'}, LCSC='C347421')
P('C1', 'Device:C_Polarized', '220uF 16V', CP63, (0, 0), {'1': 'VBAT', '2': G}, LCSC='C3342')
C('C2', '10uF 25V', 'VBAT', G)
P('D1', 'Device:D', 'SK34A', 'Diode_SMD:D_SMA_Handsoldering', (0, 0), {'1': 'LM_SW', '2': G}, LCSC='C174040')
P('L1', 'Device:L', '33uH SRR1260', 'Inductor_SMD:L_Bourns_SRR1260', (0, 0), {'1': 'LM_SW', '2': 'VSERVO'},
  LCSC='C840528')
P('C3', 'Device:C_Polarized', '470uF 10V', CP63, (0, 0), {'1': 'VSERVO', '2': G}, LCSC='C335982')
P('C11', 'Device:C_Polarized', '470uF 10V', CP63, (0, 0), {'1': 'VSERVO', '2': G}, LCSC='C335982')
R('R1', '100k', 'VBAT', 'LM_ON')
P('SW1', 'BattParts:SK12D07VG4', 'SK12D07VG4', 'BattParts:SK12D07VG4', (0, 0), {'1': 'LM_ON', '2': None, 'COM': G},
  LCSC='C393937')

# ---------------- 3.3 V LDO from the 5 V rail ----------------
P('U2', 'Regulator_Linear:AP2112K-3.3', 'AP2112K-3.3', 'Package_TO_SOT_SMD:SOT-23-5_HandSoldering', (0, 0),
  {'1': 'VSERVO', '3': 'VSERVO', '2': G, '4': None, '5': '+3V3'}, LCSC='C51118')
C('C4', '1uF', 'VSERVO', G)
C('C5', '10uF', '+3V3', G)

# ---------------- ESP32-C3 Super Mini (plug-in, on 2x 1x8 female headers) ----------------
# Powered from the 3.3 V LDO into its 3V3 pin; its 5V pin stays open so a PC on its USB never back-feeds the board.
# Strapping pins: IO2 and IO9 carry the AUX I2C bus, whose 4.7k pull-ups hold them high at reset.
P('U4', 'RobotParts:ESP32-C3_SuperMini', 'ESP32-C3 Super Mini', 'RobotParts:ESP32-C3_SuperMini_Socket', (0, 0),
  {'1': None, '2': G, '3': '+3V3', '4': 'VBAT_SENSE', '5': None, '6': 'I2C_SDA', '7': 'SRV5_PWM',
   '8': 'SRV4_PWM', '9': 'SRV1_PWM', '10': 'SRV2_PWM', '11': 'SRV3_PWM', '12': None, '13': 'I2C_SCL',
   '14': None, '15': None, '16': 'SRV6_PWM'})
C('C7', '10uF', '+3V3', G)
C('C8', '100nF', '+3V3', G)
R('R16', '1k', '+3V3', 'LED_PWR_A')
P('D2', 'Device:LED', 'Green', LED, (0, 0), {'2': 'LED_PWR_A', '1': G}, LCSC='C7496832')
R('R5', '4.7k', '+3V3', 'I2C_SDA')
R('R6', '4.7k', '+3V3', 'I2C_SCL')
P('J1', 'Connector_Generic:Conn_01x04', 'AUX I2C', 'Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical',
  (0, 0), {'1': '+3V3', '2': G, '3': 'I2C_SDA', '4': 'I2C_SCL'})

# ---------------- Servo outputs: 1-3 left legs, 4-6 right legs, one 5 V rail ----------------
for i in range(6):
    n = i + 1
    R(f'R{7 + n}', '1k', f'SRV{n}_PWM', f'SRV{n}_SIG')
    P(f'J{1 + n}', 'Connector_Generic:Conn_01x03', f'SERVO{n}', HDR3, (0, 0), {'1': G, '2': 'VSERVO', '3': f'SRV{n}_SIG'})

for i in range(4):
    P(f'H{i + 1}', 'Mechanical:MountingHole', 'M3', 'MountingHole:MountingHole_3.2mm_M3', (0, 0), {})

PWR_FLAGS = ['VBAT', 'GND', 'VSERVO']
PROJ = 'hexapod_controller_2s'
TITLE = 'Hexapod 6-Servo Controller, 2 cells'
SUBTITLE = 'Simple hand-solder version: 2 x 18650, LM2596 5 V, ESP32-C3 Super Mini, 6x servo, no charging'
REV = 'A'
DATE = '2026-12-19'
NOTE_POS = (17.78, 246.38)
NOTES = [
    'Hexapod 6-servo controller, 2-cell version - ESP32-C3, two 18650 in series (6.0-8.4 V).',
    'No charger and no protection IC: charge the cells outside the robot, use protected cells or watch the firmware cutoff.',
    'LM2596S-5.0: 5 V up to 3 A for the six servos (VSERVO) and the AP2112K 3.3 V LDO. Holds 5 V down to about 6.5 V.',
    'SW1 on/off drives the LM2596 ON/OFF pin (ON = COM-1 to GND); R1 pulls it up to the battery = off.',
    'Servo PWM: S1=IO5 S2=IO6 S3=IO7 S4=IO0 S5=IO1 S6=IO21 (LEDC, 50 Hz). AUX I2C: SDA=IO2 SCL=IO9 (4.7k pull-ups hold these strapping pins high).',
    'VBAT_SENSE = VBAT / 3 on IO4 (ADC1_CH4). Program via the Super Mini USB-C.',
]
