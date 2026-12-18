# Board-relative placement: ref -> (x, y, rotation_deg, side)
W, H = 84.0, 100.0                   # 84 x 76 controller + a bottom strip for the 18650 holder
OX, OY = 100.0, 100.0
PLACE = {}
def p(ref, x, y, rot=0, side='F'): PLACE[ref] = (x, y, rot, side)

# --- ESP32-C3 Super Mini on female headers: USB-C at the top edge (0.5 mm overhang), antenna inward ---
p('U4', 42, 10.76, 0)
# 3V3 decoupling next to the Super Mini 3V3 pin (right column, pad 3)
p('C22', 53.5, 6.95, 90); p('C23', 55.8, 6.95, 90)
# top-right: USB-C (charging only) and its CC resistors; power LED right of it
p('J2', 64, 4.04, 180)
p('R4', 59.5, 12.0, 90); p('R5', 68.5, 12.0, 90)
p('D5', 74.5, 3.5, 0); p('R15', 74.5, 6.0, 0)
# battery sense (VBAT / 2, IO4) and boost sense (VBOOST x 68/168, IO3) dividers right of the Super Mini
p('R2', 54.0, 16.5, 90); p('R3', 56.0, 16.5, 90); p('C2', 58.0, 16.5, 90)
p('R9', 60.0, 16.5, 90); p('R10', 62.0, 16.5, 90)
# 3.3 V LDO from the battery, with its enable pull-up (SW1 pulls LDO_EN low = OFF)
p('U3', 60.0, 22.5, 180); p('C15', 63.0, 22.5, 270); p('C16', 56.5, 22.5, 90); p('R16', 61.2, 19.6, 180)

# aux I2C header + pull-ups
p('J9', 81.3, 13.0, 0)
p('R17', 75.0, 18.5, 90); p('R18', 77.0, 18.5, 90)

# --- servo headers (pin1 = GND outer, pin2 = V+, pin3 = signal inner) ---
for i, y in enumerate((33, 41, 49)):
    p(f'J{3 + i}', 2.7, y, 90)            # servos 1-3 left
    p(f'R{19 + i}', 12.0, y + 0.0, 0)
    p(f'J{6 + i}', 81.3, y, 270)          # servos 4-6 right
    p(f'R{22 + i}', 72.0, y + 0.0, 0)

# --- IP5306 in the middle: the quadruped's layout moved by (+17, -4.5) mm ---
# rot 180: VOUT/SW/BAT/KEY face left, VIN and the LED pins face right. L1 left of it (pad 2 = SW beside the SW pin,
# pad 1 = VBAT with C5/C6 and the VBAT trunk via further left); VBOOST caps C8-C10 in a row under it, then Q3 (servo
# switch) dropping its drain into the servo rail bar below.
p('U1', 42.0, 42.0, 180)
p('L1', 34.0, 42.0, 0)
p('C6', 28.5, 42.0, 270); p('C5', 29.0, 46.4, 270)
p('R7', 29.4, 35.5, 0); p('C7', 32.6, 35.5, 0)               # BAT RC snubber
p('C8', 39.4, 48.1, 270); p('C9', 41.9, 48.1, 270); p('C10', 44.4, 48.1, 270)
p('Q3', 35.6, 48.1, 180)
# KEY switch Q5 right above the KEY pin (drain at its left, straight down to pin 5), gate pull-down R8 right of it
p('Q5', 41.6, 37.1, 180); p('R8', 44.8, 37.1, 90)
# VIN: input cap and RC snubber right of the VIN pin
p('C3', 47.6, 44.7, 0); p('R6', 50.4, 43.3, 270); p('C4', 50.4, 46.5, 270)
# servo rail switch drive: R14 (gate pull-up to VBOOST), Q4 (driven by SERVO_EN), R12 (SERVO_EN pull-down)
p('R14', 47.6, 49.1, 90); p('Q4', 51.0, 50.1, 0); p('R12', 54.0, 50.1, 90)
# servo rail ceramics, their VSERVO pads on the rail bar; bulk C14 below the bar, + pad up into it
p('C12', 57.5, 50.4, 90); p('C13', 60.0, 50.4, 90)
p('C14', 66.0, 61.0, 270)
# four charge LEDs (25 / 50 / 75 / 100 %) along the bottom edge
p('D1', 30.0, 72.5, 0); p('D2', 33.0, 72.5, 0); p('D3', 36.0, 72.5, 0); p('D4', 39.0, 72.5, 0)

# --- battery input on the top edge, left of the Super Mini (as on the quadruped): on/off switch (actuator over the
# edge), screw terminal and JST PH (openings out, pin 1 = +); DW01A protection below them, and the reverse-protection
# FET Q1 under the JST (drains up to the battery input, sources down to the VBAT trunk via) ---
p('SW1', 8.5, 2.25, 180)
p('J12', 17.8, 3.65, 180)
p('J1', 24.6, 6.8, 180)
p('Q2', 14.6, 11.3, 180)
p('U2', 14.0, 15.6, 0)
p('C11', 17.5, 15.4, 90); p('R11', 19.3, 15.4, 90); p('R13', 11.0, 18.5, 0)
p('Q1', 24.6, 12.9, 90)
p('R1', 26.6, 18.3, 90)
# battery bulk cap beside the VBAT trunk, + pad (right) tapped onto it
p('C1', 17.5, 26.5, 180)

# mounting holes
p('H1', 4.0, 72.0); p('H2', 80.0, 72.0); p('H3', 4.0, 22.0); p('H4', 80.0, 58.0)
# 18650 holder along the bottom edge: pad 1 (+) left, its centre M3 hole (42, 88.2) is a fifth board mount
p('BT1', 5.55, 88.2, 0)
