# Gate 2: Full Design and Virtual Tests (2026-12-31)

Design: Concept B (walnut deck), option 2 (steel plate, aluminum posts), phone at the foot end. Model: `cad/dock.py`. Tests: `cad/gate2_tests.py`. Raw numbers: `out_gate2/`. Renders: `docs/gate2/`.

**Result: 29 checks pass, 1 fails.** The fail is a conflict between two of the brief's own requirements, explained below. Nothing here is a physical test.

## The design in brief

| | |
|---|---|
| Base | 1 inch x 4 inch cold-finished steel bar, 200 mm long, cold-blued. Drilled and tapped only; holes spotted on the mill |
| Deck | 13 mm walnut, set in 6 mm from the steel all round, on two fixed and two slotted screws |
| Phone arm | A flat "fin" cut from 1.25 inch aluminum plate, with a 5 mm cable slot on its inner face under a snap-in cover |
| Phone socket | Aluminum disc, 84 mm, bolted to the fin; takes Cartridge M |
| Watch upright | 3/4 inch aluminum plate, 52 mm wide, round top, with an opening at its foot for the cable; takes Cartridge W |
| AirPods | Cartridge M sits straight on the steel through a hole in the deck |
| Cartridge M (phone and AirPods, identical) | Aluminum body 76 mm x 8 mm with a raised boss, thermal pad, printed ASA insert with a thin front lip, three M3 screws |
| Cartridge W (watch) | Same idea at 46 mm, two M3 screws |
| Cables | Phone: one 90 degree bend, then straight through the fin to its heel. Watch: through the upright's foot and under the deck. AirPods: across the deck to the rear. All three meet behind the dock in one sleeve |
| Dock alone | 200 x 108 x 141 mm, 5.05 kg |
| With devices, portrait | 200 wide x 134 deep x 188 tall; the phone hangs 33 mm in front of the base |
| With devices, landscape | 241 wide x 123 deep x 147 tall; the phone overhangs one end by 41 mm |

### The frozen cartridge interface

| | Cartridge M | Cartridge W |
|---|---|---|
| Body diameter | 76.0 mm (socket bore 76.2) | 46.0 mm (bore 46.2) |
| Screws | 3 x M3 on a 34.5 mm radius, at 12, 4 and 8 o'clock | 2 x M3 on a 19.6 mm radius, at 3 and 9 o'clock |
| Seat depth, puck face to seat | 17.1 mm | 18.7 mm |
| Cable leaves at | 6 o'clock | 6 o'clock |

Only the printed insert knows the puck's size.

### What changed from the Gate 1 picture, and why

- **Round column became a flat fin.** A leaning round column needs angled faces at both ends. A fin is one flat outline, which suits a first project on a new mill. It is also wide at the foot, so its two bolts are far apart.
- **The phone moved 10 mm further forward.** The first position put the phone socket into the AirPods case. The phone now hangs 33 mm in front of the base.
- **The base is 41 mm tall,** not 40: 3 mm cork, 25.4 mm steel, 13 mm walnut.
- **The AirPods puck stands 4 mm above the deck** on its cartridge, ringed by the black insert.
- **Three cables meet behind the dock,** not inside it. The steel step behind the deck is too narrow to turn a cable at the required bend radius.
- **The base is 101.6 mm deep,** the bar's stock width, so the steel is never cut lengthwise.

## Test results

