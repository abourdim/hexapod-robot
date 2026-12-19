# Hexapod 6-servo controller: ESP32-C3 Super Mini, one 18650 cell (DW01A protected), IP5306 power-bank chip
# (USB-C charger + 5 V boost for the servos, as on the pwr_18650_ip5306 board and the quadruped), AP2112K 3.3 V LDO.
R0603 = 'Resistor_SMD:R_0603_1608Metric'
C0603 = 'Capacitor_SMD:C_0603_1608Metric'
C0805 = 'Capacitor_SMD:C_0805_2012Metric'
C1206 = 'Capacitor_SMD:C_1206_3216Metric'
CPE = 'Capacitor_SMD:CP_Elec_8x10.5'
HDR3 = 'Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical'
LED = 'LED_SMD:LED_0603_1608Metric'
SOT23 = 'Package_TO_SOT_SMD:SOT-23'

PARTS = []  # (ref, lib_id, value, footprint, (x,y), {pin: net}, extra_fields)
def P(ref, lib, val, fp, pos, nets, **extra): PARTS.append((ref, lib, val, fp, pos, nets, extra))
def R(ref, val, a, b, pos=(0, 0)): P(ref, 'Device:R', val, R0603, pos, {'1': a, '2': b})
def C(ref, val, a, b, pos=(0, 0), fp=C0603): P(ref, 'Device:C', val, fp, pos, {'1': a, '2': b})
def CP(ref, val, a, b, pos=(0, 0)): P(ref, 'Device:C_Polarized', val, CPE, pos, {'1': a, '2': b})
G = 'GND'

# ---------------- 1S battery input: 18650 cell, DW01A protection, reverse protection, on/off switch ----------------
# Same inputs as the pwr_18650_ip5306 board: the on-board holder (BT1), a JST PH 2.0 lead (J1) or a 2.54 mm screw
# terminal (J12), pin 1 = +. Use one at a time.
# Use one at a time. JST PH is rated 2 A, the terminal 6 A: use the terminal when the servos work hard.
BATJ = {'1': 'BAT_IN', '2': 'BAT_N'}
P('J1', 'Connector_Generic:Conn_01x02', 'JST PH BAT', 'Connector_JST:JST_PH_S2B-PH-K_1x02_P2.00mm_Horizontal',
  (0, 0), BATJ)
P('J12', 'Connector_Generic:Conn_01x02', 'PHOENIX BAT', 'TerminalBlock_Phoenix:TerminalBlock_Phoenix_MPT-0,5-2-2.54_1x02_P2.54mm_Horizontal',
  (0, 0), BATJ)
# On-board 18650 holder, universal footprint: MYOUNG A1AJ006 / A1BJ033 or MPD BH-18650-PC, solder one (pad 1 = +), along the board's bottom edge.
P('BT1', 'Device:Battery_Cell', '18650 holder', 'BattParts:BatteryHolder_18650_Universal', (0, 0),
  {'1': 'BAT_IN', '2': 'BAT_N'})
# Cell protection in the minus lead, as on the power board: DW01A + dual N-FET (8205A). Over-charge 4.30 V,
# over-discharge 2.5 V, over-current 150 mV across both FETs (~3 A), short circuit.
P('U2', 'Battery_Management:DW01A', 'DW01A', 'Package_TO_SOT_SMD:SOT-23-6', (0, 0),
  {'5': 'DW_VCC', '6': 'BAT_N', '1': 'DW_OD', '3': 'DW_OC', '2': 'DW_CS', '4': None})
R('R11', '100', 'BAT_IN', 'DW_VCC')
C('C11', '100nF', 'DW_VCC', 'BAT_N')
R('R13', '1k', 'DW_CS', G)
P('Q2', 'BattParts:FS8205A', '8205A', 'Package_SO:TSSOP-8_4.4x3mm_P0.65mm', (0, 0),
  {'2': 'BAT_N', '3': 'BAT_N', '4': 'DW_OD', '5': 'DW_OC', '6': G, '7': G, '1': 'PROT_D', '8': 'PROT_D'})
# Q1: P-FET for reverse-battery protection, specified at low gate drive for one cell (3.0-4.2 V):
# DMP2022LSS, Vgs(th) -0.6..-1.1 V, 22 mOhm @ -2.5 V.
P('Q1', 'Transistor_FET:FDS9435A', 'DMP2022LSS', 'Package_SO:SOIC-8_3.9x4.9mm_P1.27mm', (0, 0),
  {'4': 'Q1_G', **{k: 'BAT_IN' for k in '5678'}, **{k: 'VBAT' for k in '123'}})
