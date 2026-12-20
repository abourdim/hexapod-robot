# Hexapod controller, 2-cell hand-solder version. Same outline width, mounting holes, Super Mini and servo headers as
# the 1-cell board; the LM2596 buck sits where the IP5306 was, and a second 18650 strip is added at the rear.
W, H = 84.0, 122.5                   # 84 x 76 controller + two 18650 holder strips
OX, OY = 100.0, 100.0
PLACE = {}
def p(ref, x, y, rot=0, side='F'): PLACE[ref] = (x, y, rot, side)

# ESP32-C3 Super Mini on female headers: USB-C at the top edge (0.5 mm overhang), antenna inward
p('U4', 42, 10.76, 0)
p('C7', 53.5, 6.95, 90); p('C8', 55.7, 6.95, 90)
# on/off switch at the top-left corner (actuator over the edge)
p('SW1', 8.5, 2.25, 180)
# power LED top right
p('D2', 74.5, 3.5, 0); p('R16', 74.5, 6.2, 0)
# battery sense (VBAT / 3, IO4) right of the Super Mini
p('R2', 54.0, 16.5, 90); p('R3', 56.2, 16.5, 90); p('C6', 58.4, 16.5, 90)
# 3.3 V LDO from the 5 V rail
p('U2', 59.5, 22.5, 180); p('C4', 63.2, 22.5, 270); p('C5', 55.6, 22.5, 90)
# aux I2C header + pull-ups
p('J1', 81.3, 13.0, 0)
p('R5', 74.8, 18.5, 90); p('R6', 77.2, 18.5, 90)
# servo headers (pin1 = GND outer, pin2 = V+, pin3 = signal inner) and their series resistors
for i, y in enumerate((33, 41, 49)):
    p(f'J{2 + i}', 2.7, y, 90)            # servos 1-3 left
    p(f'R{8 + i}', 12.0, y, 0)
    p(f'J{5 + i}', 81.3, y, 270)          # servos 4-6 right
    p(f'R{11 + i}', 72.0, y, 0)
# LM2596 buck in the middle: the quadruped's layout moved by (+17, +4) mm
p('U1', 54.5, 51.0, 0)
p('L1', 33.3, 51.0, 180)
p('D1', 41.9, 53.5, 270)
p('C1', 34.5, 39.0, 180)
p('C2', 47.5, 44.2, 0)
p('R1', 47.5, 58.5, 0)
p('C3', 47.0, 66.6, 0)
p('C11', 66.0, 66.6, 0)
# mounting holes (as on the 1-cell board)
p('H1', 4.0, 72.0); p('H2', 80.0, 72.0); p('H3', 4.0, 22.0); p('H4', 80.0, 58.0)
# two 18650 holders in series: BT1 (top cell, + left), BT2 (bottom cell) turned round so the link BAT_M is at the
# right-hand end and both battery ends are at the left. BT1's centre hole lines up with the
# frame's fifth standoff, but no supported holder has a hole there, so only H1-H4 hold the board.
p('BT1', 5.55, 88.2, 0)
p('BT2', 78.45, 110.6, 180)
