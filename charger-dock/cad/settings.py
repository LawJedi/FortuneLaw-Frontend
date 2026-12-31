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
MIRROR = True           # one switch flips the whole dock left-for-right
# Gate 1 recommendation (nightstand on owner's LEFT): True puts the phone at the
# foot end and the watch at the headboard end.  Seen from the pillow, all three
# devices then stay visible in portrait and landscape; with False the phone hides
# the AirPods and crowds the watch.  This reverses the Gate 0 guess.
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

PHONE_PUCK_DIA        = 55.51    # sheet A, measured; owner confirmed 55.51 on 2026-12-30
PHONE_PUCK_THICK      = 4.54     # sheet B, measured
PHONE_PUCK_WALL_H     = 4.40     # sheet C, measured: straight part of the side wall
PHONE_COLLAR_DIA      = 0.0      # sheet D: no collar; the cable leaves the puck directly
PHONE_COLLAR_LEN      = 0.0      # sheet E: no collar
PHONE_CABLE_DIA       = 3.1      # sheet F, measured
PHONE_COLLAR_OFFSET   = MEASURE  # sheet G: not applicable without a collar; cable exit height still to measure
PHONE_PLUG_W          = 12.43    # sheet H, measured
PHONE_PLUG_T          = 6.60     # sheet J, measured
PHONE_PLUG_LEN        = 19.41    # sheet K, measured
PHONE_CABLE_LEN       = 1023.94  # sheet L, measured
PHONE_PUCK_RIM_W      = 3.64     # sheet M, measured: metal rim around the white face
PUCK_MODEL            = "A3502"  # both MagSafe chargers; on Apple's 25 W list
# AirPods position uses the same charger model; measured separately as a check.

# ---- Watch puck (Apple Watch USB-C Magnetic Fast Charger) ------------------
WATCH_PUCK_DIA      = 27.65    # measured 2026-12-27; model A3277
WATCH_PUCK_THICK    = 6.12     # measured
WATCH_PUCK_WALL_H   = 5.82     # measured
WATCH_COLLAR_DIA    = 0.0      # no collar (owner, 2026-12-30)
WATCH_COLLAR_LEN    = MEASURE
WATCH_CABLE_DIA     = 3.1      # measured
WATCH_COLLAR_OFFSET = MEASURE
WATCH_PLUG_W        = 12.43    # measured
WATCH_PLUG_T        = 6.30     # measured
WATCH_PLUG_LEN      = 24.26    # measured
WATCH_CABLE_LEN     = 939.8    # measured (shorter than the MagSafe cables)
WATCH_PUCK_RIM_W    = 0.53     # measured

# ---- Devices ----------------------------------------------------------------
# Bare iPhone 18 Pro Max, from Apple's tech specs page (read 2026-12-23).
# Apple's compare page lists the 17 Pro Max at the same H / W / D, but 233 g.
# Apple publishes NO camera-plateau or MagSafe-ring position, so the in-case
# rows below stay MEASURE.  Bare numbers are for sketches and sanity checks.
PHONE_BARE_W      = 78.0    # Apple spec
PHONE_BARE_H      = 163.4   # Apple spec
PHONE_BARE_T      = 8.75    # Apple spec (body, not the camera plateau)
PHONE_BARE_MASS_G = 249     # Apple spec (17 Pro Max: 233)
PHONE_W_IN_CASE      = 82.38    # sheet P1, measured
PHONE_W_AT_BUTTONS   = 84.09    # sheet P1 note: across the buttons
PHONE_H_IN_CASE      = 169.86   # sheet P2, measured
PHONE_T_IN_CASE      = 13.41    # sheet P3, measured
CAMERA_PLATEAU_H     = 3.16     # sheet P4, measured: above the case back
PUCK_TO_PLATEAU_GAP  = 6.72     # sheet P5, measured: puck edge to plateau edge
PUCK_TO_CASE_BOTTOM  = MEASURE  # P7, to come: puck edge to the case's bottom end
RING_ABOVE_CENTRE_MAX = 8.0     # ASSUMPTION until P7: magnet ring no more than this far above the phone's centre
PHONE_MASS_G         = 304      # sheet P6, measured
WATCH_MASS_G         = 75       # sheet W1, measured
BAND_W               = 25.28    # sheet W2, measured
BAND_LOOP_REACH      = 109.54   # sheet W3, measured: back of watch to far end of the loose loop
PODS_CASE_WHT        = (65.86, 52.17, 34.0)   # sheet Q1, measured, in its protective cover
PODS_MASS_G          = 118      # sheet Q2, measured
SWEEP_CLEARANCE_MIN  = 2.0      # requirement: Gate 2 phone sweep test

# ---- Forces (newtons; 1 kgf on the scale = 9.81 N) --------------------------
# The luggage scale could not resolve these.  ESTIMATES, deliberately high.
# Only public figure found: a forum post citing 600-900 gf (6-9 N); unverified.
PULL_PHONE_STRAIGHT_N = 12.0     # ESTIMATE: above the top of the reported range
PULL_PHONE_SLIDE_N    = 12.0     # ESTIMATE: sliding usually takes less than a straight pull; set equal to be safe
PULL_WATCH_N          = 5.0      # ESTIMATE, high
PULL_AIRPODS_N        = 5.0      # ESTIMATE, high
HOLD_SAFETY_FACTOR    = 1.5      # requirement: lift / tip / slide test
ARM_LOAD_STRENGTH_N   = 50.0     # requirement: safety factor >= 3
ARM_LOAD_STIFFNESS_N  = 10.0     # requirement: < 0.5 mm deflection