R('R1', '10k', 'Q1_G', G)
# On/off: SW1 (SK12D07VG4, 0.5 A) only switches the 3.3 V LDO, as on the power board. ON (COM-1): LDO_EN stays high
# (R16), the ESP32 runs and switches the servo rail itself. OFF (COM-2): 3.3 V off, so SERVO_EN drops and the servo
# rail is off too. The IP5306 stays on the cell, so USB-C still charges it with the switch off.
P('SW1', 'BattParts:SK12D07VG4', 'SK12D07VG4', 'BattParts:SK12D07VG4', (0, 0), {'1': None, '2': 'LDO_EN', 'COM': G})
R('R16', '100k', 'VBAT', 'LDO_EN')
CP('C1', '470uF 10V', 'VBAT', G)          # battery-side bulk for the boost's input peaks
R('R2', '100k', 'VBAT', 'VBAT_SENSE')
R('R3', '100k', 'VBAT_SENSE', G)
C('C2', '100nF', 'VBAT_SENSE', G)

# ---------------- USB-C (charging only) + IP5306: 2.1 A charger and 5 V 2.1 A boost ----------------
P('J2', 'Connector:USB_C_Receptacle_PowerOnly_6P', 'USB-C 6P', 'Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-17',
  (0, 0), {'A9': 'VBUS', 'B9': 'VBUS', 'A5': 'CC1', 'B5': 'CC2', 'A12': G, 'B12': G, 'S1': G})
R('R4', '5.1k', 'CC1', G)
R('R5', '5.1k', 'CC2', G)
P('U1', 'BattParts:IP5306', 'IP5306', 'Package_SO:HSOP-8-1EP_3.9x4.9mm_P1.27mm_EP2.3x2.3mm_ThermalVias', (0, 0),
  {'1': 'VBUS', '2': 'IP_LED1', '3': 'IP_LED2', '4': 'IP_LED3', '5': 'IP_KEY_IN', '6': 'VBAT', '7': 'IP_SW',
   '8': 'VBOOST', '9': G})
C('C3', '10uF 10V', 'VBUS', G, fp=C0805)
R('R6', '2', 'VBUS', 'VIN_RC')            # VIN RC snubber (datasheet / power board)
C('C4', '10uF 10V', 'VIN_RC', G, fp=C0805)
P('L1', 'Device:L', '1uH SMNR6045', 'Inductor_SMD:L_Taiyo-Yuden_NR-60xx', (0, 0), {'1': 'VBAT', '2': 'IP_SW'})
C('C5', '10uF 10V', 'VBAT', G, fp=C0805)
C('C6', '22uF 10V', 'VBAT', G, fp=C1206)
R('R7', '2', 'VBAT', 'BAT_RC')            # BAT RC snubber
C('C7', '10uF 10V', 'BAT_RC', G, fp=C0805)
C('C8', '22uF 10V', 'VBOOST', G, fp=C1206)
C('C9', '22uF 10V', 'VBOOST', G, fp=C1206)
C('C10', '22uF 10V', 'VBOOST', G, fp=C1206)
# KEY: the ESP32 (IO20) drives IP_KEY high for 150 ms; Q5 then pulls KEY low (a short press) and the boost wakes.
# Never twice within 1 s (that turns it off). An open-drain FET, not a resistor to the GPIO: with SW1 OFF the ESP32 is
# unpowered and its pin would clamp KEY low through its protection diode; R8 keeps Q5 off then.
P('Q5', 'Transistor_FET:2N7002', '2N7002', SOT23, (0, 0), {'1': 'IP_KEY', '2': G, '3': 'IP_KEY_IN'})
R('R8', '100k', 'IP_KEY', G)
# 4 charge LEDs, 25/50/75/100 %, on the IP5306's three LED pins (same wiring as the power board)
P('D1', 'Device:LED', 'Green', LED, (0, 0), {'1': 'IP_LED3', '2': 'IP_LED1'})
P('D2', 'Device:LED', 'Green', LED, (0, 0), {'1': 'IP_LED1', '2': 'IP_LED3'})
P('D3', 'Device:LED', 'Green', LED, (0, 0), {'1': 'IP_LED3', '2': 'IP_LED2'})
P('D4', 'Device:LED', 'Green', LED, (0, 0), {'1': 'IP_LED2', '2': 'IP_LED3'})

# ---------------- 5 V servo rail switch + boost sense ----------------
# Q3 (P-FET) connects the IP5306 output to the servo rail when the ESP32 drives SERVO_EN (IO10) high through Q4.
# SERVO_EN has a 100k pull-down, so the rail stays off at boot and whenever the 3.3 V rail is off (SW1 OFF).
P('Q3', 'Transistor_FET:AO3401A', 'AO3401A', SOT23, (0, 0), {'1': 'SRV_G', '2': 'VBOOST', '3': 'VSERVO'})
R('R14', '100k', 'VBOOST', 'SRV_G')
P('Q4', 'Transistor_FET:2N7002', '2N7002', SOT23, (0, 0), {'1': 'SERVO_EN', '2': G, '3': 'SRV_G'})
R('R12', '100k', 'SERVO_EN', G)
# boost sense on IO3: VBOOST x 68/168 = 2.1 V when the IP5306 boost is on, ~0 V when it sleeps (load < 45 mA for 32 s)
R('R9', '100k', 'VBOOST', 'BST_SENSE')
R('R10', '68k', 'BST_SENSE', G)
C('C12', '22uF 10V', 'VSERVO', G, fp=C1206)
C('C13', '22uF 10V', 'VSERVO', G, fp=C1206)
CP('C14', '470uF 10V', 'VSERVO', G)

