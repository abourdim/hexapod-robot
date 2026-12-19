# Ordering: boards, parts and shopping list

The controller board (rev B, ESP32-C3 Super Mini) is routed and passes KiCad's electrical and design-rule checks with no errors. Its order files are in `hexapod_controller/fab/`:

| File | What it is for |
|---|---|
| `hexapod_controller_gerbers.zip` | the bare PCB (copper, mask, silkscreen, outline, drill) |
| `hexapod_controller_jlc_bom.csv` | JLCPCB assembly BOM, with an LCSC part number on every line |
| `hexapod_controller_jlc_cpl.csv` | JLCPCB pick-and-place positions for those parts |
| `hexapod_controller_hand_solder.csv` | through-hole parts you solder yourself |
| `hexapod_controller_bom.csv`, `_schematic.pdf`, `.step`, `_3d_top.png` | full BOM, schematic, 3D model, preview |

The LCSC numbers were checked on jlcpcb.com/parts on **2026-12-15**, and the battery and IP5306 parts on **2026-12-18** (stock changes daily). They are also stored in each schematic symbol's `LCSC` field, and `generator/lcsc.py` holds the table.

## 1. PCB order (JLCPCB or similar)

- Upload `hexapod_controller_gerbers.zip`. 2 layers, 1.6 mm, HASL or ENIG, any colour.
- Copper: 1 oz. The servo rail is limited to the IP5306's 2.1 A.
- Assembly: top side only. Upload `hexapod_controller_jlc_bom.csv` and `hexapod_controller_jlc_cpl.csv`.
- In JLCPCB's placement preview, check the rotation of the polarised and multi-pin parts before you confirm: electrolytic capacitors, LEDs, SOT-23 and SO-8 chips, the USB-C socket. Rotation offsets between KiCad and JLCPCB are common and they fix them on request.

Extended parts (JLCPCB charges a small loading fee for each), 9 in all:
- 470 µF capacitor
- green LED
- USB-C socket (6-pin, charging only)
- DW01A battery protection and 8205A dual MOSFET
- IP5306 charger and boost
- 1 µH inductor
- DMP2022LSS MOSFET
- AP2112K regulator

The AO3401A and 2N7002 MOSFETs and the 2 Ω and 100 Ω resistors are basic parts.

### Stock notes (2026-12-15)

| Part | Note |
|---|---|
| IP5306 (U1, C181692) | Power-bank chip, same circuit as the pwr_18650_ip5306 board and the quadruped: USB-C charger (up to 2.1 A) and 5 V boost (up to 2.1 A) that run at the same time. About 29,000 in stock (2026-12-18). Its boost turns off after 32 s under about 45 mA; the firmware turns it back on through Q5 and the KEY pin. |
| Sunlord SMNR6045-1R0M (L1, C135299) | 1 µH, 6 × 6 mm, as on the power board. About 790 in stock (2026-12-18). |
| AP2112K-3.3 (C23380830) | The genuine Diodes part is out of stock at JLCPCB; the BOM uses the TECH PUBLIC drop-in clone. |
| DMP2022LSS-13 (Q1, C154919) | Reverse-battery P-MOSFET specified at low gate drive (22 mΩ at −2.5 V): its gate only ever sees the cell voltage. |
| DW01A (U2, C351410) + 8205A (Q2, C5148694) | Cell protection in the minus lead, as on the power board: cuts off above 4.30 V, below 2.5 V (back on at 2.9 V), above about 3 A and on a short. |
| Current | All six servos share one 5 V rail, up to the IP5306's 2.1 A. At that output the cell supplies about 3.2 A: right at the DW01A's ~3 A trip and well over the JST PH's 2 A rating. Hard servo peaks may cut the cell until the load drops. Use the J12 terminal when the robot walks. |
| AO3401A (Q3, C15127) + 2N7002 (Q4, Q5, C8545) | Q3 switches the IP5306's 5 V onto the servo rail when the firmware sets SERVO_EN (via Q4). Q5 presses the IP5306's KEY for the firmware: an open-drain switch, so KEY stays released when SW1 is OFF and the ESP32 is unpowered. |
| HRO TYPE-C-31-M-17 (J2, C283540) | 6-pin power-only USB-C for charging, same part as the power board. Programming stays on the Super Mini's own USB-C. |
| 470 µF electrolytics | Rubycon 16TZV470M8X10.5 (C88736, 16 V) for both 470 µF positions. |
| 18650 holder (BT1) | On the board's rear strip: any one of MYOUNG BH-18650-A1AJ006 (C5290175), MYOUNG BH-18650-A1BJ033 (C49215505) or MPD BH-18650-PC (C5339083): the board's universal footprint has a 3.0 × 6.0 mm plated slot at each end that takes the pins of all three. The board grew from 84 × 76 to 84 × 100 mm to carry it. Its leads run up the bottom layer to J1 and J12, about 55 mΩ for both together, so about 0.17 V is lost at the 3.2 A peak (0.05 V at 1 A). Pad 1 (left end, marked +) is +. The A1AJ006 has a coil spring at its − end: put that end at the − mark (pad 2). The other two holders are symmetric. |

