"""
DOCK SETTINGS -- the one place every dimension lives.  All lengths in mm.

Rules:
  * MEASURE means "no trustworthy number yet" -- it is on the measuring sheet
    (docs/gate0_measuring_sheet.pdf).  The model refuses to build a part that
    depends on a MEASURE value.
  * Every number carries a note saying where it came from.
  * Change a number here and everything downstream follows.
"""
MEASURE = None

# ---- Layout ---------------------------------------------------------------
MIRROR = False          # one switch flips the whole dock left-for-right
# Preliminary (Gate 0 answers): nightstand on owner's LEFT, right hand reaches
# across -> phone at headboard end, watch at foot end.  Confirm at Gate 1.
FOOTPRINT_MAX = (200.0, 100.0)  # owner's 'compact' limit, width x depth

# ---- Shop: what the machines can make (docs/shop_inventory.md) --------------
# Makera A1S ATC, maker's figures read 2026-12-24.  Not yet delivered; every
# value is re-checked with a calibration cut before a final part depends on it.
ALL_PARTS_IN_HOUSE = True                 # owner's decision 2026-12-25: no ordered manufacturing
MILL_WORK_AREA     = (300.0, 150.0, 130.0)  # X, Y, Z with the tool rack fitted
MILL_PART_MAX      = (280.0, 130.0, 100.0)  # design limit: work area less clamps and cutter length
MILL_ROTARY_MAX    = (85.0, 180.0)        # diameter, length on the 4th axis, with margin
MILL_CORNER_R_MIN  = 3.2                  # smallest inside corner, 6 mm cutter
MILL_CORNER_R_FINE = 1.7                  # smallest inside corner, 1/8 inch cutter
MILL_POCKET_MAX    = 17.0                 # deepest pocket, 6 mm cutter
MILL_POCKET_FINE   = 12.0                 # deepest pocket, 1/8 inch cutter
MILL_TOLERANCE     = 0.05                 # ASSUMPTION for simulations until the calibration cut
METALS_ALLOWED     = ("brass 360", "aluminum 6061")   # near the pucks. Mild steel: hidden ballast only (magnetic)
PRINT_TOLERANCE    = 0.15                 # ASSUMPTION for FDM parts; refined by the Gate 3 coupons

# ---- Phone / AirPods puck (Apple MagSafe Charger) --------------------------
# Maker-reported, NOT from Apple.  Used for early sketches only; replaced by
# caliper readings (sheet rows A-L) before any fit dimension depends on them.
PUCK_2020_DIA   = 55.95   # unverified, maker-reported
PUCK_2020_THICK = 5.44    # unverified, maker-reported
PUCK_2024_DIA   = 55.49   # unverified, maker-reported
PUCK_2024_THICK = 4.53    # unverified, maker-reported
PUCK_FUTURE_GROWTH = 3.0  # "imaginary puck 3 mm larger" test case (Gate 2)

PHONE_PUCK_DIA        = MEASURE  # sheet A
PHONE_PUCK_THICK      = MEASURE  # sheet B
PHONE_PUCK_WALL_H     = MEASURE  # sheet C  straight part of the side wall
PHONE_COLLAR_DIA      = MEASURE  # sheet D
PHONE_COLLAR_LEN      = MEASURE  # sheet E
PHONE_CABLE_DIA       = MEASURE  # sheet F  (maker-reported ~3 mm)
PHONE_COLLAR_OFFSET   = MEASURE  # sheet G
PHONE_PLUG_W          = MEASURE  # sheet H
PHONE_PLUG_T          = MEASURE  # sheet J
PHONE_PLUG_LEN        = MEASURE  # sheet K
# AirPods position uses the same charger model; measured separately as a check.

# ---- Watch puck (Apple Watch USB-C Magnetic Fast Charger) ------------------
WATCH_PUCK_DIA      = MEASURE
WATCH_PUCK_THICK    = MEASURE
WATCH_PUCK_WALL_H   = MEASURE
WATCH_COLLAR_DIA    = MEASURE
WATCH_COLLAR_LEN    = MEASURE
WATCH_CABLE_DIA     = MEASURE
WATCH_COLLAR_OFFSET = MEASURE
WATCH_PLUG_W        = MEASURE
WATCH_PLUG_T        = MEASURE
WATCH_PLUG_LEN      = MEASURE

# ---- Devices ----------------------------------------------------------------
# Bare iPhone 18 Pro Max, from Apple's tech specs page (read 2026-12-23).
# Apple's compare page lists the 17 Pro Max at the same H / W / D, but 233 g.
# Apple publishes NO camera-plateau or MagSafe-ring position, so the in-case
# rows below stay MEASURE.  Bare numbers are for sketches and sanity checks.
PHONE_BARE_W      = 78.0    # Apple spec
PHONE_BARE_H      = 163.4   # Apple spec
PHONE_BARE_T      = 8.75    # Apple spec (body, not the camera plateau)
PHONE_BARE_MASS_G = 249     # Apple spec (17 Pro Max: 233)
PHONE_W_IN_CASE      = MEASURE  # sheet P1
PHONE_H_IN_CASE      = MEASURE  # sheet P2
PHONE_T_IN_CASE      = MEASURE  # sheet P3
CAMERA_PLATEAU_H     = MEASURE  # sheet P4  above the case back
PUCK_TO_PLATEAU_GAP  = MEASURE  # sheet P5  puck edge to plateau edge
PHONE_MASS_G         = MEASURE  # sheet P6
SWEEP_CLEARANCE_MIN  = 2.0      # requirement: Gate 2 phone sweep test

# ---- Forces (newtons; 1 kgf on the scale = 9.81 N) --------------------------
PULL_PHONE_STRAIGHT_N = MEASURE  # sheet T1
PULL_PHONE_SLIDE_N    = MEASURE  # sheet T2
PULL_WATCH_N          = MEASURE  # sheet T3
PULL_AIRPODS_N        = MEASURE  # sheet T4
HOLD_SAFETY_FACTOR    = 1.5      # requirement: lift / tip / slide test
ARM_LOAD_STRENGTH_N   = 50.0     # requirement: safety factor >= 3
ARM_LOAD_STIFFNESS_N  = 10.0     # requirement: < 0.5 mm deflection

WATCH_CABLE_LEN_M = 1.0   # Apple store 2026-12-23: only a 1 m version listed

# ---- Power (verified 2026-12-23 against Apple support pages) ----------------
PHONE_ADAPTER_MIN_W = 30   # Apple 105047: "30W or greater", 15V/2.0A or higher
WATCH_ADAPTER_MIN_W = 5    # Apple 102454: USB-PD of 5W or greater
# Apple 122696: multi-port chargers "maximum power output might be reduced"
# -> default plan is one dedicated port/brick per device.