WATCH_CABLE_LEN_M = 1.0   # Apple store 2026-12-23: only a 1 m version listed

# ---- Power (verified 2026-12-23 against Apple support pages) ----------------
PHONE_ADAPTER_MIN_W = 30   # Apple 105047: "30W or greater", 15V/2.0A or higher
WATCH_ADAPTER_MIN_W = 5    # Apple 102454: USB-PD of 5W or greater
# Apple 122696: multi-port chargers "maximum power output might be reduced"
# -> default plan is one dedicated port/brick per device.

# =============================================================================
# GATE 2 DESIGN -- Concept B (walnut deck), option 2 (steel plate, aluminum posts)
# Owner's decisions 2026-12-30/31.  Un-mirrored coordinates: X along the base,
# Y front to back, Z up from the table.  MIRROR flips X at the end.
# =============================================================================
BASE_L, BASE_D = 200.0, 101.6     # steel bar is 4 inch (101.6) wide as bought; only its length is cut
CORK_T    = 3.0                   # cork sheet under the plate; hides the button-head bolts
STEEL_T   = 25.4                  # 1 inch cold-finished steel bar, drilled and tapped only
DECK_T    = 13.0                  # walnut deck
DECK_INSET = 6.0                  # steel shows as a step all round; the rear step is the cable tray
PHONE_TILT = 15.0
PHONE_X, PHONE_Y = 156.3, 2.0     # magnet-ring centre (un-mirrored); far enough forward that the socket clears an AirPods case behind it
WATCH_X, WATCH_FACE_Y = 37.0, 30.0
WATCH_RISE = 34.0                 # watch puck centre above the deck
WATCH_CASE = (49.0, 44.0, 12.0)   # Apple's published size for the Ultra 3 (watch comparison page, read 2026-12-31)
PODS_X, PODS_Y = 107.3, 50.8

# Cartridge M (MagSafe puck).  THE FROZEN INTERFACE: body diameter, bolt circle, seat depth.
# Distances are measured back from the puck's charging face.
CM_BODY_OD   = 76.0     # frozen
CM_BOLT_R    = 34.5     # frozen: 3 x M3 on this radius, at 12, 4 and 8 o'clock (leaves room for a puck 3 mm larger)
CM_HOLE_D    = 3.6      # clearance holes for the M3 screws
CM_SEAT      = 17.1     # frozen: puck face to the seat the cartridge body lands on
CM_BODY_T    = 8.0
CM_BOSS_D    = 55.0     # raised boss under the thermal pad
CM_FLANGE_T  = 1.8      # insert's flange, clamped by the three screws
CM_RING_OD   = 63.5     # insert ring round the puck; limited by the camera-plateau sweep
LIP_T, LIP_OVER = 0.5, 1.2   # thin front lip over the puck's 3.64 mm metal rim (retention option A)
PAD_T        = 1.0      # replaceable thermal pad behind every puck
INSERT_CLEAR = 0.30     # insert bore minus puck diameter
SOCKET_OD    = 84.0     # aluminum socket behind the phone
SOCKET_BORE  = 76.2
SOCKET_WALL_TOP = 11.5  # socket wall starts this far behind the puck face
SOCKET_FLOOR_T  = 5.0

# Cartridge W (watch puck): same idea, smaller
CW_BODY_OD, CW_BOLT_R, CW_SEAT, CW_BODY_T, CW_BOSS_D, CW_RING_OD = 46.0, 19.6, 18.7, 8.0, 26.0, 33.5
CW_BORE = 46.2

# Phone arm: a flat "fin" cut from 1.25 inch aluminum plate (a 2D outline, no angled setups)
FIN_T        = 30.0
FIN_FACE_DX  = -4.25    # fin's inner face relative to the puck's centre plane
FIN_TOP_U    = 24.0     # fin top, above the ring centre, measured along the phone
FIN_TOP_LEN  = 16.0
FIN_HEEL_Y   = 94.0
FIN_TOE_Y    = 48.0     # front of the fin's foot
FIN_KNEE_U   = -50.0    # below the socket the fin's front edge turns back, running just above the deck to the toe
CABLE_SLOT_W = 5.0
COVER_T      = 2.0
PED_W, PED_T = 52.0, 19.05   # watch upright, from 3/4 inch aluminum plate
BEND_R       = 5 * 3.1  # minimum cable bend radius (requirement: 5 x cable diameter)
CABLE_Z_IN_PUCK = 2.27  # cable centre behind the puck face: half the thickness; owner confirmed the cable is centred (2026-12-31)

# Process limits and tolerances used by the Gate 2 tests (ASSUMPTIONS until Gate 3 coupons and the mill's calibration cut)
MIN_WALL = dict(asa=1.2, asa_flat=0.4, alu=1.5, walnut=4.0)
TOL_SIGMA = dict(print=0.06, mill=0.02, router=0.08, spot_drill=0.05, puck=0.03)   # one standard deviation, mm
WOOD_MOVE = 0.75      # walnut deck, +/- mm across its 90 mm width over a Utah year (calculated from 0.27% per 1% moisture, +/-3%)
