# Hexapod controller, 2-cell NeoPixel version. Same outline, mounting holes and holders as hexapod_controller_2s.
# Row A (top edge): switch, battery connectors, Super Mini, 3.3 V LDO, aux header. Row B: TPS565208 buck, its 5 V bar
# running to both servo columns. Row C: NeoPixel ring, centred. A servo header and its LED every 8 mm down each side.
import neo_ring
W, H = 84.0, 122.5
OX, OY = 100.0, 100.0
PLACE = {}
def p(ref, x, y, rot=0, side='F'): PLACE[ref] = (x, y, rot, side)

# ---------------- row A ----------------
# on/off switch (actuator over the edge), screw terminal and JST PH (openings out, pin 1 = + on the right), and the
# reverse-protection FET under the JST: drain up to the battery input, source down to VBAT
p('SW1', 8.5, 2.25, 180)
p('J11', 17.8, 3.65, 180)
p('J10', 24.6, 6.8, 180)
p('Q1', 24.6, 12.5, 90); p('R17', 20.8, 14.0, 180)
# ESP32-C3 Super Mini on female headers: USB-C at the top edge (0.5 mm overhang), antenna inward
p('U4', 42, 10.76, 0)
p('R20', 30.6, 18.4, 270)                                      # NeoPixel data series resistor
p('C7', 53.5, 6.95, 90); p('C8', 55.7, 6.95, 90)
p('R2', 54.0, 16.5, 90); p('R3', 56.2, 16.5, 90); p('C6', 58.4, 16.5, 90)       # VBAT / 3 next to IO4
p('U2', 59.5, 22.5, 180); p('C4', 63.2, 22.5, 270); p('C5', 55.6, 22.5, 90)     # 3.3 V LDO from the 5 V rail
p('D2', 74.5, 3.5, 0); p('R16', 74.5, 6.2, 0)                  # power LED
p('J1', 81.3, 13.0, 0); p('R5', 74.8, 18.5, 90); p('R6', 77.2, 18.5, 90)

# ---------------- row B: the quadruped's TPS565208 block, moved by BUCK ----------------
BUCK = (-34.5, 21.8)
for ref, x, y, rot in (('U1', 65.5, 5.0, 90), ('C2', 69.1, 7.2, 270), ('C13', 71.2, 7.2, 270), ('C1', 76.0, 5.9, 270),
                       ('L1', 65.5, 13.65, 270), ('C14', 62.0, 5.0, 90), ('C11', 70.2, 12.6, 90), ('C12', 72.3, 12.6, 90),
                       ('R19', 69.25, 1.5, 0), ('R18', 69.25, 3.6, 180), ('R1', 59.6, 5.0, 90)):
    p(ref, round(x + BUCK[0], 3), round(y + BUCK[1], 3), rot)

# servo headers 1-3 left, 4-6 right (pin 1 = GND outer, pin 2 = V+, pin 3 = signal inner), each with its LED beside it,
# the LED's capacitor on the back, and the 1k signal resistor further in
SERVO_Y = (33.5, 41.5, 49.5)
LED_X, CAP_X, RES_X = 13.1, 14.25, 18.7
for i, y in enumerate(SERVO_Y):
    p(f'J{2 + i}', 2.7, y, 90);               p(f'R{8 + i}', RES_X, y, 180)
    p(f'J{5 + i}', W - 2.7, y, 270);          p(f'R{11 + i}', W - RES_X, y, 0)
    p(f'LED{9 + i}', LED_X, y, 0);            p(f'C{29 + i}', CAP_X, y - 1.65, 0, 'B')
    p(f'LED{14 - i}', W - LED_X, y, 180);     p(f'C{34 - i}', W - CAP_X, y + 1.65, 180, 'B')

# ---------------- row C ----------------
p('C3', 22.5, 54.1, 0)
# the ring, with the gap between LED8 and LED2 at the top, where its 5 V comes in
RING = (42.0, 53.0, -64.286)
neo_ring.place(p, *RING)
p('D1', RING[0], RING[1] - 1.6, 0, 'B'); p('C21', RING[0], RING[1] + 1.4, 0, 'B')
p('C15', 44.9, 38.2, 0, 'B')

# mounting holes (as on the other hexapod boards)
p('H1', 4.0, 72.0); p('H2', 80.0, 72.0); p('H3', 4.0, 22.0); p('H4', 80.0, 58.0)
# two 18650 holders in series: BT1 (top cell, + left), BT2 (bottom cell) turned round so the link BAT_M is at the
# right-hand end and both battery ends are at the left
p('BT1', 5.55, 88.2, 0)
p('BT2', 78.45, 110.6, 180)
