# Power Strip Mount

Holds the Utilitech UTPBUC032 strip on the nightstand's back panel with the cord pointing down. Separate from the dock; it lives here because it is part of the same bedside setup.

**How it holds:** a shelf and shallow cup catch the cord end, and two snap ears catch the top. The strip rests on its own rubber feet against the plate. Nothing covers an outlet, the switch, the lights, or the USB ports.

## Files

| File | Use |
|---|---|
| `out/fitcheck_cup.stl`, `out/fitcheck_ears.stl` | Print these first (18 g and 14 g) |
| `out/strip_mount.stl` | The full mount, 53 g of PETG |
| `out/strip_mount.step` | Same part for any CAD program |
| `out/drawings.png` | Front, side and angle views; the strip is the blue outline |
| `settings.py` | Every dimension, with your measurements labelled A to P |
| `build.py`, `check_and_render.py` | Rebuild and re-check: `../.venv/bin/python build.py` |

## Print settings (Bambu Studio)

- PETG, 0.2 mm layers, 4 walls, 25% infill.
- Flat back plate on the bed, as the file loads.
- Supports on (tree, normal). They are only needed under the small catches, which overhang 1.5 to 2 mm.

## Checks run

| Check | Result |
|---|---|
| One valid solid | Pass |
| Strip seated: collisions | 0 mm3 |
| Strip leaned 1 and 2 degrees and lowered in: collisions with the cup | 0 mm3 |
| Same check with the cup made 1 mm too shallow | Caught (87 mm3), so the check can fail |
| Cup wall below lowest side outlet | 7.2 mm margin |
| Front lip below switch | 4.3 mm margin |
| Ears above highest side outlet | 15.8 mm margin |
| Snap ear, hand calculation | 4.5 N to open each ear, 0.37% strain; PETG tolerates about 2% |

The snap figures are calculated, not tested. The fit-check prints are the real test.

## Fitting

1. Lean the strip back slightly, pass the cord into the slot from the front, and lower the cord end into the cup.
2. Push the top back until both ears click over the front face.
3. To remove, spread one ear with a thumb and tip the top forward.

## Sticking it on

- Total depth off the panel is 53 mm for the strip, plus whatever is plugged into the front.
- Use 3M VHB tape or large Command strips across the full plate. Clean both faces with rubbing alcohol first.
- Adhesive only bonds well to a smooth, sealed surface. If the back panel is raw fibreboard, seal that patch with a coat of finish first, or use the two screw holes with short bolts and nuts through the panel.
- Hold the strip with one hand when plugging and unplugging. Those forces are much larger than its weight.
