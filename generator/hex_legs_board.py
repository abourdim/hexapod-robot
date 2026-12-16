# Hexapod PCB legs: KiCad board from mechanical/src/hex_legs_pcb.py's panel outline.
# One board = one corner leg (arm A, arm B, blade) + one middle leg (A, B). No electrical nets: the copper
# pads are solder joints between the blade and the arm. Usage: python3 hex_legs_board.py  (writes hexapod_legs_pcb/)
import mech_board
mech_board.build('hexapod_legs_pcb', 'legs_outline.json')
