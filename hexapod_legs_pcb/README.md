# Hexapod legs as PCBs

An optional replacement for the hexapod's 3D-printed legs, made from plain FR4 (1.6 mm) with no electrical circuit. One 100 × 72.5 mm board holds five pieces, joined by break-off tabs:

| Piece | Becomes |
|---|---|
| Corner arm A + corner arm B | the arm on the corner servo's horn (glued pair, 3.2 mm) |
| Corner blade | the strut from the arm down to the foot, soldered into the arm |
| Middle leg A + middle leg B | one middle lift leg (glued pair, 3.2 mm) |

As with the quadruped femur, **layer A** has the servo horn's shape cut right through it: A is 1.6 mm, the same as the horn, so it acts as the horn pocket. **Layer B** covers the horn and has a hole to reach the horn screw.

![top](fab/hexapod_legs_pcb_top.png)

## Order

- Upload `fab/hexapod_legs_pcb_gerbers.zip`: 2 layers, **1.6 mm**, no assembly. Any solder-mask colour works.
- Order **5 boards**. That gives 5 corner legs (you need 4) and 5 middle legs (you need 2).
- Surface finish: HASL or ENIG, since the copper pads get soldered.
- There's no circuit. The copper pads are only solder joints, so tell the fab it's a mechanical part if they ask.

## How the corner leg goes together

The corner leg is L-shaped: a flat arm on the horn, plus a blade going down to the foot.
- **Arm:** the blade's tab passes through a slot in the glued arm.
- **Joint:** it's soldered on both sides to bare copper pads.
  - **Underneath:** pads on B's outer face meet pads on the blade's shoulder.
  - **On top:** pads on A's outer face meet the copper on the tab's end.
- **Strength:** a soldered right-angle joint between two boards is strong enough for this load. It's the classic way to join PCBs at 90°.
- **Blade loads:**
  - **Body weight:** the blade carries it in its own plane, where it's stiff.
  - **Sideways walking force:** this pushes across the blade, but it's under 1 N per leg. My estimate for the blade's bend at the foot is about 0.3 mm.

## Assembly

1. **Separate the pieces:** snap them apart at the mouse bites, then sand the stubs flat.
2. **Corner arm:**
   - Glue A and B together with epoxy or thin CA, over the whole face: bare faces together, copper pads facing out, slots and horn ends lined up.
   - Before the glue sets, push the blade through the slot to keep A and B aligned.
3. **Blade:**
   - Push its tab through the slot from B's side, until the shoulder sits flat on B and the tab end is flush with A's outer face.
   - Hold it square to the arm with a set square or a block.
4. **Solder:**
   - Tin all the pads, then run a solid fillet along each joint: both faces of the blade against B's pads, and the tab end against A's pads.
   - Use a hot iron (about 350 °C) with a wide tip: the pads are large.
5. **Middle leg:** glue A and B together the same way, without solder.
6. **Horns:** each horn drops into layer A's cut-out. Drill 1.5 mm through two of the horn's holes and through both layers, then fasten with small screws and nuts, as with the printed legs.

## Fit

The robot CAD has this variant, `Hex('pcb')` in `mechanical/src/robots.py`. I ran the same leg-motion sweep as the main build (corner and middle servos each ±30°), and no parts clash. The feet are at the same height as with printed legs. The solder fillets on A's outer face sit more than 19.5 mm from the shaft, outside the servo body's swing. The firmware needs no change.

`corner_leg_pcb.step` and `mid_leg_pcb.step` are the assembled legs in their servo-output frames, for checking in CAD.

## Regenerating

After changing the leg or horn sizes in `mechanical/src/`:
```bash
cd mechanical/src && freecad.cmd hex_legs_pcb.py
```
```bash
cd ../.. && python3 generator/hex_legs_board.py
```
The first command rebuilds the panel outline: add `--nest` to search again for how the two middle legs fit together. The second rebuilds the KiCad board, Gerbers, zip and renders, using the shared `generator/mech_board.py`.
