"""Builds the strip mount, checks it, and writes STEP / STL files to out/."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from build123d import *
import settings as s

inner_w = s.STRIP_W + 2 * s.CLEAR_W
W = inner_w + 2 * s.WALL_T
z_back = s.PLATE_T + s.FOOT_H                    # strip's back face
z_face = z_back + s.STRIP_D                      # strip's front face
z_front = z_face + s.CLEAR_D                     # just in front of it
z_cup = z_front + s.RETURN_T

def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)

def bevel_z(x_abs, shift=0.0):
    """Depth of the strip's bevelled surface at a distance x_abs from the centre line."""
    return z_face - s.BEVEL_DEPTH * (x_abs - (s.STRIP_W / 2 - s.BEVEL_IN)) / s.BEVEL_IN + shift

def prism_xz(points, y0, y1):
    """Extrude an X-Z outline along Y between y0 and y1."""
    p = extrude(Plane.XZ * Polygon(*points, align=None), y1 - y0)
    return Pos(0, y0 - p.bounding_box().min.Y, 0) * p

def prism_yz(points, x0, x1):
    """Extrude a Y-Z outline along X between x0 and x1."""
    p = extrude(Plane.YZ * Polygon(*points, align=None), x1 - x0)
    return Pos(x0 - p.bounding_box().min.X, 0, 0) * p

def adapter_window():
    """(y0, y1, z0, z1, r): the lowest side outlet's adapter outline plus clearance."""
    yc = s.SIDE_OUTLET_FROM_BOTTOM + s.SLOT_SPAN_ALONG / 2
    zc = z_back + s.SLOT_CENTRE_FROM_BACK
    c = s.ADAPTER_CLEAR
    return (yc - s.ADAPTER_ALONG / 2 - c, yc + s.ADAPTER_ALONG / 2 + c,
            zc - s.ADAPTER_ACROSS / 2 - c, zc + s.ADAPTER_ACROSS / 2 + c, s.ADAPTER_CORNER_R + c)

def build():
    plate = box(-W / 2, W / 2, -s.FLOOR_T - s.GUSSET_DROP, s.STRIP_LEN, 0, s.PLATE_T)
    plate = fillet(plate.edges().filter_by(Axis.Z).group_by(Axis.Y)[-1], 4)
    floor = box(-W / 2, W / 2, -s.FLOOR_T, 0, s.PLATE_T, z_cup)
    part = plate + floor
    xi, xr = inner_w / 2, s.STRIP_W / 2 - s.CATCH_IN
    ear_tip = bevel_z(xr, -s.EAR_PRELOAD) + s.LEAD_IN
    for sx in (-1, 1):
        xa, xb = sorted((sx * xi, sx * W / 2))
        part += box(xa, xb, 0, s.CUP_H, s.PLATE_T, z_cup)                        # cup side wall
        part += prism_xz([(sx * xi, bevel_z(xi, s.CUP_GAP)), (sx * xr, bevel_z(xr, s.CUP_GAP)),
                          (sx * xr, z_cup), (sx * xi, z_cup)], 0, s.CUP_H)          # cup catch, follows the bevel
        xe = sorted((sx * xi, sx * (xi + s.EAR_T)))
        part += box(xe[0], xe[1], s.EAR_Y0, s.EAR_Y1, s.PLATE_T, ear_tip)        # snap ear
        part += prism_xz([(sx * xi, bevel_z(xi, -s.EAR_PRELOAD)), (sx * xr, bevel_z(xr, -s.EAR_PRELOAD)),
                          (sx * xi, ear_tip)], s.EAR_Y0, s.EAR_Y1)                  # ear catch + lead-in ramp
    if s.BOTTOM_EDGE_BEVELLED:                                                   # front lip follows the bottom bevel
        zb = lambda y: z_face - s.BEVEL_DEPTH * (1 - y / s.BEVEL_IN) + s.CUP_GAP
        part += prism_yz([(0, zb(0)), (s.CATCH_IN, zb(s.CATCH_IN)), (s.CATCH_IN, z_cup), (0, z_cup)], -W / 2, W / 2)
    else:
        part += box(-W / 2, W / 2, 0, s.LIP_H, z_front, z_cup)                   # plain low front lip
    for sx in (-1, 1):                                                           # ribs bracing the shelf from below
        x0, x1 = sorted((sx * W / 2, sx * (W / 2 - s.GUSSET_T)))
        part += prism_yz([(-s.FLOOR_T, s.PLATE_T), (-s.FLOOR_T, z_cup - 6), (-s.FLOOR_T - s.GUSSET_DROP, s.PLATE_T)], x0, x1)
    # cut the cup's side walls to clear the adapter in the lowest side outlets
    y0, y1, z0, z1, r = adapter_window()
    if y0 < 0.8:
        y0 = 0.0                                                                 # no paper-thin sliver of wall
    win = extrude(Plane.YZ * Pos((y0 + y1) / 2, (z0 + z1) / 2) * RectangleRounded(y1 - y0, z1 - z0, r), 100, both=True)
    win += box(-100, 100, y0, y0 + r, z0, z1) if y0 == 0.0 else Part()           # square the bottom corners at the shelf
    for sx in (-1, 1):
        xa, xb = sorted((sx * xi, sx * (W / 2 + 1)))
        part -= win & box(xa, xb, -1, 200, -50, 200)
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
    h, f = s.STRIP_W / 2, s.STRIP_W / 2 - s.BEVEL_IN
    b = prism_xz([(-h, z_back), (h, z_back), (h, z_face - s.BEVEL_DEPTH), (f, z_face),
                  (-f, z_face), (-h, z_face - s.BEVEL_DEPTH)], 0, s.STRIP_LEN)   # bevelled front edges
    if s.BOTTOM_EDGE_BEVELLED:
        b -= prism_yz([(0, z_face - s.BEVEL_DEPTH), (0, z_face + 1), (s.BEVEL_IN, z_face + 1), (s.BEVEL_IN, z_face)], -h - 1, h + 1)
    collar = Pos(0, -7.5, z_back + s.COLLAR_FROM_BACK) * Rot(90, 0, 0) * Cylinder(s.COLLAR_DIA / 2, 15)
    d = b + collar
    if tilt_deg or lift:
        d = Pos(0, lift, 0) * d
        if tilt_deg:
            d = d.rotate(Axis((0, lift, z_back), (1, 0, 0)), tilt_deg)    # top leans away from the plate
    return d

