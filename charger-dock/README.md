# Charger Dock

A permanent three-device dock (iPhone, Apple Watch, AirPods) with replaceable, unmodified Apple chargers.

| Path | What it is |
|---|---|
| `docs/00_build_prompt.md` | The original brief |
| `docs/gate0_questions.md` | Gate 0 questions, conflicts, verified facts, cost |
| `docs/gate0_answers.md` | Your answers and what they change |
| `docs/shop_inventory.md` | Machines on hand, including the Makera A1S mill, and what each can do |
| `docs/gate0_measurements.md` | The filled-in sheet, transcribed, with first calculations |
| `docs/gate1_concepts.md` | Gate 1: three concepts, numbers, recommendation. Renders in `docs/gate1/` |
| `cad/concepts.py` | The concept models and their checks |
| `docs/gate1_decision.md` | Gate 1 decision and the metal options |
| `docs/gate2_results.md` | Gate 2: the design, all test results, the one failure, costs. Renders in `docs/gate2/` |
| `cad/dock.py` | The full Gate 2 model |
| `cad/gate2_tests.py` | The eleven virtual tests |
| `out_gate2/` | Raw test output |
| `docs/brief_changes.md` | Decisions that override the brief, such as all fabrication in house |
| `strip-mount/` | The power strip mount (side project, printed and fit-checked) |
| `docs/gate0_shopping_list.md` | Chargers and bricks to buy, with links |
| `docs/gate0_measuring_sheet.pdf` | Print this and fill it in |
| `cad/settings.py` | Every dimension, in one commented file |

Software: Python with build123d. To rebuild the environment: `python3 -m venv .venv && .venv/bin/pip install -r requirements.txt`.

Current gate: **2, full design and virtual tests delivered; waiting for the owner.**
