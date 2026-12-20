# Hexapod controller, 2-cell NeoPixel version, rev B: the smallest and lightest layout that keeps both holders on board.
# The two holders set the width and 43 mm of the length. In front of them: the NeoPixel ring centred, the Super Mini to
# its right with the 3.3 V supply and the logic parts underneath it, the 5 V supply to its left, and a servo column along
# each side edge. Parts that do not fit on the front (and the reverse-protection FET) are on the back.
import neo_ring
W, H = 80.0, 71.1
OX, OY = 100.0, 100.0
CORNER_R = 1.5
THICKNESS = 1.0
EDGE_EXTRA = 0.12
FRONT = 28.0                         # the holders start here
PLACE = {}
def p(ref, x, y, rot=0, side='F'): PLACE[ref] = (x, y, rot, side)

# ---------------- top edge ----------------
# screw terminal and JST PH (openings out, pin 1 = + on the right), switch, front mounting hole
p('J11', 13.7, 3.65, 180)
p('J10', 20.3, 6.8, 180)
p('SW1', 27.7, 2.25, 180)
p('H1', 50.3, 3.0)
# reverse-protection FET, back: drain towards the battery + track, source towards C1
p('Q1', 24.2, 10.5, 180, 'B'); p('R17', 25.0, 7.0, 0, 'B'); p('R1', 29.5, 9.8, 90, 'B')

# ---------------- left: TPS565208 ----------------
# GND / SW / VIN face down. Input caps right of VIN, L1 below, output caps right of L1
p('U1', 13.1, 13.6, 90); p('C14', 11.1, 9.9, 0)
p('C2', 16.6, 15.8, 270); p('C13', 18.62, 15.8, 270); p('C1', 23.23, 13.55, 270)
p('L1', 13.1, 22.25, 270)
p('C11', 18.15, 19.8, 90); p('C12', 18.15, 23.8, 270); p('C3', 23.2, 23.1, 90)
p('R19', 16.85, 10.1, 0); p('R18', 16.85, 12.2, 180)

# ---------------- centre: NeoPixel ring, LED2 straight ahead ----------------
RING = (40.0, 15.1, -90.0)
neo_ring.place(p, *RING)
p('D1', RING[0], RING[1] - 1.6, 0, 'B'); p('C21', RING[0], RING[1] + 1.4, 0, 'B')
p('C15', 37.3, RING[1] + 12.8, 180, 'B')
p('R20', 50.8, 9.5, 90, 'B')                                   # NeoPixel data series resistor

# ---------------- right: Super Mini on female headers, USB-C at the top edge, small parts under it ----------------
MX = 62.1
p('U4', MX, 10.76, 0)
p('U2', 64.6, 8.2, 180); p('C4', 66.3, 11.2, 180); p('C5', 60.6, 10.2, 270)             # 3.3 V LDO
p('C7', 65.9, 1.8, 180); p('C8', 65.9, 5.2, 180)
p('R5', 61.8, 1.8, 0); p('R6', 61.8, 5.2, 0)                                            # I2C pull-ups
p('R2', 28.8, 13.75, 90, 'B'); p('R3', 57.8, 5.2, 0); p('C6', 57.8, 1.8, 0)               # VBAT / 3: R2 at the battery line
for i in range(3):                                             # servo signal resistors, back
    p(f'R{8 + i}', MX - 4.0, 3.2 + i * 3.2, 0, 'B'); p(f'R{11 + i}', MX + 0.6, 3.2 + i * 3.2, 0, 'B')
p('J1', 62.5, 25.9, 90)                                        # AUX I2C
p('D2', 6.6, 26.2, 0); p('R16', 6.6, 26.2, 0, 'B')             # power LED

# ---------------- servo columns: S1-S3 left legs, S4-S6 right legs, front to back ----------------
# headers along the edge, each with its LED beside it and the LED's capacitor on the back
SERVO_Y = (4.19, 12.19, 20.19)
HDR_X, LED_X, BUS_X = 1.5, 6.2, 3.2
for i, y in enumerate(SERVO_Y):
    p(f'J{2 + i}', HDR_X, y - 2.54, 0);       p(f'J{5 + i}', W - HDR_X, y - 2.54, 0)
    p(f'LED{9 + i}', LED_X, y, 90);           p(f'C{29 + i}', LED_X, y, 0, 'B')
    p(f'LED{14 - i}', W - LED_X, y, 270);     p(f'C{34 - i}', W - LED_X, y, 180, 'B')

# ---------------- two 18650 holders in series ----------------
# BT1 (top cell, + left), BT2 (bottom cell) turned round so the link BAT_M is at the right-hand end and both battery
# ends are at the left. The holders' four screw holes are the main mounting points.
BT1_Y, BT2_Y = FRONT + 10.8, FRONT + 32.3
p('BT1', 3.55, BT1_Y, 0)
p('BT2', 76.45, BT2_Y, 180)
CUTOUTS = [(31.0, 36.8, 60.0, 46.6), (20.0, 52.6, 60.0, 67.6)]         # under the cells
