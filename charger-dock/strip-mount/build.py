"""Builds the strip mount, checks it, and writes STEP / STL files to out/."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build123d import *
import settings as s

inner_w = s.STRIP_W + 2 * s.CLEAR_W
W = inner_w + 2 * s.WALL_T
z_back = s.PLATE_T + s.FOOT_H                    # strip's back face
z_front = z_back + s.STRIP_D + s.CLEAR_D         # just in front of strip's front face
z_cup = z_front + s.RETURN_T

def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)

def build():
    plate = box(-W / 2, W / 2, -s.FLOOR_T, s.STRIP_LEN, 0, s.PLATE_T)
    plate = fillet(plate.edges().filter_by(Axis.Z).group_by(Axis.Y)[-1], 4)
    floor = box(-W / 2, W / 2, -s.FLOOR_T, 0, s.PLATE_T, z_cup)
    part = plate + floor
    for sx in (-1, 1):
        xa, xb = sorted((sx * inner_w / 2, sx * W / 2))
        part += box(xa, xb, 0, s.CUP_H, s.PLATE_T, z_cup)                        # cup side wall
        xr = sorted((sx * (inner_w / 2 - s.RETURN_IN), sx * W / 2))
        part += box(xr[0], xr[1], 0, s.CUP_H, z_front, z_cup)                    # front return
        xe = sorted((sx * inner_w / 2, sx * (inner_w / 2 + s.EAR_T)))
        part += box(xe[0], xe[1], s.EAR_Y0, s.EAR_Y1, s.PLATE_T, z_front + s.BARB_LEN)   # snap ear
        xi = sx * inner_w / 2
        tri = Polygon((xi, z_front), (xi - sx * s.BARB_IN, z_front), (xi, z_front + s.BARB_LEN), align=None)
        barb = extrude(Plane.XZ * tri, s.EAR_Y1 - s.EAR_Y0)
        barb = Pos(0, s.EAR_Y0 - barb.bounding_box().min.Y, 0) * barb         # place it by its real position
        part += barb
    part += box(-W / 2, W / 2, 0, s.LIP_H, z_front, z_cup)                       # low front lip
    # cord slot: round at the collar, open to the front
    sw = s.COLLAR_DIA + s.SLOT_CLEAR
    zc = z_back + s.COLLAR_FROM_BACK
    slot = Pos(0, 0, zc) * Rot(90, 0, 0) * Cylinder(sw / 2, 40)
    slot += box(-sw / 2, sw / 2, -20, 20, zc, z_cup + 5)
    part -= slot
    for y in s.SCREW_Y:                                                         # optional screws
        part -= Pos(0, y, s.PLATE_T / 2) * Cylinder(s.SCREW_D / 2, s.PLATE_T + 1)
        part -= Pos(0, y, s.PLATE_T - 1.1) * Cone(s.SCREW_D / 2, s.SCREW_D / 2 + 2.2, 2.2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return part

def strip_dummy(tilt_deg=0.0, lift=0.0):
    b = box(-s.STRIP_W / 2, s.STRIP_W / 2, 0, s.STRIP_LEN, z_back, z_back + s.STRIP_D)
    collar = Pos(0, -7.5, z_back + s.COLLAR_FROM_BACK) * Rot(90, 0, 0) * Cylinder(s.COLLAR_DIA / 2, 15)
    d = b + collar
    if tilt_deg or lift:
        d = Pos(0, lift, 0) * (Rot(0, 0, 0) * d)
        d = d.rotate(Axis((0, lift, z_back), (1, 0, 0)), tilt_deg)    # top leans away from the plate
    return d

if __name__ == "__main__":
    part = build()
    out = os.path.join(os.path.dirname(__file__), "out")
    solids = part.solids()
    bb = part.bounding_box()
    print(f"valid={part.is_valid}  solids={len(solids)}  volume={part.volume/1000:.1f} cm3  PETG mass={part.volume/1000*1.27:.0f} g")
    print(f"size  X {bb.size.X:.1f}  Y {bb.size.Y:.1f}  Z {bb.size.Z:.1f} mm")
    seated = strip_dummy()
    clash = (part & seated)
    print(f"interference with seated strip: {clash.volume if clash else 0:.3f} mm3")
    # keep-clear checks
    print(f"cup wall top {s.CUP_H} vs lowest side outlet {s.SIDE_OUTLET_FROM_BOTTOM}: margin {s.SIDE_OUTLET_FROM_BOTTOM - s.CUP_H:.2f}")
    print(f"front lip top {s.LIP_H} vs switch {s.SWITCH_FROM_BOTTOM}: margin {s.SWITCH_FROM_BOTTOM - s.LIP_H:.2f}")
    print(f"ear bottom {s.EAR_Y0} vs highest side outlet {s.STRIP_LEN - s.SIDE_OUTLET_FROM_TOP:.2f}: margin {s.EAR_Y0 - (s.STRIP_LEN - s.SIDE_OUTLET_FROM_TOP):.2f}")
    print(f"ear top {s.EAR_Y1} is {s.STRIP_LEN - s.EAR_Y1:.1f} below the strip's top end")
    export_step(part, os.path.join(out, "strip_mount.step"))
    export_stl(part, os.path.join(out, "strip_mount.stl"))
    # fit-check coupons: the cup end and the ear end, cut from the same model
    cup = part & box(-50, 50, -10, 22, -1, 80)
    ears = part & box(-50, 50, s.EAR_Y0 - 8, 200, -1, 80)
    export_stl(cup, os.path.join(out, "fitcheck_cup.stl"))
    export_stl(ears, os.path.join(out, "fitcheck_ears.stl"))
    print(f"coupons: cup {cup.volume/1000*1.27:.0f} g, ears {ears.volume/1000*1.27:.0f} g")
