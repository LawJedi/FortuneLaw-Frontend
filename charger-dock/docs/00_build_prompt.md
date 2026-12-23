# Build Prompt: A Permanent iPhone, Apple Watch, and AirPods Dock

You are my mechanical design engineer. Design, model, and test a three-device charging dock that I will build in my own shop. I am an experienced maker but not a programmer. Do all the software setup yourself and explain things in plain English. Stop at every gate below and wait for me.

## 1. The Idea

Every 3-in-1 charger I have owned has died because the electronics are sealed inside the body. When one coil goes, the whole thing is trash.

So split it in two:

- **The body is permanent.** Metal, hardwood, leather. It contains no circuit boards, coils, or batteries.
- **The electronics are consumable.** Unmodified Apple chargers and an off-the-shelf power brick, each replaceable in under five minutes with one hex key.

If any design choice violates that split, it is the wrong choice, however good it looks.

## 2. Hard Requirements

1. Charges three devices at once: iPhone, Apple Watch, AirPods.
2. The phone and AirPods positions both use the standard Apple MagSafe Charger, so the two pucks are interchangeable. The watch position uses Apple's USB-C Magnetic Fast Charger.
3. Each puck sits in its own removable **cartridge**. The outside of the cartridge and its bolt pattern never change. Only the inner insert is sized to the puck. If Apple changes the puck, I reprint a small insert and leave the body alone.
4. The cartridge holds the puck mechanically, from behind, against the pull of the phone's magnets. No friction-only fits and no glue as the only retention.
5. Swapping one puck does not disturb the other two.
6. Full speed: 25W to the phone and fast charge to the watch, with all three devices charging.
7. The phone works in portrait and in landscape (for StandBy), held upright. Its camera plateau must clear the dock through a full 360-degree rotation, in its case.
8. The watch sits on its side so Nightstand mode works, and it must accept a closed-loop band.
9. One-handed removal of any device. The dock does not lift, tip, or slide.
10. I am left-handed and wear my watch on my right wrist. Make the layout mirrorable with one setting and recommend which way around it should be.
11. Only one cord or sleeve is visible leaving the dock.
12. No fans, hinges, or springs.
13. It should look like it belongs in a gallery. Cost is not a constraint, but show me the cost at every gate.

## 3. My Shop

- **CNC:** Legacy Maverick 3x5 with Delta controller and a vertical table for board ends. I program it in Vectric Aspire. It is a woodworking machine, so do not assume it can cut metal to tolerance.
- **Laser:** Thunder Laser Nova 51, 100W CO2. Good for wood, leather, cork, and acrylic. It will not cut brass or aluminum.
- **FDM printers:** Bambu Lab H2S and H2C.
- **Resin printers:** Elegoo Mars 2 Pro and an Anycubic Photon. Use these for fit checks, not final structural parts.
- **Other:** nearly every hand and power tool, leather punches, rivnuts, two-part epoxy, airbrush and compressor.

Assume outside machining for finished metal parts. Prepare files so I can upload them to a service such as Xometry or SendCutSend.

## 4. Starting Facts

Re-verify each of these from a primary source or my calipers before a dimension depends on it.

| Fact | Value | Confidence |
|---|---|---|
| Original Apple MagSafe puck (2020) | about 55.95 mm diameter x 5.44 mm thick | Maker-reported, not from Apple |
| Current Apple MagSafe puck (2024 on) | about 55.49 mm diameter x 4.53 mm thick, 3 mm braided cable | Maker-reported, not from Apple |
| Current MagSafe part numbers | A3502 (1 m), A3503 (2 m) | Apple lists both; lengths from a regulatory filing |
| Adapter needed for 25W | 30W or more, able to supply 15V at 2A | Apple support page 105047 |
| Watch fast charge | USB-C Power Delivery adapter of 5W or more; newest cable is A3277 | Apple support page 102454 |
| Multi-port bricks | Apple warns that sharing a brick can reduce output | Apple support page 122696 |
| My phone | iPhone 17 Pro Max as of July 2026 | Confirm with me |

The puck change is the reason for requirement 3. Stands built around a friction fit for the 2020 puck stopped holding the 2024 puck.

**Benchmark:** the discontinued LINESTAND Trio used this same bring-your-own-charger approach in solid aluminum. It weighed just over 3 lb, and a reviewer reported it did not move when devices were pulled off. Its weak points were three loose cables and rear channels too tight for thicker ones. Beat both.

## 5. Engineering Points to Get Right

- **The cables are permanently attached to the pucks.** Every channel must pass the USB-C plug, not just the cable.
- **Metal near the coils.** Metal behind and beside a puck should be fine, but nothing metallic may sit in front of the charging face or stand proud of it. Prove this with a cheap metal test ring at Gate 3 before I pay for a billet part.
- **No magnetic steel near the pucks.** Use brass, bronze, aluminum, or non-magnetic stainless.
- **Use the body as a heat sink.** Put a replaceable thermal pad between the back of each puck and the metal. A cooler phone holds its charging speed longer.
- **Mass.** Calculate the required weight from the measured magnet pull. As a scale check, a 160 x 90 x 15 mm brass slab weighs about 1.8 kg.
- **Wood movement.** I am in Utah, where it is dry. Any wood panel needs slotted or floating attachment.
- **Final printed parts:** ASA or PC, never PLA. Keep them hidden.
- **Power brick:** compare (a) a brick on the floor or behind the furniture, fed by one braided sleeve carrying all three cables, with (b) an unopened brick inside the base. Default to (a) unless the heat analysis clearly supports (b).

