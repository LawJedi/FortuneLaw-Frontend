# Power Strip Mount

Holds the Utilitech UTPBUC032 strip on the nightstand's back panel with the cord pointing down. Separate from the dock; it lives here because it is part of the same bedside setup.

**How it holds:** a shelf and cup catch the cord end, and two snap ears catch the top. All four catches follow the bevel on the strip's front edges. The ears press the strip back onto its own rubber feet. Nothing covers an outlet, the switch, the lights, or the USB ports.

## Revision 2 (after fit check 1, 2026-12-24)

Fit check 1 showed the cup fit well but the flat hooks sat in front of the strip's bevelled edges and left a gap. Changes:

- Catches reshaped to follow the bevel (3 mm deep, 5 mm in), reaching 4 mm along it.
- Ears thickened from 3.2 to 4.0 mm and set 0.3 mm into the bevel so they squeeze the strip.
- Cup walls raised from 8 to 12 mm. That leaves 3.2 mm below the lowest side-outlet slots, so a bulky plug in those two outlets may touch the wall.
- Fitting sequence changed: the strip now snaps into the ears first and slides down into the cup.

## Revision 3 (in progress, PROVISIONAL, do not print yet)

The owner wants the cup's side walls shaped around the Apple 20W adapter that will sit in the lowest outlet on each side.

- The adapter's body is 42.5 mm along the strip and its prongs span 14.2 mm, so it reaches to about 1.3 mm above the shelf. The wall under it has to go; what remains is a post at the back and a post at the front, each following the adapter's rounded corners with 1 mm clearance.
- To make up for the lost wall: shelf thickened to 4 mm, plate extended 18 mm below it with two ribs, and the front lip now follows the bevel.
- Ears start at 126 mm so an adapter also fits the top side outlets.

Four values are still assumed, listed as `PROVISIONAL` in `settings.py`. `out/drawings_rev3_preview.png` shows the shape with those assumptions (adapters in orange). `out/strip_mount.stl` and `.step` currently hold this provisional shape. `out/fitcheck_plate.3mf` is still revision 2.

## Files

| File | Use |
|---|---|
| `out/fitcheck_cup.stl`, `out/fitcheck_ears.stl` | Separate fit-check pieces (22 g and 19 g) |
| `out/fitcheck_plate.3mf` | Both fit-check pieces on one plate, lying flat |
| `out/strip_mount.stl` | The full mount, 62 g of PETG |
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
| Strip seated: collisions with cup, shelf, cord slot | 0 mm3 |
| Strip raised 12.5 mm, then slid down to seated: collisions | 0 mm3 at every step |
| Same check with the cup made 1 mm too shallow | Caught (56 mm3), so the check can fail |
| Cup wall below lowest side outlet | 3.2 mm margin |
| Front lip below switch | 4.3 mm margin |
| Ears above highest side outlet | 13.8 mm margin |

Snap ears, by hand calculation with friction ignored (not tested):

- Resting squeeze on the strip: about 9 N.
- A 30 N forward pull moves the strip's top about 1 mm.
- To release, each ear spreads 4 mm, which takes about 22 N and strains the PETG about 1.0% (safe to about 2%).
- Pushing the strip in takes about 30 N.

## Fitting

Needs 12.5 mm of free space above the strip.

1. Hold the strip flat to the plate and about 13 mm higher than its final position, with the cord in the slot.
2. Push it straight back until both ears click over the bevelled edges.
3. Slide it down into the cup.
4. To remove, slide it up 13 mm, spread one ear with a thumb, and tip that side forward.

## Sticking it on

- Total depth off the panel is 53 mm for the strip, plus whatever is plugged into the front.
- Use 3M VHB tape or large Command strips across the full plate. Clean both faces with rubbing alcohol first.
- Adhesive only bonds well to a smooth, sealed surface. If the back panel is raw fibreboard, seal that patch with a coat of finish first, or use the two screw holes with short bolts and nuts through the panel.
- Hold the strip with one hand when plugging and unplugging. Those forces are much larger than its weight.
