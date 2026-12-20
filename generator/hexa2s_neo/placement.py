# Hexapod controller, 2-cell NeoPixel version, rev C: the smallest layout with both holders on board and EVERY part on
# the top side. The two holders set the width and 43 mm of the length. In front of them: the NeoPixel ring centred, the
# Super Mini to its right with the 3.3 V supply and small parts underneath it, the 5 V supply to its left, and a servo
# column along each side edge.
import neo_ring
W, H = 81.0, 71.1
OX, OY = 100.0, 100.0
CORNER_R = 1.5
THICKNESS = 1.0
EDGE_EXTRA = 0.12
FRONT = 28.0                         # the holders start here
PLACE = {}
def p(ref, x, y, rot=0): PLACE[ref] = (x, y, rot, 'F')

# ---------------- top edge ----------------
# screw terminal and JST PH (openings out, pin 1 = + on the right), switch, front mounting hole
p('J11', 14.2, 3.65, 180)
p('J10', 20.8, 6.8, 180)
p('SW1', 28.2, 2.25, 180)
p('H1', 50.8, 3.0)
# reverse-protection FET beside the ring, next to the holder: drain down, source up
p('Q1', 29.1, 25.25, 270); p('R17', 27.95, 7.75, 90)

# ---------------- left: TPS565208 ----------------
# GND / SW / VIN face down. Input caps right of VIN, L1 below, output caps right of L1
p('U1', 13.6, 13.6, 90); p('C14', 11.6, 9.9, 0)
p('C2', 17.1, 15.8, 270); p('C13', 19.12, 15.8, 270); p('C1', 23.73, 13.55, 270)
p('L1', 13.6, 22.25, 270)
p('C11', 18.65, 19.8, 90); p('C12', 18.65, 23.8, 270); p('C3', 23.7, 23.1, 90)
p('R19', 17.35, 10.1, 0); p('R18', 17.35, 12.2, 180)
p('D2', 2.7, 25.2, 0); p('R16', 2.7, 27.1, 0)                  # power LED
p('R1', 7.4, 27.1, 0)

# ---------------- centre: NeoPixel ring, LED2 straight ahead, each LED's capacitor between it and the next ----------------
RING = (40.5, 15.1, -90.0)
neo_ring.place(p, *RING)
p('C27', *neo_ring.at(*RING[:2], RING[2] + 4.5 * neo_ring.STEP, 10.15), round(-RING[2] - 4.5 * neo_ring.STEP, 3))      # a little inwards: room for Q1
p('R20', 55.6, 25.6, 90) # NeoPixel data series resistor
p('C15', 51.2, 25.6, 90)                                       # 10 uF for the ring
p('R2', 53.6, 25.6, 90)                                        # battery sense, VBAT / 3: R2 here, R3 and C6 at the module

# ---------------- right: Super Mini on female headers, USB-C at the top edge, small parts under it ----------------
# nothing goes under the module's antenna end (copper keep-out from y = 16.0 to 22.3)
MX = 62.56
p('U4', MX, 10.76, 0)
p('U2', MX + 2.5, 8.2, 180); p('C4', MX + 4.1, 11.3, 180); p('C5', MX - 1.1, 10.2, 270)      # 3.3 V LDO
p('C6', MX + 4.0, 1.9, 180); p('R3', MX + 4.0, 4.5, 180)
for i, r in enumerate(('R8', 'R9', 'R10')): p(r, MX - 4.1, 1.9 + i * 2.54, 0)                  # S1-S3 signal resistors
p('R6', MX - 4.1, 12.1, 0); p('R5', MX + 4.0, 14.5, 180)                                      # I2C pull-ups
p('J1', 59.2, 25.9, 90)                                        # AUX I2C
p('R13', 69.9, 25.4, 90); p('R11', 74.4, 25.0, 0); p('R12', 74.4, 27.0, 0)                    # S6, S4, S5 signal resistors

# ---------------- servo columns: S1-S3 left legs, S4-S6 right legs, front to back ----------------
# headers along the edge; beside each one its LED, with the LED's capacitor just above it
SERVO_Y = (4.19, 12.19, 20.19)
HDR_X, LED_X, CAP_X, BUS_X = 1.5, 6.25, 7.0, 3.6
for i, y in enumerate(SERVO_Y):
    p(f'J{2 + i}', HDR_X, y - 2.54, 0);       p(f'J{5 + i}', W - HDR_X, y - 2.54, 0)
    p(f'LED{9 + i}', LED_X, y + 1.2, 0);      p(f'C{29 + i}', CAP_X, y - 2.75, 0)
    p(f'LED{14 - i}', W - LED_X, y + 1.2, 180); p(f'C{34 - i}', W - CAP_X, y - 2.75, 180)

# ---------------- two 18650 holders in series ----------------
# BT1 (top cell, + left), BT2 (bottom cell) turned round so the link BAT_M is at the right-hand end and both battery
# ends are at the left. The holders' four screw holes are the main mounting points.
BT1_Y, BT2_Y = FRONT + 10.8, FRONT + 32.3
p('BT1', 4.05, BT1_Y, 0)
p('BT2', 76.95, BT2_Y, 180)
CUTOUTS = [(31.5, 36.8, 60.5, 46.6), (20.5, 52.6, 60.5, 67.6)]         # under the cells
