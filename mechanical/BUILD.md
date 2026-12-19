# Hexapod: mechanical build guide

A six-legged frame for 6 SG90 micro servos (4 corner swing legs + 2 middle lift legs), carrying the `hexapod_controller` board (ESP32-C3 Super Mini, IP5306 charger and 5 V boost) and one 18650 cell.

Every part can be 3D printed. The two body plates can instead be laser-cut from 3 mm acrylic or plywood, or ordered as PCBs ([hexapod_plates_pcb/](../hexapod_plates_pcb/README.md)), and the legs can be PCBs too ([hexapod_legs_pcb/](../hexapod_legs_pcb/README.md)).

## Folder layout

```
mechanical/
  fit_test/        fit_test.stl - print this first
  hexapod/         stl/ (print-ready, already oriented), step/, dxf/ (plates), hexapod_assembly.step, tinkercad/
  src/             FreeCAD scripts: cadlib.py (SG90 + horn sizes), robots.py (the frame), build.sh,
                   hex_legs_pcb.py and hex_plates_pcb.py (PCB legs and plates)
  build_report.json  clearance and geometry results of the last build
```

The assembly STEP file includes the servos, battery and the real KiCad board at their mounting positions, so you can open it in FreeCAD/Fusion and check everything together.

## The ESP32-C3 Super Mini

The board takes a plug-in ESP32-C3 Super Mini (22.5 × 18 mm, USB-C) instead of a soldered module.

- **Sockets:** solder two 1 × 8 female headers (2.54 mm, 8.5 mm tall) into the board at U4. Solder the male pin strips that come with the Super Mini to the Super Mini itself. You can also solder it straight onto the board.
- **Orientation:** plug it in with its parts facing up and its USB-C at the board edge. Before the first power-up, check that the pin printed **5V** on the underside of your Super Mini lands on the **5V** label printed on the board. The board labels match the print on the Super Mini's underside. Some pinout drawings online are mirrored, so trust the print on your own board: plugged in reversed, the 3.3 V and 5 V supplies land on GPIO pins.
- **Height:** the Super Mini stands about 13 mm above the board, and its USB-C plug needs the board edge clear.
- **Programming:** always through the Super Mini's own USB-C. Its blue LED (GPIO8), BOOT (GPIO9) and RESET buttons replace the ones on the old board.
- **Power:** the board's 3.3 V regulator feeds the Super Mini's 3V3 pin, and its 5V pin is not connected. The board's own 6-pin USB-C (J2) is for charging only; programming goes through the Super Mini.
- **Battery:** the 18650 holder (BT1) sits on the board's rear strip. J1 and J12 are for an outside cell or pack instead. Use one source at a time.
- **Top edge:** all the plugs and the switch are on the same edge as the Super Mini's USB-C. From left to right: SW1 on/off switch, J12 battery terminal, J1 battery JST, Super Mini USB-C, J2 charging USB-C.
- **On/off switch (SW1):** ON turns on the 3.3 V regulator, and the firmware then switches the servo rail. OFF turns off the logic and the servo rail; the IP5306 stays on the cell, so USB-C still charges it with the robot off. The four green LEDs along the bottom edge show the charge level. Before first use, check with a meter which slider position connects the middle pin to the right-hand pin (that is ON); the silkscreen assumes the right-hand position.

Firmware with Wi-Fi control and a calibration page is in [firmware/](../firmware/README.md). Board ordering and the full shopping list are in [ORDERING.md](../ORDERING.md).

**Pin map for firmware:**

| GPIO | Use |
|---|---|
| 0 | S4 PWM |
| 1 | S5 PWM |
| 2 | I2C SDA (AUX, 4.7 k pull-up) |
| 3 | IP5306 5 V sense (VBOOST × 68/168) |
| 4 | battery sense (VBAT / 2) |
| 5 | S1 PWM |
| 6 | S2 PWM |
| 7 | S3 PWM |
| 8 | Super Mini LED |
| 9 | BOOT button, I2C SCL (AUX, 4.7 k pull-up) |
| 10 | servo power enable |
| 20 | IP5306 KEY (high = press, through Q5) |
| 21 | S6 PWM |

## 1. Print and measure the fit test first

SG90 clones vary by a few tenths of a millimetre, and horn shapes vary a lot. `fit_test.stl` is two small pieces:

- a 3 mm plate with the servo cut-out and the two tab pilot holes: the servo should slide in with no force, tabs flat on the plate;
- a pad with the horn pocket: your single-arm horn should drop in flat and not rotate.

If either is off, edit the values at the top of `src/cadlib.py` (`SG90_L`, `SG90_W`, `SG90_BASE`, `SG90_HOLE_PITCH`, `HORN_R1`, `HORN_R2`, `HORN_LEN`, `HORN_T`, `FIT`, `POCKET_FIT`) and rebuild:

```bash
./src/build.sh
```

The build re-runs the clearance check and rewrites every STL, STEP, DXF and the viewer data. Add `--sweep` to also run `clearance_sweep.py`, the finer sweep that also covers the PCB legs and plates.