| Test | What was checked | Target | Result | Margin | Verdict | How |
|---|---|---|---|---|---|---|
| 1. Solid geometry | Every made part is one valid closed solid | all | 14 of 14 | n/a | **PASS** | Calculated |
| 1. Solid geometry | Thinnest walls against what each process can make | none below its limit | tightest: insert front lip thickness 0.50 mm (limit 0.4) | +0.10 mm | **PASS** | Calculated |
| 2. Interference | No two parts overlap when assembled (devices on) | 0 overlaps | 0 overlaps | n/a | **PASS** | Calculated |
| 2. Interference | AirPods case still clears everything when put down turned 45 or 90 degrees | 0 overlaps | 0 overlaps | n/a | **PASS** | Calculated |
| 2. Interference | Cables clear every part along their routes | 0 contacts | 0 contacts | n/a | **PASS** | Calculated |
| 2. Interference | Each cartridge lifts straight out without touching the others | 0 collisions | 0 collisions | n/a | **PASS** | Calculated |
| 2. Interference | A hex key reaches every screw (75 mm straight run) | 18 of 18 | 18 of 18 | n/a | **PASS** | Calculated |
| 3. Phone sweep | Phone in its case clears every part of the dock, the other devices and the table through 360 degrees | >= 2.00 mm | 2.72 mm (to the insert ring, phone at 300 deg) | +0.72 mm | **PASS** | Calculated |
| 3. Phone sweep | Camera plateau clears the chargers own cable through 360 degrees | >= 2.00 mm | -0.41 mm at worst; under 2 mm for 55 deg centred on 180 deg (phone upside down), touching for 25 deg | -2.41 mm | **FAIL** | Calculated |
| 3. Phone sweep | Same, from portrait through either landscape and 45 degrees beyond (0 to 135 and 225 to 360 deg) | >= 2.00 mm | 6.67 mm | +4.67 mm | **PASS** | Calculated |
| 3. Phone sweep | Gap between the flat back of the case and the cable where it leaves the puck (set by Apples puck, not by the dock) | information only | 1.22 mm at every angle | n/a | **PASS** | Calculated |
| 4. Watch clearance | Closed band is long enough to sit round the watch mount | <= 219 mm available | 116 mm needed | +104 mm slack | **PASS** | Calculated |
| 4. Watch clearance | Loop drops over the top of the mount without moving the watch off the puck | <= 219 mm available | 118 mm needed (mount is 52 x 32 mm, open at the top) | +101 mm slack | **PASS** | Calculated |
| 5. Lift, tip and slide | Holds at 1.5 times the pull in every direction (dock weighs 5.05 kg; pulls are ESTIMATES) | >= 1.5 x pull | weakest: phone straight off its face -> slides: holds 22.6 N against a 12 N pull = 1.88 x | +0.38 x | **PASS** | Calculated |
| 6. Arm strength | Arm strength: 50 N on the phone puck, in any direction | safety factor >= 3 | aluminum arm 37 (peak 6.4 MPa); weakest link is the front lip in bending (ASA, 40 MPa): 4.8 | +1.8 | **PASS** | Simulated + calculated |
| 6. Arm strength | Mesh check: peak stress with a finer mesh | information only | 6.1 MPa at 25199 elements, 6.4 MPa at 49150; deflection 0.0044 vs 0.0045 mm | n/a | **PASS** | Simulated |
| 6. Arm strength | Cross-check: simulated deflection against the hand calculation | within 30% | side: simulated 0.0045 mm, hand 0.0040 mm (+12%); pull: simulated 0.0017 mm, hand 0.0015 mm (+13%) | +17 points | **PASS** | Check |
| 6. Arm strength | Cross-check: simulated peak stress against the hand beam stress | explain any gap over 30% | simulated peak 6.4 MPa, hand stress at the foot 0.54 MPa | n/a | **PASS** | Check |
| 7. Arm stiffness | Arm stiffness: movement of the phone puck under 10 N | < 0.50 mm | 0.007 mm (arm 0.0009, cork under the base 0.0018, thermal pad 0.0045) | +0.493 mm | **PASS** | Simulated + calculated |
| 8. Heat | Heat, best case: hottest touchable metal after one full fast charge in a 25 C room | <= 45.0 C | 28.3 C (socket 28.3, arm 27.8, base 27.1, watch upright 27.1) | +16.7 C | **PASS** | Simulated |
| 8. Heat | Heat, worst case: hottest touchable metal after one full fast charge in a 25 C room | <= 45.0 C | 39.0 C (socket 39.0, arm 36.4, base 34.9, watch upright 35.3) | +6.0 C | **PASS** | Simulated |
| 8. Heat | Heat, worst case held for ever (cannot happen: the battery fills first) | information only | socket would settle at 54.0 C, base at 47.0 C | n/a | **PASS** | Simulated |
| 8. Heat | Cross-check: simulated base warming against a one-lump hand calculation | within 30% | simulated 9.88 C, hand 11.15 C (-11%); even with no cooling at all the charge can only warm the dock 18.2 C | +19 points | **PASS** | Check |
| 9. Cable routing | Cable bend radius everywhere, puck to sleeve | >= 15.5 mm (5 x 3.1) | phone 15.5; watch 15.5; pods 37.3 mm | -0.0 mm | **PASS** | Calculated |
| 9. Cable routing | USB-C plug passes every closed opening | >= 1.0 mm to spare | tightest: channel under the deck (watch), 2.20 mm to spare | +1.20 mm | **PASS** | Calculated |
| 9. Cable routing | Cable left over to reach the power strip | >= 600 mm | phone 813; watch 763; pods 928 mm | +163 mm | **PASS** | Calculated |
| 10. Fit variation | Fit variation: share of 200,000 simulated builds where every fit works | >= 99.0% | 99.68% (least certain fit: three M3 screws line up on the steel plate (AirPods), 99.70%) | +0.68 points | **PASS** | Simulated |
| 11. Future pucks | Future pucks: 2020 puck (55.95 x 5.44 mm), changing only the insert | fits; body, socket and screws unchanged | ring wall 3.62 mm, wall at screws 3.07 mm, puck face moves +0.90 mm | +1.87 mm | **PASS** | Calculated |
| 11. Future pucks | Future pucks: 2024 puck (yours, measured) (55.51 x 4.54 mm), changing only the insert | fits; body, socket and screws unchanged | ring wall 3.85 mm, wall at screws 3.30 mm, puck face moves +0.00 mm | +2.10 mm | **PASS** | Calculated |
| 11. Future pucks | Future pucks: imaginary puck, 3 mm larger (58.51 x 4.54 mm), changing only the insert | fits; body, socket and screws unchanged | ring wall 2.35 mm, wall at screws 1.80 mm, puck face moves +0.00 mm | +0.60 mm | **PASS** | Calculated |

