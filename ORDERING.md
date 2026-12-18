# Ordering: boards, parts and shopping list

The controller board (rev B, ESP32-C3 Super Mini) is routed and passes KiCad's electrical and design-rule checks with no errors. Its order files are in `hexapod_controller/fab/`:

| File | What it is for |
|---|---|
| `hexapod_controller_gerbers.zip` | the bare PCB (copper, mask, silkscreen, outline, drill) |
| `hexapod_controller_jlc_bom.csv` | JLCPCB assembly BOM, with an LCSC part number on every line |
| `hexapod_controller_jlc_cpl.csv` | JLCPCB pick-and-place positions for those parts |
| `hexapod_controller_hand_solder.csv` | through-hole parts you solder yourself |
| `hexapod_controller_bom.csv`, `_schematic.pdf`, `.step`, `_3d_top.png` | full BOM, schematic, 3D model, preview |

The LCSC numbers were checked on jlcpcb.com/parts on **2026-12-15**, and the 62 kΩ resistor on 2026-12-18 (stock changes daily). They are also stored in each schematic symbol's `LCSC` field, and `generator/lcsc.py` holds the table.

## 1. PCB order (JLCPCB or similar)

- Upload `hexapod_controller_gerbers.zip`. 2 layers, 1.6 mm, HASL or ENIG, any colour.
- Copper: 1 oz works, but 2 oz is worth it: six stalled SG90s draw about 4 A through the servo pours.
- Assembly: top side only. Upload `hexapod_controller_jlc_bom.csv` and `hexapod_controller_jlc_cpl.csv`.
- In JLCPCB's placement preview, check the rotation of the polarised and multi-pin parts before you confirm: electrolytic capacitors, diodes, LEDs, SOT-23 and QFN chips. Rotation offsets between KiCad and JLCPCB are common and they fix them on request.

Extended parts (JLCPCB charges a small loading fee for each), 7 in all:
- 470 µF capacitor
- green LED
- 4.7 µH inductor
- 6.8 µH inductor
- AO4407A MOSFET
- TPS565208 regulator
- AP63200WU regulator

### Stock notes (2026-12-15)

| Part | Note |
|---|---|
| AP63203WU (3.3 V) | Out of stock everywhere. The board uses **AP63200WU** (C2071868, same pinout) with a 75 k / 24 k divider for 3.30 V, a 100 pF feed-forward capacitor and a 6.8 µH inductor, as the Diodes datasheet recommends. |
| TPS565208 (C2650336) | 438 in stock: fine for prototypes. |
| 470 µF electrolytics | Rubycon 16TZV470M8X10.5 (C88736, 16 V) for every 470 µF position. |
| 62 kΩ (R4, R6, C23221) | Sets both servo rails to 5.47 V. The TPS565208 switches on at most ~85 % of the time, so 5.47 V stays regulated down to about 6.7 V of battery; the earlier 5.9 V (68 kΩ) dropped out below ~7.2 V. A "preferred" extended part: JLCPCB loads it without the extended-part fee. |

### Optional: PCB legs

[hexapod_legs_pcb/](hexapod_legs_pcb/README.md) replaces the six printed legs. Order 5 boards, 1.6 mm, HASL or ENIG, no assembly: that's 5 corner legs (4 needed) and 5 middle legs (2 needed). The corner legs are soldered together, so you also need solder and a hot iron.

### Optional: PCB frame plates

[hexapod_plates_pcb/](hexapod_plates_pcb/README.md) replaces the two printed plates: one 164 × 194 mm board, 1.6 mm, no assembly. The minimum order is 5 boards; you need 1. The corner servos then need 8 × M2 × 8 bolts and nuts, and the middle brackets M3 × 5 screws instead of M3 × 6.

## 2. Parts you solder yourself

| Part | Qty | Source |
|---|---|---|
| ESP32-C3 Super Mini | 1 | any seller, comes with male pin strips |
| 1 × 8 female header, 2.54 mm, 8.5 mm tall (Super Mini socket) | 2 | LCSC C27438 |
| 1 × 3 male header, 2.54 mm (servo plugs) | 6 | LCSC C32713269 or C49257 |
| 1 × 5 male header (AUX) | 1 | LCSC C32713271 |
| XT30 PCB plug, right angle (Amass XT30PW-M) | 1 | LCSC C431092 (an XT30PW-M variant; plain XT30PW-M is out of stock) or a hobby shop |

## 3. Everything else

| Item | Qty |
|---|---|
| SG90 servo (with horns and screws) | 6 |
| LiPo battery with XT30 plug | 2S, 800–1000 mAh, max 80 × 36 × 18 mm |
| Battery charger | 2S balance charger |
| M3 × 20 female-female standoffs + M3 × 6 screws (plates) | 6 + 12 |
| M3 heat-set inserts (M3 × 4, 4.0 mm hole) + M3 × 6 screws (middle brackets) | 8 + 8 |
| M3 × 10 standoffs + M3 × 6 screws (board) | 4 + 8 |
| Velcro strap, 10 mm | 1 |
| PLA or PETG filament (or 3 mm acrylic/plywood for the two plates) | under 150 g |
| USB-C cable (programming) | 1 |

Printed parts, plate DXFs and the assembly steps are in [mechanical/BUILD.md](mechanical/BUILD.md); firmware and calibration are in [firmware/README.md](firmware/README.md).

## Regenerating the order files

Everything comes from the scripts in `generator/`. After changing a design file, rebuild the schematic and netlist, the board (rerouting it if needed), then run:

```bash
generator/export.sh hexapod_controller hexapod_controller
```