## 2. Printing

- PLA or PETG, 0.2 mm layers, 4 perimeters, 30–40 % infill. Legs and brackets benefit from PETG.
- The STLs are already oriented flat with no supports needed. The corner leg prints on its side, so its layers run along the leg.
- Horn screws: the pockets key the horn but have no screw holes, because hole positions differ between horn brands. Put the horn in its pocket, drill 1.5 mm through two of the horn's own holes into the part, and fasten with the small screws from the servo bag. The centre hole lets you reach the horn screw.

## 3. Laser-cut plates (optional)

`dxf/*_3mm.dxf`: units are mm, all lines are cut lines. In the laser version, the servo-tab holes are 2.2 mm for M2 bolts and nuts. The printed version has 1.7 mm self-tapping pilots, because self-tapping screws crack acrylic.

## 4. Assembly

**How it walks with 6 servos:** a leg with one servo can only retrace the same path forward and back, so it cannot both swing and lift. Instead, the four corner legs swing fore and aft (yaw), and the two middle legs rock up and down.
- Pushing the left middle leg down 20° tilts the body about the right corner feet. That lifts the left corner feet by about 12 mm.
- The lifted corners swing forward while the grounded right corners push back. Then mirror the sequence.
- The middle feet slide a little during each step, so give them a smooth tip. Put rubber or TPU caps on the corner feet only.

Gait cycle:
1. Left middle leg down 20°, right middle leg up 20°.
2. Left corners swing forward 22° while right corners swing back 22°.
3. Right middle leg down, left middle leg up.
4. Right corners swing forward while left corners swing back.

**Parts:** bottom plate, top plate, 2 × middle bracket, 4 × corner leg, 2 × middle leg. The legs can also be made as PCBs instead of printed: see [hexapod_legs_pcb/](../hexapod_legs_pcb/README.md). So can the two plates: see [hexapod_plates_pcb/](../hexapod_plates_pcb/README.md), which also lists the screw changes.

**Hardware:**
- 6 × SG90.
- 6 × M3 × 20 F-F standoffs between the plates, with 12 × M3 × 6 screws.
- 8 × M3 heat-set inserts (M3 × 4, 4.0 mm hole) and 8 × M3 × 6 screws for the middle brackets.
- 4 × M3 × 10 standoffs and 8 × M3 × 6 screws for the board.
- ESP32-C3 Super Mini and 2 × 1 × 8 female headers (8.5 mm).
- Servo screws.
- One 18650 cell for the board's holder (see [ORDERING.md](../ORDERING.md)).

**Assembly**
1. Push each corner servo up through its bottom-plate cut-out from below. The body goes inside the plate gap, the tabs sit against the underside, and the shaft points down. Screw it in.
2. Melt the heat-set inserts into the middle brackets. Fit the middle servos with the shaft along the body, toward the centre of the robot, and screw each bracket under the bottom plate from above.
3. Solder one 18650 holder (BT1: MYOUNG A1AJ006 or A1BJ033, or MPD BH-18650-PC) onto the board's rear strip, its + end at the + mark (the A1AJ006's spring end at the − mark), and trim its pins flush underneath. Fit the plate standoffs and top plate, then the board on four M3 × 10 standoffs, with the Super Mini's USB-C facing forward and the holder at the rear. None of the three holders has a centre hole, so leave out the fifth standoff under the holder's centre hole: the four corner standoffs carry the board. Then put the cell in.
4. Centre the servos, then fit the horns:
   - corner legs pointing 40° forward/backward of straight out;
   - middle legs with both feet at the same height as the corner feet.

**Servo channels:**

| Channel | Leg | Channel | Leg |
|---|---|---|---|
| S1 | front-left (swing) | S4 | front-right (swing) |
| S2 | middle-left (lift) | S5 | middle-right (lift) |
| S3 | rear-left (swing) | S6 | rear-right (swing) |

**Geometry:**
- Feet 55 mm below the bottom plate.
- Corner feet about 102 × 82 mm from the centre.
- Middle feet at 95 mm.
- ±25° of corner swing moves a foot about 38 mm.
- The middle foot drops 12.8 mm at −20° and rises 18 mm at +20° (exact values are in `build_report.json`).

## 5. What was checked, and what was not

- **Checked by the build script:**
  - every part is a valid closed solid;
  - no part overlaps another anywhere in the swept range: corner and middle servos ±30°. `src/clearance_sweep.py` repeats the sweep in finer steps for the printed legs and for the PCB legs and plates;
  - plate holes keep at least 4.9 mm of material between them;
  - the PCB mounting holes match the top plate.
- **Not checked:**
  - real SG90 dimensions: the model uses typical published values, so print the fit test;
  - horn screw positions;
  - actual walking.

  Torque is only estimated. Expect about 0.7 kg·cm at the middle leg, against about 1.8 kg·cm for an SG90. The rough all-up mass is 210–230 g.
- **Power:** the IP5306's 5 V boost feeds all six servos (about 5.1 V, up to 2.1 A in total), inside the SG90's 4.8–6 V range.