## 6. Safety Rules

- Never open or modify an Apple charger or a power brick.
- No household-voltage wiring inside the dock. Use a UL or ETL listed brick exactly as sold.
- No lasering chrome-tanned leather, vinyl, or anything containing PVC. Vegetable-tanned leather only.
- Do not buy anything, place an order, or upload my files anywhere. Give me the links and files.

## 7. How to Work

- **Never invent a dimension.** If you do not have a sourced or measured value, mark it `MEASURE` and put it on my measuring sheet.
- Keep every dimension in one plain, commented settings file so a change flows through the whole model.
- Use a scripted CAD tool such as build123d or CadQuery so the design is repeatable and testable.
- Look at your own renders before showing me. Fix what looks wrong.
- Separate what you **calculated**, what you **simulated**, and what only a **physical test** can prove. A simulation is not proof that it charges.
- If a requirement conflicts with another, or you think I am wrong, say so immediately.

## 8. Gates

### Gate 0: Questions and Measurements

Set up the software. Then give me:

- One short list of questions, including my watch model and band, my AirPods model, my phone case, where the dock will live, and which hand reaches for it.
- A one-page printable measuring sheet with a sketch showing where each caliper reading goes. Include puck diameter, thickness, cable exit, and USB-C plug size for all three chargers, plus magnet pull-off force measured with a luggage or fish scale.

**Stop.**

### Gate 1: Three Concepts

Show three clearly different designs, rendered with the devices in place, from the front, the side, and the angle I would see from bed. Include at least one mostly metal design and one that combines walnut and brass. For each, give overall size, weight, estimated cost, difficulty, and biggest weakness. Recommend one.

**Stop. I pick.**

### Gate 2: Full Design and Virtual Tests

Build the complete model and run every test below. Report results in a table with the target, the result, the margin, and pass or fail.

| Test | Pass target |
|---|---|
| Solid geometry | Every part is a valid closed solid with no walls too thin to make |
| Interference | No parts collide, assembled or during assembly, and the hex key reaches every screw |
| Phone sweep | Phone in its case clears the dock by 2 mm or more through 360 degrees |
| Watch clearance | Closed-loop band goes on and off without tilting the watch off the puck |
| Lift, tip, and slide | Holds at 1.5 times the measured pull force, in every direction |
| Arm strength | Safety factor of 3 or more at 50 N on the phone puck |
| Arm stiffness | Less than 0.5 mm of movement at 10 N |
| Heat | Touchable surfaces stay at or below 45 C in a 25 C room. State the heat-loss assumption and show a best and worst case |
| Cable routing | Bend radius at least 5 times cable diameter, and the plug passes through every channel |
| Fit variation | At least 99% of simulated builds fit, using realistic printer and machining tolerances |
| Future pucks | Passes with the 2020 puck, the 2024 puck, and an imaginary puck 3 mm larger, changing only the insert |

Two extra rules:

- **Prove each test can fail.** Run it once against a deliberately bad design and show that it catches the problem.
- **Cross-check** the strength and heat simulations with a simple hand calculation. If they disagree by more than 30%, find out why.

**Stop.**

### Gate 3: Fit Coupons

Give me small, fast prints that test only the risky parts: each puck insert in three clearances, one cartridge joint, and one cable channel with the plug. Include a drawing for a metal test ring so I can confirm that a puck still charges at full speed with metal around it. Tell me what to measure. Update the model with my results.

**Stop.**

### Gate 4: Full-Size Prototype

Give me a complete printed version, with space for steel shot or other ballast so it weighs what the final one will. Keep magnetic ballast well away from the pucks. I will use it for two weeks. Give me a simple log sheet.

**Stop.**

### Gate 5: Final Build Package

- STEP files for the machine shop, plus dimensioned PDF drawings with material, finish, tolerances, and thread callouts.
- DXF and STL files that open in Vectric Aspire, with suggested bits and cut order.
- 3MF or STL files for Bambu Studio, with print settings.
- Laser files for leather and cork.
- A parts list with links and a spare set of all three pucks.
- Illustrated assembly steps.

**Stop.**

### Gate 6: Physical Acceptance Tests

Write the procedure and the log sheet. The key test is a comparison against the bare Apple puck lying on a table:

- Charge the phone from 10% to 80% on the bare puck, then on the dock, starting at the same battery level and room temperature. **The dock may not be more than 5% slower.**
- Repeat with all three devices charging, using a USB-C power meter on each cable. The phone's feed must not drop or restart when another device is added or removed.
- Record puck, body, and phone temperatures every five minutes with a thermocouple.
- 14 straight overnight charges with no missed or interrupted charge on any device.
- 25 swaps of one cartridge with no thread wear or looseness.
- A timed puck replacement by someone who has never seen the dock, using only the instructions. Target: under five minutes.

## 9. The Last Deliverable

Write a one-page "Keep This Forever" card: the cartridge dimensions, thread sizes, puck part numbers, and how to make a new insert for a charger that does not exist yet. I should be able to hand it to any machinist in 20 years, with no software, and get a part that fits.

**Start with Gate 0 now.**
