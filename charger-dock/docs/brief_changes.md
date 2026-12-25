# Changes to the Brief

The original brief is `00_build_prompt.md` and is kept unedited. Decisions made since then are logged here, newest first. Where an entry conflicts with the brief, the entry wins.

## 2026-12-25: All fabrication in house

**Owner's decision:** no ordered manufacturing. Every part is made in the owner's shop. Buying raw stock, fasteners, chargers and finishing supplies is still fine.

This replaces the brief's "assume outside machining for finished metal parts" and its request for Xometry or SendCutSend files.

What follows from it:

1. **Metal near the chargers is brass or aluminum.** Makera says the mill is optimised for these and can also cut steel under suitable conditions. Steel is not planned for the visible parts for a different reason: ordinary steel is magnetic, which the brief bans near the pucks, and the non-magnetic kind (304 or 316 stainless) is not covered by Makera's claim and is the hardest material for a small mill. Ordinary steel remains an option for hidden ballast well away from the pucks.
2. **Gunmetal is done in house.** First choice is chemically darkened brass, sealed with wax or lacquer. Aluminum would need home anodizing or a sprayed coating, which is more process and more risk.
3. **Every metal part is designed for the mill**, and Gate 2 gains a "can the mill make it" test. See the rules below.
4. **Cable channels are open slots closed by a cover.** A mill cannot bore a long hidden passage big enough for a USB-C plug. Channels are cut from one face and closed by the walnut panel or a bolted plate.
5. **Gate 1, concept 3 changes.** "Plates cut by an outside service" becomes "plates milled in house from flat bar stock". Still the lowest-effort metal option, because bar stock arrives at thickness.
6. **Gate 3 metal test ring is made by hand** from brass tube or plate, since the mill will not have arrived.
7. **Gate 5 package changes.** Out: machine-shop upload files. In: for each metal part, a stock size, how to hold it, a tool list from the cutters owned, an operation order, and starting speeds taken from Makera's presets. Dimensioned drawings stay, for the Keep This Forever card.
8. **Schedule.** Gates 1 to 4 need no mill. Gate 5 metal cutting waits for delivery, expected March to April 2027, and starts with a calibration cut.
9. **Cost.** Outside machining ($900 to $2,000, estimated) is replaced by raw stock.

### Design rules for milled parts

| Rule | Value | Why |
|---|---|---|
| Part envelope | Within 280 x 130 x 100 mm | Work area less room for clamps and cutter length |
| Round parts on the 4th axis | Up to 85 mm diameter x 180 mm | 4th axis work area less margin |
| Smallest inside corner radius | 3.2 mm general, 1.7 mm for small features | 6 mm and 1/8 inch cutters, plus margin |
| Deepest pocket | 17 mm with the 6 mm cutter, 12 mm with the 1/8 inch | Cutting lengths of the cutters owned |
| Undercuts | None | Three-axis cutting; the 4th axis is for round parts |
| Setups per part | Two at most, located by the 3D probe | Each extra setup adds error |
| Threads | M3 to M5, thread-milled or hand-tapped | Cutter sizes available |
| Tolerance assumed in simulations | Plus or minus 0.05 mm | ASSUMPTION until a calibration cut on the delivered machine |

### Risks

- The mill has not shipped. Its capabilities are the maker's claims. If it is late, Gate 5 waits; there is no outside-shop fallback under this decision.
- The owner will be learning to mill metal on these parts. The plan is to cut the simplest part first and to make every part cuttable from stock that is cheap to replace.

## 2026-12-23: Earlier decisions

Recorded in `gate0_answers.md`: phone is an iPhone 18 Pro Max in a Mous Limitless case, watch is an Ultra 3 with a fabric loop band, compact footprint, walnut with a gunmetal metal, puck retention to be decided from Gate 3 coupons, and the three-concept slate.
