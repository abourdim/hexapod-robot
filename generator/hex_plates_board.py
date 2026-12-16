# Hexapod frame plates: KiCad board from mechanical/src/hex_plates_pcb.py's panel outline.
# One board = bottom plate + top plate, 1.6 mm FR4, no circuit. Usage: python3 hex_plates_board.py  (writes hexapod_plates_pcb/)
import mech_board
mech_board.build('hexapod_plates_pcb', 'plates_outline.json')