# ---------------- 3.3 V LDO from the battery (as on the power board) ----------------
P('U3', 'Regulator_Linear:AP2112K-3.3', 'AP2112K-3.3', 'Package_TO_SOT_SMD:SOT-23-5', (0, 0),
  {'1': 'VBAT', '3': 'LDO_EN', '2': G, '4': None, '5': '+3V3'})
C('C15', '1uF', 'VBAT', G)
C('C16', '10uF 10V', '+3V3', G, fp=C0805)

# ---------------- ESP32-C3 Super Mini (plug-in, on 2x 1x8 female headers) ----------------
# Programmed through its own USB-C. Powered from the board's 3.3 V LDO into its 3V3 pin; its 5V pin is left open so
# a PC on the Super Mini's USB never back-feeds the board. LED (IO8), BOOT (IO9) and RESET are on the Super Mini.
# Strapping pins: IO2 and IO9 carry the AUX I2C bus, whose 4.7k pull-ups hold them high at reset.
P('U4', 'RobotParts:ESP32-C3_SuperMini', 'ESP32-C3 Super Mini', 'RobotParts:ESP32-C3_SuperMini_Socket', (0, 0),
  {'1': None, '2': G, '3': '+3V3', '4': 'VBAT_SENSE', '5': 'BST_SENSE', '6': 'I2C_SDA', '7': 'SRV5_PWM',
   '8': 'SRV4_PWM', '9': 'SRV1_PWM', '10': 'SRV2_PWM', '11': 'SRV3_PWM', '12': None, '13': 'I2C_SCL',
   '14': 'SERVO_EN', '15': 'IP_KEY', '16': 'SRV6_PWM'})
C('C22', '10uF 10V', '+3V3', G, fp=C0805)
C('C23', '100nF', '+3V3', G)
R('R15', '1k', '+3V3', 'LED_PWR_A')
P('D5', 'Device:LED', 'Green', LED, (0, 0), {'2': 'LED_PWR_A', '1': G})
R('R17', '4.7k', '+3V3', 'I2C_SDA')
R('R18', '4.7k', '+3V3', 'I2C_SCL')
P('J9', 'Connector_Generic:Conn_01x04', 'AUX I2C', 'Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical',
  (0, 0), {'1': '+3V3', '2': G, '3': 'I2C_SDA', '4': 'I2C_SCL'})

# ---------------- Servo outputs: 1-3 left legs, 4-6 right legs, one 5 V rail ----------------
for i in range(6):
    n = i + 1
    R(f'R{18 + n}', '330', f'SRV{n}_PWM', f'SRV{n}_SIG')
    P(f'J{2 + n}', 'Connector_Generic:Conn_01x03', f'SERVO{n}', HDR3, (0, 0), {'1': G, '2': 'VSERVO', '3': f'SRV{n}_SIG'})

# ---------------- Mounting holes ----------------
for i in range(4):
    P(f'H{i + 1}', 'Mechanical:MountingHole', 'M3', 'MountingHole:MountingHole_3.2mm_M3', (0, 0), {})

PWR_FLAGS = ['BAT_IN', 'GND', 'VBUS', 'BAT_N', 'VBAT', 'VSERVO', 'DW_VCC']

PROJ = 'hexapod_controller'
TITLE = 'Hexapod 6-Servo Controller'
SUBTITLE = 'ESP32-C3 Super Mini (socketed), one 18650 cell, IP5306 charger and 5 V boost, 6x servo'
NOTE_POS = (17.78, 246.38)
NOTES = [
    'Hexapod 6-servo controller - ESP32-C3, one 18650 cell 3.0-4.2 V, USB-C charging.',
    'Battery: JST PH 2.0 (J1) or 2.54 mm terminal (J12), pin 1 = +, one at a time. DW01A + 8205A protect the cell (4.30 V / 2.5 V / ~3 A).',
    'IP5306 (as on pwr_18650_ip5306): USB-C charger up to 2.1 A and 5 V boost up to 2.1 A: charges and runs at the same time.',
    'IP5306 boost sleeps when its load stays under 45 mA for 32 s. Firmware reads BST_SENSE (IO3) and drives IP_KEY (IO20) high 150 ms: Q5 pulls KEY low (a press) to wake it.',
    'SW1 on/off: ON enables the 3.3 V LDO (from the cell). OFF turns off the logic and the servo rail; USB-C still charges the cell.',
    'Servo rail: Q3 switches VBOOST to VSERVO when SERVO_EN (IO10) is high, via Q4; 100k pull-down keeps it off at boot. All 6 servos share it.',
    'Servo PWM: S1=IO5 S2=IO6 S3=IO7 S4=IO0 S5=IO1 S6=IO21 (LEDC, 50 Hz). AUX I2C: SDA=IO2 SCL=IO9 (4.7k pull-ups hold these strapping pins high).',
    'VBAT_SENSE = VBAT / 2 on IO4 (ADC1_CH4). Board USB-C = charging only; program via the Super Mini USB-C.',
]
