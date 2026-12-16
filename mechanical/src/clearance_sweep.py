# Extended clash sweep of the hexapod: printed parts, then PCB legs and plates.
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from robots import *
for H in (Hex(), Hex('pcb', 'pcb')):
    for ac, am in itertools.product([-30, -15, 0, 15, 30], [-30, -15, 0, 15, 30]):
        P = H.assembly(ac, am)
        h = clash([(n, s) for n, s, g, j in P], H.ignore())
        if h: print('legs', 'pcb' if H.pcb else 'print', 'corner', ac, 'mid', am, h)
print('sweep done')