### Optional: PCB legs

[hexapod_legs_pcb/](hexapod_legs_pcb/README.md) replaces the six printed legs. Order 5 boards, 1.6 mm, HASL or ENIG, no assembly: that's 5 corner legs (4 needed) and 5 middle legs (2 needed). The corner legs are soldered together, so you also need solder and a hot iron.

### Optional: PCB frame plates

[hexapod_plates_pcb/](hexapod_plates_pcb/README.md) replaces the two printed plates: one 164 × 194 mm board, 1.6 mm, no assembly. The minimum order is 5 boards; you need 1. The corner servos then need 8 × M2 × 8 bolts and nuts, and the middle brackets M3 × 5 screws instead of M3 × 6.

### Alternative: the 2-cell hand-solder board

[hexapod_controller_2s](hexapod_controller_2s/README.md) is a simpler version of the controller board for hand soldering: two 18650 cells in series, an LM2596 for the 5 V, no charger and no protection IC. Order only the bare PCB from its `fab/` folder; its README has the parts list. The rest of this page is for the 1-cell board.

## 2. Parts you solder yourself

| Part | Qty | Source |
|---|---|---|
| ESP32-C3 Super Mini | 1 | any seller, comes with male pin strips |
| 1 × 8 female header, 2.54 mm, 8.5 mm tall (Super Mini socket) | 2 | LCSC C27438 |
| 1 × 3 male header, 2.54 mm (servo plugs) | 6 | LCSC C32713269 or C49257 |
| 1 × 4 male header (AUX I2C) | 1 | LCSC C32713270 |
| JST PH 2-pin socket, right angle, S2B-PH-K (J1, battery) | 1 | same part as on the pwr_18650_ip5306 board |
| 2-pin screw terminal, 2.54 mm, Phoenix MPT 0,5/2-2,54 (J12, battery, alternative to J1) | 1 | same part as on the pwr_18650_ip5306 board |
| SK12D07VG4 slide switch (SW1, on/off) | 1 | same part as on the pwr_18650_ip5306 board |
| 18650 holder (BT1) | 1 | Any one of LCSC C5290175 (MYOUNG BH-18650-A1AJ006), C49215505 (MYOUNG BH-18650-A1BJ033) or C5339083 (MPD BH-18650-PC) |

## 3. Everything else

| Item | Qty |
|---|---|
| SG90 servo (with horns and screws) | 6 |
| 18650 Li-ion cell | 1 cell, rated for at least 5 A continuous, in the board's holder (BT1), + toward the + mark. J1 (JST PH) and J12 (terminal) are for an outside cell or pack instead: **pin 1 / + is the right-hand pin** of both, marked on the board. Use one source at a time: take the cell out of BT1 before you plug anything into J1 or J12. The JST PH is rated 2 A, so prefer the terminal (6 A) for an outside pack. |
| Battery charger | none: the board charges the cell over its USB-C (J2) |
| M3 × 20 female-female standoffs + M3 × 6 screws (plates) | 6 + 12 |
| M3 heat-set inserts (M3 × 4, 4.0 mm hole) + M3 × 6 screws (middle brackets) | 8 + 8 |
| M3 × 10 standoffs + M3 × 6 screws (board) | 4 + 8 |
| PLA or PETG filament (or 3 mm acrylic/plywood for the two plates) | under 150 g |
| USB-C cable (programming and charging) | 1 |

Printed parts, plate DXFs and the assembly steps are in [mechanical/BUILD.md](mechanical/BUILD.md); firmware and calibration are in [firmware/README.md](firmware/README.md).

## Regenerating the order files

Everything comes from the scripts in `generator/`. After changing a design file, rebuild the schematic and netlist, the board (rerouting it if needed), then run:

```bash
generator/export.sh hexapod_controller hexapod_controller
```
