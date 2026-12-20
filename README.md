# Hexapod robot

A small six-legged walking robot with only 6 SG90 servos: the four corner legs swing fore and aft, and the two middle legs rock the body to lift one side at a time. It runs on one 18650 cell charged over USB-C, with an ESP32-C3 Super Mini driving the servos directly. You control it over Wi-Fi from a phone.

![assembly](mechanical/hexapod/tinkercad/preview.png)

Everything to build it is here: the controller board ready to order, the frame as print-ready STLs, the firmware, and the scripts that generate all of it.

## Workshop kit

Running a one-day build workshop (ages 12 and up)? The workshop kit has teasers, a kids' mission book, a facilitator guide and 9:16 videos, in French, English and Arabic:
**[abourdim.github.io/workshop-diy-kits/hexapod-robot](https://abourdim.github.io/workshop-diy-kits/hexapod-robot/)** (sources: [workshop-diy-kits](https://github.com/abourdim/workshop-diy-kits/tree/main/hexapod-robot)).

## What's in the repo

| Folder | Contents |
|---|---|
| [hexapod_controller/](hexapod_controller/) | KiCad 9 controller board: ESP32-C3 Super Mini socket, IP5306 charger and 5 V boost, 6 servo outputs. Order files in `fab/`. |
| [hexapod_controller_2s/](hexapod_controller_2s/README.md) | Simpler hand-soldered version: two 18650 cells in series, LM2596 5 V, no charger. |
| [hexapod_controller_2s_neo/](hexapod_controller_2s_neo/README.md) | The smallest 2-cell version (81 × 71.1 mm), all parts on the top side, with 14 NeoPixels (centred ring + one per servo), TPS565208 5 V, JST and screw-terminal battery inputs. Needs its own mounting holes in the frame. |
| [hexapod_legs_pcb/](hexapod_legs_pcb/README.md) | Optional: the six legs as FR4 parts instead of printed. |
| [hexapod_plates_pcb/](hexapod_plates_pcb/README.md) | Optional: the two frame plates as one FR4 board instead of printed. |
| [mechanical/](mechanical/BUILD.md) | Frame: STL, STEP and DXF files, the assembly STEP, Tinkercad files, and the FreeCAD scripts that make them. |
| [firmware/](firmware/README.md) | Arduino sketch: tilt-and-swing gait, Wi-Fi control page, servo calibration. |
| [robot_3d/](robot_3d/index.html) | 3D viewer of the robot walking. Open `index.html` in a browser; it works offline. |
| [generator/](generator/) | Python scripts that generate the schematic and boards, and export the order files. |
| [ORDERING.md](ORDERING.md) | What to order: PCBs, assembly, parts you solder, shopping list. |

## Build it

1. **Order the board:** follow [ORDERING.md](ORDERING.md). JLCPCB can assemble the surface-mount parts.
2. **Print the fit test, then the frame:** follow [mechanical/BUILD.md](mechanical/BUILD.md). It also covers the hardware and the assembly.
3. **Flash and calibrate:** follow [firmware/README.md](firmware/README.md).

## Regenerating

You only need these if you change the design.

| Tool | Used for |
|---|---|
| KiCad 9 (`kicad-cli` and its Python module) | board generation, checks, Gerbers |
| Freerouting 2.6 | rerouting the board |
| FreeCAD 1.x (`freecad.cmd`) | the frame, PCB legs and plates |
| Arduino-ESP32 core 3.1.3 | the firmware |

- **Frame** (all STL, STEP, DXF files and the viewer data):
  ```bash
  mechanical/src/build.sh
  ```
- **Board order files:**
  ```bash
  generator/export.sh hexapod_controller hexapod_controller
  ```
- **PCB legs and plates:** see [hexapod_legs_pcb/README.md](hexapod_legs_pcb/README.md) and [hexapod_plates_pcb/README.md](hexapod_plates_pcb/README.md).

## Status

The boards pass KiCad's design-rule checks, the frame has no part collisions over the swept leg range in CAD, and the firmware compiles. None of it has been built or run on real hardware yet.
