# Power Strip Mount

Holds the Utilitech UTPBUC032 strip on the nightstand's back panel with the cord pointing down. Separate from the dock; it lives here because it is part of the same bedside setup.

**How it holds:** a shelf and cup catch the cord end, and two snap ears catch the top. All four catches follow the bevel on the strip's front edges. The ears press the strip back onto its own rubber feet. Nothing covers an outlet, the switch, the lights, or the USB ports.

## Revision 2 (after fit check 1, 2026-12-24)

Fit check 1 showed the cup fit well but the flat hooks sat in front of the strip's bevelled edges and left a gap. Changes:

- Catches reshaped to follow the bevel (3 mm deep, 5 mm in), reaching 4 mm along it.
- Ears thickened from 3.2 to 4.0 mm and set 0.3 mm into the bevel so they squeeze the strip.
- Cup walls raised from 8 to 12 mm. That leaves 3.2 mm below the lowest side-outlet slots, so a bulky plug in those two outlets may touch the wall.
- Fitting sequence changed: the strip now snaps into the ears first and slides down into the cup.

## Revision 3 (2026-12-24)

Built around the Apple 20W adapter, one in the lowest outlet on each side.

- New measurements put the side outlets much higher than first recorded: the lowest side slot is 55.2 mm above the cord end, not 15.2. (The earlier 15.19 was the slot's distance from the back face.) An adapter in the lowest side outlet spans 41.5 to 84.0 mm up, well clear of the cup.
- So the cup walls needed no cut-out and are now 25 mm tall, with 16.5 mm to spare below the adapter. The bevel-following catches inside the cup stay 12 mm tall, which keeps the slide-in distance at 12.5 mm.
- The adapter body sits 6.05 mm in front of the back plate and does not touch it.
- Ears start at 126 mm, 2.05 mm above an adapter in the top side outlet.
- Front lip is flat and 4 mm tall. The strip's bottom front edge is rounded (2.8 mm radius), not bevelled, so the lip bears on the flat face above the round.
- Two adapters cannot share one side: the outlets are 40 mm apart and the adapter is 42.5 mm long.

**Fit check passed (owner, 2026-12-24):** the revision 3 cup and ear pieces "fit like a glove". That confirms the 3 x 5 mm bevel on the long front edges, the widths, the depth, and the cord slot. Not yet tested: the full-length mount, adhesion to the nightstand, and an adapter plugged in beside it.

## Files

| File | Use |
|---|---|
| `out/fitcheck_cup.stl`, `out/fitcheck_ears.stl` | Separate fit-check pieces |
| `out/fitcheck_plate.3mf` | Both fit-check pieces on one plate, lying flat |
| `out/strip_mount.3mf` | The full mount lying flat, ready for Bambu Studio, 71 g of PETG |
| `out/strip_mount.stl` | Same part as STL |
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
| Adapter in the lowest side outlet vs mount | 0 mm3, 16.5 mm clear of the cup wall |
| Adapter in the top side outlet vs mount | 0 mm3, 2.05 mm clear of the ears |
| Front lip below switch | 2.3 mm margin |
| Deliberately bad designs (catches 1 mm into the bevel; walls raised into the adapter; ears lowered into the adapter) | All three caught |

Snap ears, by hand calculation with friction ignored (not tested):

- Resting squeeze on the strip: about 8 N.
- A 30 N forward pull moves the strip's top about 1.1 mm.
- To release, each ear spreads 4 mm, which takes about 20 N and strains the PETG about 1.0% (safe to about 2%).
- Pushing the strip in takes about 27 N.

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
