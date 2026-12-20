# hexapod_controller_2s_neo: 2-cell version with NeoPixels, for hand soldering

The 2-cell hexapod controller with **14 NeoPixels**: a centred ring (1 in the middle, 7 around it) and **one beside each servo connector**. It also has battery connectors on the top edge and a stronger 5 V supply, and it is the **smallest and lightest** of the controllers (rev C), with **every part on the top side**. Like the other 2-cell board it has **no charger and no cell protection IC**: you charge the cells outside the robot.

The other boards ([hexapod_controller](../hexapod_controller/), [hexapod_controller_2s](../hexapod_controller_2s/)) are unchanged: pick one.

![top](fab/hexapod_controller_2s_neo_3d_top.png)

| | hexapod_controller_2s | This board |
|---|---|---|
| NeoPixels | none | **14**: ring of 8 + one per servo |
| Battery input | 2 holders on the board | 2 holders, **JST PH or screw terminal** |
| Reversed battery | no protection | **blocked by Q1** (AO3401A) |
| 5 V | LM2596S-5.0, up to 3 A | **TPS565208, up to 5 A** (small inductor) |
| On/off | SW1 → LM2596 ON/OFF | SW1 → TPS565208 EN |
| Size | 84 × 122.5 mm | **81 × 71.1 mm** |
| Bare PCB weight (calculated) | about 34 g at 1.6 mm thick | **about 11 g** at 1.0 mm thick, with two cut-outs under the cells |
| Mounting holes | as the frame | **different**, see [Mounting](#mounting) |

## Circuit

- **Battery:** BT1 and BT2 in series, the JST PH (J10) and the screw terminal (J11) are all wired in parallel. **Use only one of them at a time**: never plug a pack in while cells are in the holders. On J10 and J11, + is the right-hand pin (marked on the board). Check your pack's lead before plugging it in: JST PH leads are sold in both polarities.
- **Reverse protection:** Q1 passes the battery on only when it is the right way round.
- **TPS565208 (U1):** 5.02 V, set by R18 51 kΩ and R19 9.1 kΩ. 4.7 µH inductor (L1), 220 µF + 2 × 10 µF at the input, 2 × 22 µF + 470 µF on the 5 V rail. It holds 5 V down to about 6.2 V on the pack (calculated).
- **On/off:** SW1 in its ON position connects the EN pin to the battery; R1 pulls it down otherwise. The switch carries no power.
- **NeoPixels:** XL-5050RGBC-2812B (WS2812B type), one data chain from **IO20** through R20. Order: LED1 ring centre, LED2–8 ring clockwise, LED9–11 servos S1–S3, LED12–14 servos S6–S4. LED1 runs from 5 V through D1 (about 4.3 V), so it reads the ESP32's 3.3 V data reliably and passes it on at a higher level. All 14 at full white take about 0.85 A; the firmware limits them to a quarter of that.
- **Everything else** (Super Mini socket, AUX I2C header, servo pins, battery sense VBAT / 3 on IO4) is as on hexapod_controller_2s.

## Layout

The two holders set the width and more than half of the length. Everything else is in the 28 mm in front of them:

- **Top edge:** screw terminal, JST PH, switch, and the Super Mini's USB-C.
- **Centre:** the NeoPixel ring. LED2 points straight ahead. Each LED's capacitor is between it and the next one.
- **Right:** the Super Mini, plugged into female headers with **the 3.3 V regulator and 9 small parts underneath it**. Nothing is under its antenna end.
- **Left:** the 5 V supply. Q1 is between C3 and the ring.
- **Side edges:** servo headers S1–S3 (left legs) and S4–S6 (right legs), front to back, each with its NeoPixel beside it. Every header has − towards the front, + in the middle, S towards the back.
- **Back:** no parts.

## Mounting

Five points, in mm from the top-left corner of the board, seen from above with the connectors at the top:

| Point | Screw | x | y |
|---|---|---|---|
| H1 (front) | M2.5, head up to 4.6 mm | 50.8 | 3.0 |
| BT1 screw holes | M3 countersunk | 12.6 and 68.4 | 38.8 |
| BT2 screw holes | M3 countersunk | 12.6 and 68.4 | 60.3 |

- **Use holders with screw holes:** C49215505 (MYOUNG A1BJ033) or C5339083 (MPD). The C5290175 (A1AJ006) has none, so with it only H1 holds the board.
- The M3 screws go through the holder and the board, with their heads under the cell: check that the cell still sits flat.
- **The frame's top plate needs new holes:** this board does not fit the holes of the current one.

## Order and build

1. **Bare PCB:** upload `fab/hexapod_controller_2s_neo_gerbers.zip` to JLCPCB or similar (2 layers, **1.0 mm thick: choose it when ordering**, the default is 1.6 mm). No assembly.
2. **Parts:** `fab/hexapod_controller_2s_neo_bom.csv` lists every part with an LCSC number. Parts that are not in the workshop stock list (`00_inventory`, checked 2026-12-20):

   | Part | LCSC |
   |---|---|
   | TPS565208DDCR, TSOT-23-6 (U1) | C2650336 |
   | 4.7 µH inductor, Bourns SRP7028A-4R7M (L1) | C840529 |
   | 220 µF 16 V electrolytic, 6.3 × 7.7 mm (C1) | C3342 |
   | 18650 holder (BT1, BT2) | ×2, any one type: C5290175 (MYOUNG A1AJ006), C49215505 (MYOUNG A1BJ033) or C5339083 (MPD BH-18650-PC). The footprint takes all three, but only the last two have the screw holes used for [mounting](#mounting). |

   Plus the headers (servo 1 × 3, AUX, Super Mini 2 × 1 × 8 female) and the Super Mini itself.
3. **Solder order:**
   1. U1 (TPS565208) while the board is still empty and flat; check its pins for bridges.
   2. U2 and the small parts around it (C4–C6, R3, R5, R6, R8–R10): they end up **under the Super Mini**.
   3. Q1, D1, then the other resistors and capacitors, L1 and the electrolytics (+ is marked). The capacitor beside each NeoPixel has no printed name: they are C21–C34, **all 100 nF**. Solder them before the LEDs, which leave little room for the iron. The names R16 and J1 are printed under the edge of the front holder: R16 is the one below D2.
   4. **Test the 5 V before going on:** solder SW1 and J11, then with a current-limited supply at 7.4 V on the screw terminal and SW1 ON, measure 5.0 V across C3 and 3.3 V across C5. Do it before the Super Mini covers C5.
   5. **The NeoPixels.** The cut corner of the LED is GND; pin 1 (5 V) is the opposite corner, marked with a white dot. Use an iron at about 300 °C and no more than 2–3 s per pad: these LEDs are easily damaged by heat.
   6. The JST connector, the headers, the Super Mini's female headers (the usual 8.5 mm high ones, so that it clears the parts below), and the two holders last.
4. **Before the first cells go in:** check each holder's polarity: pad 1 (marked +) is +, and an A1AJ006's spring end goes at the − mark.
5. **Firmware:** flash `firmware/hexapod` with `NEOPIXELS` set to 1. The [firmware README](../firmware/README.md#neopixels) lists what the colours mean.

## Things to know

- **No cell protection:** only the firmware stops the cells from running flat: it cuts the servos below 6.8 V (3.4 V per cell). **Switch off as soon as the low-battery warning shows** and recharge. Use two cells of the same type and charge level.
- **Current:** Q1 is rated 4.2 A. That covers the regulator's full 5 A at 5 V (about 3.7 A from a 7.4 V pack), but Q1 gets hot if that lasts.
- **Frame:** see [Mounting](#mounting). The back has no parts, but the cut pins of the headers, connectors and holders stick out: use standoffs.
- **Thin board:** 1.0 mm flexes more than 1.6 mm. Hold the board by its edges when you push cells in or plug servos.

## Checks

ERC 0 errors and 0 warnings. DRC 0 errors and 0 unconnected pads, and the board matches the schematic. The 14 remaining DRC warnings are 13 printing ones (outlines of parts that reach the board edge or touch a pad) and a 0.06 mm track end beside LED2 that does nothing. **Not built or tested on hardware.**

## Regenerating

From `generator/` (variant `hexa2s_neo`), the same steps as the other boards, then:

```bash
generator/export_hand.sh hexapod_controller_2s_neo hexapod_controller_2s_neo
```