## Proof that each test can fail

| Test | Deliberately bad design | What the test reported | Caught? |
|---|---|---|---|
| 1. Solid geometry | front lip thinned to 0.2 mm | 1 wall below limit | **Yes** |
| 2. Interference | watch upright moved 9 mm toward the AirPods | 2 overlaps | **Yes** |
| 2. Interference | a deck screw placed under the phone socket | 1 screw blocked | **Yes** |
| 3. Phone sweep | phone mounted 12 mm lower | gap 1.37 mm to table | **Yes** |
| 4. Watch clearance | watch mount widened to 150 mm | needs 314 of 219 mm | **Yes** |
| 5. Lift, tip and slide | base plate made of aluminum, not steel | 2.42 kg, weakest 0.90 x | **Yes** |
| 6. Arm strength | front lip thinned to 0.2 mm | weakest safety factor 0.8 | **Yes** |
| 7. Arm stiffness | arm made of a rubbery plastic (modulus 40 MPa) | 1.55 mm at 10 N | **Yes** |
| 8. Heat | arm made of plastic (conducts 800 times worse) | socket reaches 82.8 C | **Yes** |
| 9. Cable routing | cable guides drawn with an 8 mm bend | smallest radius 8.0 mm | **Yes** |
| 9. Cable routing | a 12 mm wide channel offered to the plug | -0.43 mm to spare | **Yes** |
| 10. Fit variation | insert bore only 0.05 mm larger than the puck | 38.2% of builds fit | **Yes** |
| 10. Fit variation | steel holes drilled by eye, not spotted on the mill | 10.9% of builds fit | **Yes** |
| 11. Future pucks | a puck 9 mm larger | insert is not one solid; ring wall -0.65; wall at screw -1.20 | **Yes** |

## The one failure: a conflict in the brief

Requirement 7 asks for the camera plateau to clear the dock through a full turn. The cable rule asks for bends no tighter than 15.5 mm. An unmodified Apple puck cannot meet both.

