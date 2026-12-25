# Shop Inventory (living copy)

The original list is in `00_build_prompt.md`, section 3. This copy is the one the design follows. Last updated 2026-12-25.

## Machines

| Machine | What it does for this project | Limits that shape the design |
|---|---|---|
| **Makera A1S ATC desktop CNC mill** (pre-ordered Dec 2026, not yet delivered) | All metal parts: brass and aluminum | See the table below |
| Legacy Maverick 3x5 CNC router, Delta controller, vertical table | Walnut parts. Programmed in Vectric Aspire | Woodworking machine; not relied on for metal |
| Thunder Laser Nova 51, 100 W CO2 | Leather, cork, acrylic, wood | Does not cut brass or aluminum. Vegetable-tanned leather only; no chrome-tanned leather, vinyl or PVC |
| Bambu Lab H2S and H2C (FDM) | Hidden final parts in ASA or PC; fit coupons; the Gate 4 prototype | Never PLA for final parts |
| Elegoo Mars 2 Pro, Anycubic Photon (resin) | Fit checks only | Not for structural parts |
| Hand and power tools, leather punches, rivnuts, two-part epoxy, airbrush and compressor | Finishing, assembly, the Gate 3 metal test ring | |

## Makera A1S ATC: what was ordered

From the owner, 2026-12-25: everything in the Ultimate bundle except the PCB kit and the 5 W laser, plus the suggested cutters.

- Machine: A1S with the 12-tool automatic changer (assumed from the cart links; confirm on the order email)
- 4th axis module
- 3D wireless probe
- Mist lubrication kit (needs an air compressor and lubricant, bought separately)
- Cyclone dust collector
- Low-profile vise
- 6 mm collet, with 6 mm and 1/8 inch bit collars. A 1/4 inch collet and collars if the last cart link was used (confirm)
- Cutters: 6 mm single-flute for metal (x2), 1/8 inch single-flute for metal (x5 and 2 mm x2), ball-nose for metal in 6 mm (x1) and 1/8 inch (x2), 90 degree chamfer in 6 mm (x1), plus the ten starter bits in the box

**Delivery:** Makera says shipping starts January 2027 from the factory, then 45 to 70 days by sea. Expect March to April 2027.

## Makera A1S ATC: capabilities used for planning

Source: Makera's product page, read 2026-12-24. These are the maker's claims for a machine that has not shipped. Each gets re-checked with a test cut when it arrives.

| Capability | Value | Effect on the dock |
|---|---|---|
| Work area with tool rack fitted | 300 x 150 x 130 mm | Every metal part must fit inside this with room for clamps |
| Work area with rack removed | 300 x 200 x 130 mm | Fallback for a part deeper than 150 mm |
| Gantry clearance | 120 mm, less the 6 mm bed board | Limits tall parts and tall setups |
| 4th axis work area | 92 mm diameter x 200 mm long | Round parts such as the phone post and watch pedestal |
| Spindle | 600 W, up to 24,000 RPM | Brass and aluminum cut well; steel is slower and harder on cutters |
| Materials | Maker: optimised for aluminum, brass, copper; steel possible "under appropriate cutting conditions" | Brass for parts near the chargers. Ordinary steel only as hidden ballast, because it is magnetic. Stainless not planned: not covered by the maker's claim |
| Resolution and runout | 0.01 mm, under 0.01 mm | Real part accuracy is unknown until a test cut |
| Collets | 1/8 inch standard; 6 mm ordered | Sets cutter sizes, and so the smallest inside corner |
| Tool changer | 12 tools plus a probe slot | Multi-tool jobs run unattended |