def adapters():
    """Two adapters seated in the lowest side outlets (bodies only), for checks and drawings."""
    yc = s.SIDE_OUTLET_FROM_BOTTOM + s.SLOT_SPAN_ALONG / 2
    zc = z_back + s.SLOT_CENTRE_FROM_BACK
    body = extrude(Plane.YZ * Pos(yc, zc) * RectangleRounded(s.ADAPTER_ALONG, s.ADAPTER_ACROSS, s.ADAPTER_CORNER_R), 28)
    body = Pos(s.STRIP_W / 2 - body.bounding_box().min.X, 0, 0) * body
    return body + mirror(body, Plane.YZ)

if __name__ == "__main__":
    part = build()
    out = os.path.join(os.path.dirname(__file__), "out")
    solids = part.solids()
    bb = part.bounding_box()
    print(f"valid={part.is_valid}  solids={len(solids)}  volume={part.volume/1000:.1f} cm3  PETG mass={part.volume/1000*1.27:.0f} g")
    print(f"size  X {bb.size.X:.1f}  Y {bb.size.Y:.1f}  Z {bb.size.Z:.1f} mm")
    seated = strip_dummy()
    rigid = part & box(-60, 60, -10, 60, -1, 90)
    clash = rigid & seated
    print(f"cup vs seated strip: interference {clash.volume if clash else 0:.3f} mm3 (must be 0)")
    pre = (part & box(-60, 60, 100, 200, -1, 90)) & seated
    print(f"ears vs seated strip: overlap {pre.volume if pre else 0:.1f} mm3 (intended: this is the preload squeeze)")
    ad = adapters()
    hit = part & ad
    print(f"adapters in lowest side outlets vs mount: interference {hit.volume if hit else 0:.3f} mm3 (must be 0)")
    y0, y1, z0, z1, r = adapter_window()
    print(f"adapter body: lowest point {y0 + s.ADAPTER_CLEAR:.2f} mm above the shelf; rear edge {z0 + s.ADAPTER_CLEAR - s.PLATE_T:.2f} mm in front of the plate; "
          f"front edge {z_face - (z1 - s.ADAPTER_CLEAR):.2f} mm behind the strip's front face")
    top_ad = s.STRIP_LEN - s.SIDE_OUTLET_FROM_TOP - s.SLOT_SPAN_ALONG / 2 + s.ADAPTER_ALONG / 2
    print(f"adapter in a top side outlet would reach y={top_ad:.2f}; ears start at {s.EAR_Y0}: margin {s.EAR_Y0 - top_ad:.2f}")
    print("PROVISIONAL values in use:", ", ".join(s.PROVISIONAL))
    # keep-clear checks
    lip = s.CATCH_IN if s.BOTTOM_EDGE_BEVELLED else s.LIP_H
    print(f"front lip top {lip} vs switch {s.SWITCH_FROM_BOTTOM}: margin {s.SWITCH_FROM_BOTTOM - lip:.2f}")
    print(f"ear bottom {s.EAR_Y0} vs highest side outlet {s.STRIP_LEN - s.SIDE_OUTLET_FROM_TOP:.2f}: margin {s.EAR_Y0 - (s.STRIP_LEN - s.SIDE_OUTLET_FROM_TOP):.2f}")
    print(f"ear top {s.EAR_Y1} is {s.STRIP_LEN - s.EAR_Y1:.1f} below the strip's top end")
    export_step(part, os.path.join(out, "strip_mount.step"))
    export_stl(part, os.path.join(out, "strip_mount.stl"))
    # fit-check coupons: the cup end and the ear end, cut from the same model
    cup = part & box(-50, 50, -40, 22, -1, 80)
    ears = part & box(-50, 50, s.EAR_Y0 - 8, 200, -1, 80)
    export_stl(cup, os.path.join(out, "fitcheck_cup.stl"))
    export_stl(ears, os.path.join(out, "fitcheck_ears.stl"))
    print(f"coupons: cup {cup.volume/1000*1.27:.0f} g, ears {ears.volume/1000*1.27:.0f} g")