- The cable leaves the puck's edge sideways, inside the puck's 4.54 mm thickness. The plateau stands 3.16 mm proud of the case, so it sweeps through that same thin zone.
- To be clear of the plateau the cable would have to turn back within about 5 mm. At a 15.5 mm bend radius it needs about 11 mm.
- With the cable leaving at 6 o'clock, the plateau only reaches it when the phone is nearly upside down: it is within 2 mm for 55 degrees and would touch (by 0.41 mm) for 25 degrees.
- From portrait through either landscape and 45 degrees beyond, the gap is 6.7 mm.
- Against the dock itself (everything except Apple's cable) the phone clears by 2.72 mm through the full turn.

The owner has confirmed the cable is centred in the puck's thickness, which is what the model assumed. See `gate2/plateau_and_cable.png` for a picture of the three positions.

**Options:** (a) accept that the phone cannot be parked upside down; (b) allow a tighter bend at the puck, about 5 mm radius, which risks the cable over years; (c) add a 1 mm spacer ring so the phone sits further off, which costs magnet hold and charging speed. I recommend (a).

## Notes on individual tests

**Lift, tip and slide.** Every pull value is an estimate, because the luggage scale could not measure them. The weakest case is the phone sliding the dock when pulled straight off.

| Direction | Dock holds | Assumed pull | Ratio (need 1.5) |
|---|---|---|---|
| phone straight off its face -> tips forward | 24.2 N | 12 N | 2.02 |
| phone straight off its face -> slides | 22.6 N | 12 N | 1.88 |
| phone slid toward the near end -> tips | 45.8 N | 12 N | 3.82 |
| phone slid toward the middle -> tips | 50.3 N | 12 N | 4.20 |
| phone slid sideways -> slides | 24.8 N | 12 N | 2.06 |
| phone slid upward -> lifts | 49.5 N | 12 N | 4.13 |
| watch pulled forward -> tips | 32.2 N | 5 N | 6.43 |
| watch pulled sideways -> tips | 62.6 N | 5 N | 12.51 |
| watch or AirPods -> slides | 24.8 N | 5 N | 4.95 |
| AirPods lifted straight up -> lifts | 49.5 N | 5 N | 9.90 |

**Arm strength.** The aluminum is nowhere near its limit. The weakest link is the insert's 0.5 mm front lip in bending, at a safety factor of 4.8. The peak simulated stress (6.4 MPa) is about twelve times the simple beam stress at the foot (0.54 MPa). That gap is expected: the peak sits at the sharp inside corner where the socket meets the fin, and the load also twists the fin because the puck sits in front of it. The safety factor uses the higher, simulated value.

**Heat.** What the pucks give off is not published, so the cases are assumptions: best case 2.5 W from the phone puck for 25 minutes then 1 W; worst case 6 W for 40 minutes then 2.5 W, with 1.5 W and 1 W from the other two throughout. Heat loss is by natural convection and radiation at 12 W/m2K (best) or 7 (worst). If the worst-case power ran for ever the socket would settle at 54 C, above the 45 C target, but the battery fills long before that. The temperatures are for the dock's metal, not for Apple's puck or the phone.

**Fit variation.** Assumed spread (one standard deviation): printed parts 0.06 mm, milled 0.02 mm, routed 0.08 mm, holes drilled after spotting on the mill 0.05 mm, pucks 0.03 mm, walnut movement plus or minus 0.75 mm.

| Fit | Share of builds that work |
|---|---|
| MagSafe puck drops into its insert, and is not sloppy | 100.00% |
| watch puck drops into its insert, and is not sloppy | 100.00% |
| front lip still overlaps the puck rim all round | 100.00% |
| cartridge body enters the socket bore | 100.00% |
| watch cartridge enters its bore | 100.00% |
| three M3 screws line up: insert, cartridge and aluminum socket | 99.99% |
| three M3 screws line up on the steel plate (AirPods) | 99.70% |
| two M5 bolts line up: steel plate to fin | 100.00% |
| two M5 bolts line up: steel plate to watch upright | 100.00% |
| deck screws: fixed pair seats, slotted pair has travel for the walnut | 100.00% |
| deck clears the fin, upright and AirPods cartridge as the walnut moves | 100.00% |
| deck clears them front to back | 100.00% |
| plug passes the routed channel | 100.00% |
| insert ring stays inside the camera-plateau limit | 100.00% |

The steel holes must be spotted on the mill. Drilled by eye, only about one build in ten fits.

## Calculated, simulated, and still to be proved

| Calculated | Simulated | Only a physical test can show |
|---|---|---|
| Solid geometry, wall thicknesses, interference, hex-key reach, phone sweep, band slack, stability, fasteners, cable bends, plug openings, future pucks | Arm stress and deflection (finite elements, 49,000 elements), heat (thermal network over time), fit variation (200,000 random builds) | That it charges at full speed near metal and steel (Gate 3). That the lip or clamp holds the puck (Gate 3). Real magnet pull. Real temperatures. That the cold blue and the coated aluminum match |

## Still assumed

1. Magnet pull: 12 N phone, 5 N watch, 5 N AirPods.
2. P7, the puck's position on the phone: taken as up to 8 mm above centre.
3. ~~Watch case size.~~ Settled 2026-12-31: Apple publishes 49 x 44 x 12 mm for the Ultra 3. The model used 13 mm thick; the 1 mm difference only adds clearance.
4. ~~Where the cable sits within the puck's thickness.~~ Settled 2026-12-31: the owner confirmed it is centred, as modelled. The sweep result stands.
5. Friction of 0.5 under the cork.
6. Mill accuracy and print accuracy, until the calibration cut and the Gate 3 coupons.

## Cost at Gate 2

| Item | Estimate |
|---|---|
| Steel bar, 1 x 4 x 12 inch | $55 to $60 |
| Aluminum: 1.25 inch plate for the fin, 3/4 inch for the upright, 1/2 inch for the socket and cartridge bodies | $60 to $90 |
| Everything else still to buy (spare chargers, test gear, filament, hardware, thermal pads, sleeve, cold blue, coating, leather, cork) | $290 to $410 |
| Already spent on chargers and adapters | $150 |
| **Project total, excluding the mill** | **$555 to $710** |

Metal prices are estimates from one supplier's listings, not quotes.
