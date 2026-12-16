# Hexapod assembly for Tinkercad (PCB legs and plates)

The hexapod with all legs at their centre position, the [PCB legs](../../../hexapod_legs_pcb/README.md), the [PCB plates](../../../hexapod_plates_pcb/README.md), and the controller board on its standoffs. Tinkercad can't import STEP files, so everything here is STL, in millimetres.

![preview](preview.png)

## Ready-made design

The assembled, coloured version is saved in the Tinkercad account as **"Hexapod robot - PCB legs and plates (assembly)"**: https://www.tinkercad.com/things/5YHBaXhPSS8. It's private, so only that account can open it until it's shared from Tinkercad. The six groups are bundled as one multicolour group: frame (PCB plates) light grey, servos blue, PCB corner legs orange, PCB middle legs gold, controller board green. To recolour or hide a part, ungroup with Ctrl+Shift+G.

| File | Contents |
|---|---|
| `hexapod_1_frame.stl` | 1.6 mm PCB plates, middle-servo brackets, M3 × 20 plate standoffs, board standoffs |
| `hexapod_2_servos.stl` | 6 × SG90 and their horns |
| `hexapod_3_corner_legs_pcb.stl` | 4 × PCB corner leg (glued arm + soldered blade) |
| `hexapod_4_middle_legs_pcb.stl` | 2 × PCB middle leg (glued A + B pair) |
| `hexapod_5_battery.stl` | 2S LiPo, 70 × 35 × 17 mm |
| `hexapod_6_controller_board.stl` | hexapod_controller with its parts and the ESP32-C3 Super Mini |
| `hexapod_all_in_one.stl` | all of the above as one shape |

## Importing it yourself

Import the six `hexapod_1…6` files one after another (**Import**, units **mm**). Every file has the same overall size, set by two tiny 0.5 mm corner cubes, so each one lands in the same place and they fit together. Don't move a group until all six are in.

Then colour each group and press **Ctrl+B** for a Bundle group, which keeps the colours. A normal group (Ctrl+G) makes a union and turns everything one colour.

`hexapod_all_in_one.stl` is the whole robot as a single shape, with no corner cubes.

## Regenerating

```bash
cd mechanical/src && freecad.cmd tinkercad.py
```

This rewrites the quadruped and hexapod files.
