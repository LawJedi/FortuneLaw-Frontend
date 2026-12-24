"""Insertion check, snap-ear hand calculation, and line drawings of the mount with the strip in place."""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from build123d import *
import settings as s, build as B

part = B.build()
cup_only = part & B.box(-60, 60, -10, 60, -1, 90)          # ears flex, so they are checked by hand below

print("INSERTION: strip pushed straight back into the ears while raised above the cup, then slid down")
start = s.CUP_H + 0.5
worst = 0.0
for lift in (start, 9.0, 6.0, 3.0, 0.0):
    c = cup_only & B.strip_dummy(lift=lift)
    v = c.volume if c else 0.0
    worst = max(worst, v)
    print(f"  raised {lift:>4.1f} mm: interference with the cup, shelf and cord slot {v:.3f} mm3")
print(f"  headroom needed above the strip: {start:.1f} mm")
print("PROOF THE CHECK CAN FAIL: same test with the cup 1 mm too shallow")
old = s.CLEAR_D; s.CLEAR_D = -1.0
import importlib; importlib.reload(B)
bad = B.build() & B.box(-60, 60, -10, 60, -1, 90)
s.CLEAR_D = old; importlib.reload(B)
c = bad & B.strip_dummy()
print(f"  interference {c.volume if c else 0:.1f} mm3  ->  {'CAUGHT' if c and c.volume > 1 else 'NOT CAUGHT'}")

# snap ears: cantilevers pushed sideways by the bevel (hand calculation)
E_petg = 2000.0                      # MPa, typical printed PETG (assumption)
L = B.bevel_z(s.STRIP_W / 2 - s.CATCH_IN / 2) - s.PLATE_T     # plate to the middle of the catch
b = s.EAR_Y1 - s.EAR_Y0
I = b * s.EAR_T ** 3 / 12
k = 3 * E_petg * I / L ** 3                                   # N per mm of sideways ear movement
slope = s.BEVEL_IN / s.BEVEL_DEPTH                            # ear opens this many mm per mm the strip moves forward
pre_x = s.EAR_PRELOAD * slope
hold_per_mm = 2 * k * slope * slope                           # both ears, friction ignored (conservative)
strain = 1.5 * s.EAR_T * s.CATCH_IN / L ** 2
print("SNAP EARS (hand calc, friction ignored):")
print(f"  ear stiffness {k:.1f} N/mm; resting squeeze on the strip {2 * k * pre_x * slope:.0f} N")
print(f"  a forward pull moves the strip's top {1 / hold_per_mm * 30:.2f} mm per 30 N")
print(f"  to release: spread each ear {s.CATCH_IN:.0f} mm = {k * s.CATCH_IN:.0f} N; peak strain {strain * 100:.2f}% (PETG is safe to about 2%)")
print(f"  to push in: about {2 * k * s.CATCH_IN * s.CATCH_IN / s.LEAD_IN:.0f} N on the strip")

# drawings
out = os.path.join(os.path.dirname(__file__), "out")
strip = B.strip_dummy()
views = {"front": ((0, 0, 400), (0, 1, 0)), "side": ((400, 0, 0), (0, 1, 0)), "angle": ((260, 180, 330), (0, 1, 0))}
for name, (origin, up) in views.items():
    exp = ExportSVG(scale=2.2)
    exp.add_layer("mount", line_color=(20, 20, 20), line_weight=0.5)
    exp.add_layer("mhid", line_color=(150, 150, 150), line_weight=0.2, line_type=LineType.ISO_DOT)
    exp.add_layer("strip", line_color=(30, 90, 200), line_weight=0.3)
    vis, hid = part.project_to_viewport(origin, up, look_at=(0, 74, 25))
    exp.add_shape(vis, layer="mount"); exp.add_shape(hid, layer="mhid")
    v2, _ = strip.project_to_viewport(origin, up, look_at=(0, 74, 25))
    exp.add_shape(v2, layer="strip")
    exp.write(os.path.join(out, f"view_{name}.svg"))
print("drawings written")
