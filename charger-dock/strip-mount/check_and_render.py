"""Insertion check, snap-ear hand calculation, and line drawings of the mount with the strip in place."""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from build123d import *
import settings as s, build as B

part = B.build()
cup_only = part & B.box(-60, 60, -10, 60, -1, 90)          # ears flex, so they are checked by hand below

print("INSERTION: strip leaned back, lowered into the cup until its front-bottom corner lands")
for tilt in (1.0, 2.0):
    land = s.STRIP_D * math.sin(math.radians(tilt)) + 0.01      # lift at which the low corner touches the shelf
    worst = 0.0
    for lift in (10.0, 6.0, 3.0, land):
        c = cup_only & B.strip_dummy(tilt_deg=tilt, lift=lift)
        worst = max(worst, c.volume if c else 0.0)
    top_fwd = s.EAR_Y0 * math.sin(math.radians(tilt))
    print(f"  tilt {tilt} deg: worst interference {worst:.3f} mm3; top sits {top_fwd:.1f} mm forward of seated (barbs are {s.BARB_IN} mm)")

print("PROOF THE CHECK CAN FAIL: same test with the cup 1 mm too shallow")
old = s.CLEAR_D; s.CLEAR_D = -1.0
import importlib; importlib.reload(B)
bad = B.build() & B.box(-60, 60, -10, 60, -1, 90)
s.CLEAR_D = old; importlib.reload(B)
c = bad & B.strip_dummy()
print(f"  interference {c.volume if c else 0:.1f} mm3  ->  {'CAUGHT' if c and c.volume > 1 else 'NOT CAUGHT'}")

# snap ear: cantilever, tip pushed sideways by the barb height
E_petg = 2000.0                      # MPa, typical printed PETG (assumption)
L = B.z_front - s.PLATE_T            # free length of the ear
b = s.EAR_Y1 - s.EAR_Y0
I = b * s.EAR_T ** 3 / 12
force = 3 * E_petg * I * s.BARB_IN / L ** 3
strain = 1.5 * s.EAR_T * s.BARB_IN / L ** 2
print(f"SNAP EAR (hand calc): length {L:.1f} mm, push to open {force:.1f} N per ear, peak strain {strain*100:.2f}% (PETG is safe to about 2%)")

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
