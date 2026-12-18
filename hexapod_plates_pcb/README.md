# Hexapod frame plates as a PCB

An optional replacement for the hexapod's 3 mm printed or laser-cut plates, made from plain 1.6 mm FR4 with no circuit. One 164 × 194 mm board holds the bottom plate and the top plate, joined by three break-off tabs.

![top](fab/hexapod_plates_pcb_top.png)

The silkscreen marks where things go:
- **Bottom plate:** FL/FR/RL/RR next to the corner-servo cut-outs, and FRONT. The battery now sits in a holder on the controller board, not between the plates.
- **Top plate:** the controller-board outline and FRONT.

## Order

- Upload `fab/hexapod_plates_pcb_gerbers.zip`: 2 layers, **1.6 mm**, no assembly. Any solder-mask colour works.
- The minimum order is 5 boards; you need 1. The board is larger than 100 × 100 mm, so it costs more than the small boards.
- No circuit. If the fab asks, it's a mechanical part.

## Is 1.6 mm FR4 stiff enough?

Yes. FR4 is about six times stiffer than PLA, so a 1.6 mm FR4 plate bends about as little as the 3 mm printed one, and it's much stronger and won't creep. It also doesn't conduct electricity: there's no copper on it.

## What changes in the build

The plates go in exactly like the printed ones. Three differences:
- **Corner servos:** fix them with **8 × M2 × 8 bolts and nuts**: the holes are 2.2 mm, so the servo's self-tapping screws won't grip. The cut-outs have small round reliefs at the corners, because a PCB router can't cut a sharp inside corner.
- **Middle brackets:** use **M3 × 5** screws instead of M3 × 6. With the thinner plate, a 6 mm screw would go 4.4 mm into the 4 mm inserts.
- **Height:** the plate gap is still 20 mm, so you use the same M3 × 20 standoffs. The bottom plate's underside, where every servo hangs, doesn't move. Only the top plate and the controller board sit 1.4 mm lower.

## Fit

The robot CAD has this variant, `Hex('pcb', 'pcb')` in `mechanical/src/robots.py`: PCB legs plus PCB plates. I ran the leg-motion sweep: corner servos −30° to +30° in five steps, middle servos −30°, 0 and +30°, 15 poses in total. No parts clash, including the controller board and its 18650 holder. The firmware needs no change.

`plates_pcb.step` has both plates in their place on the robot, for checking in CAD.

## Regenerating

After changing the plate shape or holes in `mechanical/src/robots.py`:
```bash
cd mechanical/src && freecad.cmd hex_plates_pcb.py
```
```bash
cd ../.. && python3 generator/hex_plates_board.py
```
The first command rebuilds the panel outline and silkscreen. The second rebuilds the KiCad board, Gerbers, zip and renders. `generator/mech_board.py` is shared with the PCB legs.
