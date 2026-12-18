# Board-relative placement: ref -> (x, y, rotation_deg, side)
W, H = 84.0, 76.0
OX, OY = 100.0, 100.0
PLACE = {}
def p(ref, x, y, rot=0, side='F'): PLACE[ref] = (x, y, rot, side)

# --- ESP32-C3 Super Mini on female headers: USB-C at the top edge (0.5 mm overhang), antenna inward ---
p('U4', 42, 10.76, 0)
# 3V3 decoupling next to the Super Mini 3V3 pin (right column, pad 3)
p('C22', 53.5, 6.95, 90); p('C23', 55.8, 6.95, 90)
# power LED, right of the Super Mini (the battery input takes the top-left corner)
p('D4', 66.5, 3.5, 0); p('R15', 66.5, 6.0, 0)
# battery sense divider (near IO4 = Super Mini pad 4)
p('R2', 58.5, 10.0, 90); p('R3', 60.5, 10.0, 90); p('C2', 62.5, 10.0, 90)

# aux header + pullups
p('J9', 81.3, 13.0, 0)
p('R16', 73.0, 18.5, 90); p('R17', 75.0, 18.5, 90); p('R18', 77.0, 18.5, 90)

# --- servo headers (pin1 = GND outer, pin2 = V+, pin3 = signal inner) ---
for i, y in enumerate((33, 41, 49)):
    p(f'J{3 + i}', 2.7, y, 90)            # servos 1-3 left
    p(f'R{19 + i}', 12.0, y + 0.0, 0)
    p(f'J{6 + i}', 81.3, y, 270)          # servos 4-6 right
    p(f'R{22 + i}', 72.0, y + 0.0, 0)

# --- Buck A (left), U1 rot 90: GND/SW/VIN on bottom edge, inductor below ---
# Input caps C3/C4 right beside VIN (pin 3) with GND vias between them; the return to GND (pin 1) runs through the
# bottom-layer plane and the two vias next to pin 1. C6 (boot cap) left of pin 1, joined by locked tracks (zones_def).
p('U1', 24, 40, 90)
p('L1', 24, 49.8, 270)
p('C6', 20.5, 42.5, 270)
p('C5', 27.0, 38.95, 90)
p('C3', 27.0, 42.9, 270); p('C4', 29.5, 42.9, 270)
p('R4', 26.5, 35.5, 90); p('R5', 28.5, 35.5, 90)
p('C7', 20.5, 57.3, 270); p('C8', 23.5, 57.3, 270)
p('C9', 11.5, 60.0, 0)

# --- Buck B (right), U2 rot 270: VIN/SW/GND on top edge, inductor above (buck A mirrored) ---
p('U2', 60, 44, 270)
p('L2', 60, 34.2, 90)
p('C13', 63.5, 41.5, 90)
p('C12', 57.0, 45.05, 270)
p('C10', 57.0, 41.1, 90); p('C11', 54.5, 41.1, 90)
p('R6', 57.5, 48.5, 90); p('R7', 55.5, 48.5, 90)
p('C14', 66.5, 30.0, 90); p('C15', 69.0, 30.0, 90)
p('C16', 64.0, 58.0, 180)
p('R8', 52.5, 50.5, 90)

# --- 3.3 V buck + OR-ing, centre ---
p('U3', 42, 32.0, 0)
p('R25', 34.6, 31.0, 0); p('C25', 34.6, 32.8, 0); p('R26', 34.6, 34.6, 0)   # AP63200 feedback
p('L3', 42, 38.5, 0)
p('C18', 46.0, 31.0, 90)
p('C17', 37.5, 32.0, 90)
p('C19', 37.0, 38.5, 90); p('C20', 47.0, 38.5, 90)
p('D1', 52.0, 27.5, 0); p('D2', 36.0, 44.5, 180)

# --- battery input, top edge left of the Super Mini (all plugs and the switch on the USB-C edge) ---
# on/off switch (actuator over the edge), screw terminal and JST PH (openings out, pin 1 = + on the right);
# Q1 (reverse protection, rot 90: drains up to the battery input, sources down) and below it Q3 (switch, rot 270:
# sources up, drains down to the VBAT copper), sources joined between them
p('SW1', 8.5, 2.25, 180)
p('J12', 17.8, 3.65, 180)
p('J1', 24.6, 6.8, 180)
p('Q1', 24.6, 12.9, 90)
p('Q3', 24.6, 20.5, 270)
p('R1', 29.0, 16.0, 90)
p('C1', 27.5, 66.0, 180)

# mounting holes
p('H1', 4.0, 72.0); p('H2', 80.0, 72.0); p('H3', 4.0, 22.0); p('H4', 80.0, 58.0)
