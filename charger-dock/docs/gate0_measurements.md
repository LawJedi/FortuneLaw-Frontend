# Gate 0: Measurements (sheet dated 12/23, room 72 F, received 2026-12-27)

Transcribed from `gate0_measuring_sheet_filled.jpg`. All sizes in mm. The values also live in `cad/settings.py`.

## Chargers

| | What | Phone puck | AirPods puck | Watch puck |
|---|---|---|---|---|
| | Model | A3502 | A3502 | A3277 |
| A | Diameter | 55.51 (confirmed by owner) | 55.51 | 27.65 |
| B | Thickness | 4.54 | 4.54 | 6.12 |
| C | Straight side wall | 4.40 | 4.40 | 5.82 |
| D, E, G | Collar | none | none | left blank |
| F | Cable diameter | 3.1 | 3.1 | 3.1 |
| H | Plug width | 12.43 | 12.43 | 12.43 |
| J | Plug thickness | 6.60 | 6.60 | 6.30 |
| K | Plug body length | 19.41 | 19.41 | 24.26 |
| L | Cable length | 1023.94 | 1023.94 | 939.8 |
| M | Metal rim width | 3.64 | 3.64 | 0.53 |

## Devices

| | What | Value |
|---|---|---|
| P1 | Phone width in case | 82.38 (84.09 across the buttons) |
| P2 | Phone height in case | 169.86 |
| P3 | Phone thickness in case | 13.41 |
| P4 | Camera plateau above case back | 3.16 |
| P5 | Puck edge to plateau edge | 6.72 |
| P6 | Phone weight in case | 304 g |
| W1 | Watch and band weight | 75 g |
| W2 | Band width | 25.28 |
| W3 | Back of watch to far end of the loose loop | 109.54 |
| Q1 | AirPods case | 65.86 x 52.17 x 34.00 |
| Q2 | AirPods case weight with buds | 118 g |

## Magnet pull (T1 to T4): not measured

The luggage scale could not resolve it. The only public figure found is a forum post citing 600 to 900 gf (about 6 to 9 N) for MagSafe, with no link to Apple's document, so it is unverified. The settings file carries deliberately high ESTIMATES: 12 N for the phone, 5 N each for the watch and AirPods.

A kitchen scale can measure it: put a weight of 2 kg or more on the scale, tape the puck face up on top, zero the scale, snap the phone on, and lift the phone straight up slowly. The scale goes negative; the largest negative reading is the pull in grams. Filming the display makes the peak easy to read.

## What the numbers already say (hand calculations, `cad/prelim_stability.py`)

- **Phone mount size.** Anything within 5.16 mm of the case back must stay inside a 64.95 mm circle to clear the camera plateau through a full turn. That leaves a 4.72 mm wall around the 55.51 mm puck. The puck is 4.54 mm thick, so behind it the mount can be any size.
- **Phone height.** If the magnet ring is centred on the phone, its far corner sweeps a 94.8 mm radius, so the puck centre must sit about 97 mm above whatever is beneath it. If the ring is 8 mm above centre, that becomes 104 mm. One more measurement settles it: puck edge to the case's bottom end (P7).
- **Weight needed, from the phone pull alone, at 1.5 times the pull:**

| Assumed pull | Puck 100 mm above the table | Puck 125 mm above the table |
|---|---|---|
| 6 N | 1.8 kg | 2.3 kg |
| 9 N | 2.8 kg | 3.4 kg |
| 12 N (the estimate in use) | 3.7 kg | 4.6 kg |

  Solid brass at the full 200 x 100 mm footprint weighs 1.7 kg per 10 mm of thickness.
- **Retention.** The MagSafe pucks have a 4.40 mm straight side wall (good for a clamp ring) and a 3.64 mm metal rim (wide enough for a thin front lip). They have no collar, so the cable exit is the only thing that stops a puck turning. The watch puck's rim is only 0.53 mm, so a front lip is not an option there.
- **Cables.** Channels must pass a 12.43 x 6.6 mm plug, with bends of 15.5 mm radius or more. The watch cable is 84 mm shorter than the MagSafe cables, so it sets the limit: if the dock uses 250 mm of cable inside, 690 mm is left to reach the power strip.

## Open points (owner's answers, 2026-12-30)

1. Phone puck diameter: confirmed 55.51.
2. AirPods case: it is in a protective cover. The recess is sized for the case in its cover.
3. Watch puck: no collar.
4. P7 (puck edge to the case's bottom end): to come later. Until then the design assumes the worse case, a magnet ring 8 mm above the phone's centre.
5. Magnet pull: proceed on the estimates (12 N phone, 5 N watch, 5 N AirPods).

Gate 0 is closed. Gate 1 started 2026-12-30.
