# Gate 1: Three Concepts (2026-12-30)

Renders are in `docs/gate1/`. They come from the CAD model (`cad/concepts.py`), at concept level: shapes, sizes and weights are real; screws, cartridge internals and exact cable routes are not drawn yet.

## What all three share, and why

**One layout.** A Pro Max in its case sweeps a circle 204 mm across when it turns, which is wider than the 200 mm base. So nothing can sit beside the phone in its own plane. The phone therefore hangs at the front, leaning back 15 degrees, with its lower edge just in front of the base. The watch and AirPods sit behind that plane, where the phone can never reach them.

**Mirror setting: phone at the foot end.** This reverses my Gate 0 guess. Seen from the pillow, with the phone at the headboard end it hides the AirPods and, in landscape, crowds the watch. With the phone at the foot end all three stay visible in both orientations. See `gate1/mirror_choice.jpg`. One setting (`MIRROR`) flips it.

**Same cartridges, same round head behind the phone,** so the choice below is about the body only.

| Shared figure | Value |
|---|---|
| Base footprint | 200 x 100 mm |
| Dock alone | 200 x 100 x 133 mm tall |
| With devices, phone in portrait | 200 wide x 122 deep x 188 tall |
| With devices, phone in landscape | 235 wide x 112 deep x 147 tall (phone overhangs one end by 35 mm) |
| Magnet ring centre above the table | 103 mm |
| Smallest gap as the phone turns a full circle | 2.60 mm (target 2.0) |
| Largest metal part vs the mill's limit | 200 x 100 x 23 inside 280 x 130 x 100 |

## The three bodies

| | A: Monolith | B: Walnut deck | C: Stacked plates |
|---|---|---|---|
| What it is | Base milled from one brass block; round column and pedestal | Brass chassis below, walnut lid above that closes the cable channels; round column and pedestal | Three flat brass bars bolted together; flat blade arm and flat watch upright |
| Base thickness | 25 mm | 29 mm (18 brass + 9 walnut + cork) | 24 mm (three plates + cork) |
| Weight | 4.9 kg | 4.3 kg | 4.8 kg |
| Hold before it tips or slides (need 18 N) | 21.9 N | 19.1 N | 21.1 N |
| Brass stock to buy | about 16 lb | about 14 lb | about 15 lb |
| Brass cost (estimate) | $300 to $410 | $255 to $345 | $280 to $380 |
| Difficulty on the mill | Hardest | Moderate | Easiest |
| Biggest weakness | Most cutting and the costliest block; one slip scraps it. Cables go in from underneath | Smallest stability margin (6% over the target). Walnut must float on slotted screws in dry air | Seams and bolt heads show; three plates must darken evenly; more parts to align |

**Hold** is the largest pull on the phone, square to its face, before the dock tips forward. That is the weakest direction for all three. The target is 1.5 times the 12 N estimate.

**Difficulty, in more detail**
- **A:** pockets cut from both faces of a 1 inch block, so two setups and the most machine time. The leaning column needs an angled socket.
- **B:** the chassis is cut from one face only, into bar stock that arrives at thickness. The walnut deck is routine work on the Maverick. Same angled socket for the column.
- **C:** every metal part is a flat outline cut from bar stock. No pockets, no angled socket. Alignment relies on dowel pins.

## Cost

Brass is dearer than I guessed at Gate 0. One supplier lists 1 x 4 inch 360 brass bar at $322 per foot, about $22 per lb, so I used that figure. It is one listing, not a quote.

| | A | B | C |
|---|---|---|---|
| Brass stock | $300 to $410 | $255 to $345 | $280 to $380 |
| Everything else still to buy (spare chargers, test gear, prototype filament and hardware, patina, leather, cork) | $290 to $410 | $290 to $410 | $290 to $410 |
| Already spent (chargers and adapters) | $150 | $150 | $150 |
| **Project total, excluding the mill** | **$740 to $970** | **$695 to $905** | **$720 to $940** |

## Recommendation: B, the walnut deck

- It is the look you asked for: walnut with a gunmetal brass.
- The walnut does real work. Lift the lid and every cable channel is open from above, which makes a puck swap simple.
- It uses the least brass and the least machine time of the two "solid" options, and it leans on the Maverick, which you already know.
- Its stability margin is the smallest, but that margin is measured against a deliberately high magnet estimate.

## What is calculated and what is not

- **Calculated:** weights from CAD volumes, stability by hand statics, the sweep gap by checking the phone at every 15 degrees against every part. The sweep check was shown to fail on a deliberately bad design (phone 12 mm lower: 0.00 mm, caught).
- **Assumed:** magnet pull (12 N phone, 5 N watch and AirPods), friction of 0.5 under the cork, the ring up to 8 mm above the phone's centre, the watch case size (from memory, not on the sheet), brass price.
- **Not done yet:** strength and stiffness of the arm, heat, cable routing, tolerances. Those are Gate 2.

## Things that would change these numbers

1. **Magnet pull.** If the real pull is 9 N instead of 12 N, each concept can lose about a quarter of its brass: roughly 1 kg and $70 to $100. The kitchen-scale test settles it.
2. **P7 (puck edge to case bottom).** If the ring is centred on the phone, the phone can sit 7 mm lower.
3. **Watch case size.** Width, height and thickness of the Ultra, to replace my remembered figures.
