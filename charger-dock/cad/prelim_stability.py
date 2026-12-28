"""Gate 0 hand calculations from the measuring sheet.  CALCULATED, not simulated or tested."""
import math, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import settings as s

# 1. Phone sweep: what may sit behind the phone without touching the camera plateau
r_puck = s.PHONE_PUCK_DIA / 2
r_head = r_puck + s.PUCK_TO_PLATEAU_GAP - s.SWEEP_CLEARANCE_MIN
z_free = s.CAMERA_PLATEAU_H + s.SWEEP_CLEARANCE_MIN
print(f"Head behind the phone: max diameter {2*r_head:.2f} mm within {z_free:.2f} mm of the case back; "
      f"clamp wall available {r_head - r_puck:.2f} mm")
print(f"Puck is {s.PHONE_PUCK_THICK} mm thick, so its back sits {z_free - s.PHONE_PUCK_THICK:.2f} mm inside that zone; "
      f"beyond {z_free:.2f} mm the head may be any size")

# 2. Height: the phone's far corner must clear whatever is under it through a full turn
half_w, h = s.PHONE_W_AT_BUTTONS / 2, s.PHONE_H_IN_CASE
for label, drop in (("ring centred on the phone", h / 2), ("ring 8 mm above centre", h / 2 + 8)):
    reach = math.hypot(half_w, drop)
    print(f"Sweep radius if {label}: {reach:.1f} mm (+{s.SWEEP_CLEARANCE_MIN} clearance = {reach + s.SWEEP_CLEARANCE_MIN:.1f})")

# 3. Mass needed so a forward pull on the phone does not tip or slide the dock
depth = s.FOOTPRINT_MAX[1]
arm = depth / 2 / 1000                      # centre of mass assumed mid-depth
for pull in (6.0, 9.0, s.PULL_PHONE_STRAIGHT_N):
    f = pull * s.HOLD_SAFETY_FACTOR
    for height in (0.100, 0.125):           # puck centre above the table: phone overhanging the base, or above it
        m_tip = f * height / (9.81 * arm)
        m_slide = f / (9.81 * 0.5)          # friction coefficient 0.5 assumed for rubber or cork feet
        print(f"Pull {pull:>4.1f} N x{s.HOLD_SAFETY_FACTOR}: puck at {height*1000:.0f} mm -> tip needs {m_tip:.1f} kg, slide needs {m_slide:.1f} kg")
vol = s.FOOTPRINT_MAX[0] * depth / 1000      # cm3 per mm of thickness
print(f"Solid brass at the full {s.FOOTPRINT_MAX[0]:.0f} x {depth:.0f} mm footprint weighs {vol*8.5/1000*10:.2f} kg per 10 mm of thickness")

# 4. Cables
print(f"Channel must pass a {s.PHONE_PLUG_W} x {s.PHONE_PLUG_T} mm plug; minimum bend radius {5*s.PHONE_CABLE_DIA:.1f} mm")
print(f"Cable left for the run to the power strip if the dock uses 250 mm inside: MagSafe {s.PHONE_CABLE_LEN-250:.0f} mm, watch {s.WATCH_CABLE_LEN-250:.0f} mm")
