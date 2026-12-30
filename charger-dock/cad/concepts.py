"""
GATE 1 CONCEPTS -- three bodies around one device layout.

Concept-level geometry: enough to judge look, size, weight and stability.
Cartridge internals, screws and exact channel routes come at Gate 2.

Axes: X across the dock (0..200), Y front (0) to back (100), Z up from the table.
The phone faces -Y (toward the bed).
"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(__file__))
from build123d import *
import settings as s

FW, FD = s.FOOTPRINT_MAX
BRASS, WALNUT = 8.5, 0.61            # g/cm3
CORK_T = 2.0                         # cork sheet under every base

# ---- Layout shared by all three concepts (un-mirrored) ----------------------
TILT = 15.0                          # phone leans back this far
PHONE_XY = (150.0, 12.0)             # magnet-ring centre: near the front edge, so the phone hangs in front of the base
SWEEP_R = math.hypot(s.PHONE_W_AT_BUTTONS / 2, s.PHONE_H_IN_CASE / 2 + s.RING_ABOVE_CENTRE_MAX)
PHONE_Z = math.ceil(SWEEP_R * math.cos(math.radians(TILT)) + s.SWEEP_CLEARANCE_MIN + 2.0)   # ring centre above the table
HEAD_D, HEAD_BODY_D, HEAD_LEN = 64.0, 70.0, 20.0
COLUMN_D = 28.0
COLUMN_FOOT_Y = 76.0
WATCH_XY = (42.0, 30.0)              # watch charger face: x, and the y of its face plane
WATCH_RISE = 34.0                    # watch puck centre above the base top
WATCH_CASE = (49.0, 44.0, 13.0)      # ESTIMATE from memory (Ultra): long side, short side, thickness
PODS_XY = (104.0, 66.0)

def rbox(x0, x1, y0, y1, z0, z1, r=0.0):
    b = Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)
    return fillet(b.edges().filter_by(Axis.Z), r) if r else b

def cyl(p0, p1, r):
    v = Vector(*p1) - Vector(*p0)
    return Plane(origin=(Vector(*p0) + v / 2), z_dir=v).location * Cylinder(r, v.length)

def prism_yz(points, x0, x1):
    p = extrude(Plane.YZ * Polygon(*points, align=None), x1 - x0)
    return Pos(x0 - p.bounding_box().min.X, 0, 0) * p

def phone_plane():
    t = math.radians(TILT)
    return Plane(origin=(PHONE_XY[0], PHONE_XY[1], PHONE_Z), x_dir=(1, 0, 0), z_dir=(0, -math.cos(t), math.sin(t)))

def phone_parts(angle=0.0, ring_above=0.0):
    """Phone in its case, in the phone plane's own frame, then placed.  Returns [(name, solid, material)]."""
    w, h, th = s.PHONE_W_AT_BUTTONS, s.PHONE_H_IN_CASE, s.PHONE_T_IN_CASE
    body = Pos(0, -ring_above, th / 2) * Box(w, h, th)
    body = fillet(body.edges().filter_by(Axis.Z), 13)
    body = fillet(body.edges().group_by(Axis.Z)[-1], 2.5)
    y0 = s.PHONE_PUCK_DIA / 2 + s.PUCK_TO_PLATEAU_GAP                 # plateau's lower edge above the ring centre
    y1 = h / 2 - ring_above - 5
    plateau = Pos(0, (y0 + y1) / 2, -s.CAMERA_PLATEAU_H / 2) * Box(w - 10, y1 - y0, s.CAMERA_PLATEAU_H)
    plateau = fillet(plateau.edges().filter_by(Axis.Z), 8)
    screen = Pos(0, -ring_above, th + 0.15) * Box(w - 8, h - 8, 0.3)
    screen = fillet(screen.edges().filter_by(Axis.Z), 10)
    loc = phone_plane().location * Rot(0, 0, angle)
    return [("phone_case", loc * (body + plateau), "case"), ("phone_screen", loc * screen, "screen")]

def head_parts():
    """Puck, clamp ring and the round head behind the phone (same on every concept)."""
    loc = phone_plane().location
    puck = loc * (Pos(0, 0, -s.PHONE_PUCK_THICK) * Cylinder(s.PHONE_PUCK_DIA / 2, s.PHONE_PUCK_THICK, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    z_free = s.CAMERA_PLATEAU_H + s.SWEEP_CLEARANCE_MIN + 0.6      # the narrow clamp ring runs this far back
    ring = Cylinder(HEAD_D / 2, z_free - 0.6, align=(Align.CENTER, Align.CENTER, Align.MIN)) - Cylinder(s.PHONE_PUCK_DIA / 2 + 0.2, z_free, align=(Align.CENTER, Align.CENTER, Align.MIN))
    ring = loc * (Pos(0, 0, -z_free) * ring)
    body = Cylinder(HEAD_BODY_D / 2, HEAD_LEN - z_free, align=(Align.CENTER, Align.CENTER, Align.MIN))
    body = fillet(body.edges().group_by(Axis.Z)[0], 3)
    body = loc * (Pos(0, 0, -HEAD_LEN) * body)
    return [("phone_puck", puck, "puck"), ("phone_clamp", ring, "asa"), ("phone_head", body, "brass")]

def behind_head(shape):
    """Trim a column or arm so nothing pokes forward of the head body toward the phone."""
    keep_from = s.CAMERA_PLATEAU_H + s.SWEEP_CLEARANCE_MIN + 3.0
    return shape - phone_plane().location * (Pos(0, 0, 500 - keep_from) * Box(1000, 1000, 1000))

def head_back():
    t = math.radians(TILT)
    d = HEAD_LEN - 6
    return (PHONE_XY[0], PHONE_XY[1] + d * math.cos(t), PHONE_Z - d * math.sin(t))

def watch_parts(base_top):
    xw, yw = WATCH_XY
    zc = base_top + WATCH_RISE
    pl = Plane(origin=(xw, yw, zc), x_dir=(1, 0, 0), z_dir=(0, -1, 0))        # local y is up, local z points at the viewer
    L, S, T = WATCH_CASE
    body = Pos(0, 0, T / 2) * Box(L, S, T)
    body = fillet(body.edges().filter_by(Axis.Z), 11)
    body = fillet(body.edges().group_by(Axis.Z)[-1], 1.5)
    crown = Pos(12, S / 2 + 1.5, T / 2) * Rot(90, 0, 0) * Cylinder(3.6, 4)
    screen = Pos(0, 0, T + 0.15) * Box(L - 9, S - 9, 0.3)
    screen = fillet(screen.edges().filter_by(Axis.Z), 8)
    puck = Pos(0, 0, -s.WATCH_PUCK_THICK) * Cylinder(s.WATCH_PUCK_DIA / 2, s.WATCH_PUCK_THICK, align=(Align.CENTER, Align.CENTER, Align.MIN))
    cart = Pos(0, 0, -14) * (Cylinder(19, 13.4, align=(Align.CENTER, Align.CENTER, Align.MIN)) - Pos(0, 0, 7) * Cylinder(s.WATCH_PUCK_DIA / 2 + 0.2, 8, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    # loose fabric band: one big loop round the back of the mount, sagging onto the leather
    outer = Ellipse(31, 35) - Ellipse(28.6, 32.6)
    band = extrude(outer, s.BAND_W)
    band = Pos(xw, yw + 29, zc - s.BAND_W / 2 - 6) * Rot(-12, 0, 0) * band
    band = band - rbox(xw - 26, xw + 26, yw - 20, yw + 1, 0, 300)             # the watch itself fills the front of the loop
    out = [("watch_case", pl.location * (body + crown), "titanium"), ("watch_screen", pl.location * screen, "screen"),
           ("watch_puck", pl.location * puck, "puck"), ("watch_cart", pl.location * cart, "asa"), ("watch_band", band, "band")]
    return out, zc

def pods_parts(base_top):
    xa, ya = PODS_XY
    top = base_top + 1.0
    puck = Pos(xa, ya, top - s.PHONE_PUCK_THICK) * Cylinder(s.PHONE_PUCK_DIA / 2, s.PHONE_PUCK_THICK, align=(Align.CENTER, Align.CENTER, Align.MIN))
    w, h, t = s.PODS_CASE_WHT
    case = rbox(xa - h / 2, xa + h / 2, ya - w / 2, ya + w / 2, top, top + t, 14)
    case = fillet(case.edges().group_by(Axis.Z)[-1], 6)
    return [("pods_puck", puck, "puck"), ("pods_case", case, "pods")]

def pods_recess(base_top, depth=None):
    xa, ya = PODS_XY
    d = (s.PHONE_PUCK_THICK - 1.0) if depth is None else depth
    return Pos(xa, ya, base_top - d) * Cylinder(s.PHONE_PUCK_DIA / 2 + 1.0, d + 1, align=(Align.CENTER, Align.CENTER, Align.MIN))

def channels(z0, z1):
    """Cable channels as open slots (plug is 12.43 x 6.6): from each charger to the rear exit."""
    w = 14.0
    out = None
    for (x, y) in ((PHONE_XY[0], COLUMN_FOOT_Y), (WATCH_XY[0], WATCH_XY[1] + 20), PODS_XY):
        seg = cyl((x, y, (z0 + z1) / 2), (FW / 2, FD - 14, (z0 + z1) / 2), 0.01)   # centre line only, for length
        v = Vector(FW / 2 - x, FD - 14 - y, 0)
        ang = math.degrees(math.atan2(v.Y, v.X))
        slot = Pos(x + v.X / 2, y + v.Y / 2, (z0 + z1) / 2) * Rot(0, 0, ang) * Box(v.length + w, w, z1 - z0)
        slot = fillet(slot.edges().filter_by(Axis.Z), w / 2 - 0.5)
        out = slot if out is None else out + slot
    out += rbox(FW / 2 - w / 2, FW / 2 + w / 2, FD - 20, FD + 1, z0, z1)              # exit through the rear face
    return out

def extras(base_top):
    """Leather landing, cork sheet and the single braided sleeve."""
    xw, yw = WATCH_XY
    leather = rbox(8, 78, yw + 22, FD - 6, base_top - 0.2, base_top + 0.6, 9)
    cork = rbox(1.5, FW - 1.5, 1.5, FD - 1.5, 0, CORK_T, 9)
    zz = max(7.0, base_top * 0.45)
    sleeve = cyl((FW / 2, FD - 3, zz), (FW / 2, FD + 40, 6), 4.6) + Pos(FW / 2, FD + 40, 6) * Sphere(4.6) + cyl((FW / 2, FD + 40, 6), (FW / 2 + 70, FD + 150, 5), 4.6)
    return [("leather", leather, "leather"), ("cork", cork, "cork"), ("sleeve", sleeve, "sleeve")]

# ---- The three bodies -------------------------------------------------------
def concept_A():
    """Monolith: base milled from one brass block; round column and pedestal."""
    T = 25.0
    base = rbox(0, FW, 0, FD, CORK_T, T, 10)
    base = chamfer(base.edges().group_by(Axis.Z)[-1], 1.5)
    base -= pods_recess(T)
    base -= channels(CORK_T - 1, CORK_T + 9)                       # cut from underneath, closed by a bottom cover
    cover = (channels(CORK_T, CORK_T + 1.5))                       # thin bottom cover plate over the channels
    col = behind_head(cyl((PHONE_XY[0], COLUMN_FOOT_Y, T - 10), head_back(), COLUMN_D / 2))
    w, zc = watch_parts(T)
    ped = Pos(WATCH_XY[0], WATCH_XY[1] + 17, T - 6) * Cylinder(16, zc + 19 - T + 6, align=(Align.CENTER, Align.CENTER, Align.MIN))
    ped = fillet(ped.edges().group_by(Axis.Z)[-1], 5)
    parts = [("base", base, "brass"), ("column", col - base, "brass"), ("pedestal", ped - base, "brass"), ("bottom_cover", cover, "brass")]
    return dict(key="A", name="Monolith", top=T, metal=parts, wood=[], devices=w + pods_parts(T))

def concept_B():
    """Walnut deck: brass chassis below, walnut lid above closing the cable channels."""
    Tb, Tw = 18.0, 9.0
    T = CORK_T + Tb + Tw
    chassis = rbox(0, FW, 0, FD, CORK_T, CORK_T + Tb, 10)
    chassis = chamfer(chassis.edges().group_by(Axis.Z)[-1], 1.2)
    chassis -= channels(CORK_T + Tb - 9, CORK_T + Tb + 1)          # cut from the top, closed by the walnut
    deck = rbox(6, FW - 6, 6, FD - 6, CORK_T + Tb, T, 7)
    deck = fillet(deck.edges().group_by(Axis.Z)[-1], 2.0)
    deck -= pods_recess(T)
    col = behind_head(cyl((PHONE_XY[0], COLUMN_FOOT_Y, CORK_T + Tb - 8), head_back(), COLUMN_D / 2))
    w, zc = watch_parts(T)
    ped = Pos(WATCH_XY[0], WATCH_XY[1] + 17, CORK_T + Tb - 6) * Cylinder(16, zc + 19 - (CORK_T + Tb) + 6, align=(Align.CENTER, Align.CENTER, Align.MIN))
    ped = fillet(ped.edges().group_by(Axis.Z)[-1], 5)
    deck = deck - col - ped
    screws = [Pos(x, y, T - 0.3) * Cylinder(3.2, 0.5, align=(Align.CENTER, Align.CENTER, Align.MIN)) for x, y in ((16, 16), (FW - 16, FD - 16), (16, FD - 16), (118, 16))]
    parts = [("chassis", chassis, "brass"), ("column", col - chassis, "brass"), ("pedestal", ped - chassis, "brass")]
    parts += [(f"screw{i}", sc, "brass_bright") for i, sc in enumerate(screws)]
    return dict(key="B", name="Walnut deck", top=T, metal=parts, wood=[("deck", deck, "walnut")], devices=w + pods_parts(T))

def concept_C():
    """Stacked plates: three flat brass bars bolted together; arm and watch upright are flat plates too."""
    t1, t2, t3 = 6.35, 9.53, 6.35                                   # 1/4, 3/8 and 1/4 inch bar
    z1, z2, z3 = CORK_T + t1, CORK_T + t1 + t2, CORK_T + t1 + t2 + t3
    T = z3
    def plate(za, zb):
        p = rbox(0, FW, 0, FD, za, zb, 10)
        return chamfer(p.edges().group_by(Axis.Z)[-1] + p.edges().group_by(Axis.Z)[0], 0.9)
    bottom, middle, top = plate(CORK_T, z1), plate(z1, z2), plate(z2, z3)
    middle -= channels(z1 - 0.5, z2 + 0.5)                          # channels are simply cut through the middle plate
    top -= pods_recess(T, depth=t3)
    # phone arm: a leaning blade made of three plates side by side
    hb = head_back()
    fy, fz = COLUMN_FOOT_Y, z1
    dy, dz = hb[1] - fy, hb[2] - fz
    n = math.hypot(dy, dz); py, pz = -dz / n * 17, dy / n * 17       # half-width, square to the centre line
    blade = [(fy - dy / n * 4 + py, fz - dz / n * 4 + pz), (fy - dy / n * 4 - py, fz - dz / n * 4 - pz), (hb[1] - py, hb[2] - pz), (hb[1] + py, hb[2] + pz)]
    arm = None
    for i, (xa, xb) in enumerate(((-14.3, -4.77), (-4.77, 4.77), (4.77, 14.3))):
        pl = prism_yz(blade, PHONE_XY[0] + xa, PHONE_XY[0] + xb)
        pl = chamfer(pl.edges().filter_by(Axis.X), 0.7)
        arm = pl if arm is None else arm + pl
    arm = behind_head(arm - rbox(-50, 300, -50, 300, -50, z1))       # foot sits on the bottom plate
    middle -= arm; top -= arm
    w, zc = watch_parts(T)
    xw, yw = WATCH_XY
    up = rbox(xw - 20, xw + 20, yw + 13, yw + 13 + 9.53, z1, zc + 20, 0)
    up = fillet(up.edges().filter_by(Axis.Y).group_by(Axis.Z)[-1], 12)
    middle -= up; top -= up
    bolts = [Pos(x, y, T - 0.2) * Cylinder(4.2, 0.9, align=(Align.CENTER, Align.CENTER, Align.MIN)) for x, y in ((14, 14), (FW - 14, 14), (14, FD - 14), (FW - 14, FD - 14), (100, 14))]
    parts = [("plate_bottom", bottom, "brass"), ("plate_middle", middle, "brass"), ("plate_top", top, "brass"),
             ("arm", arm, "brass"), ("upright", up, "brass")] + [(f"bolt{i}", b, "brass_bright") for i, b in enumerate(bolts)]
    return dict(key="C", name="Stacked plates", top=T, metal=parts, wood=[], devices=w + pods_parts(T))

CONCEPTS = {"A": concept_A, "B": concept_B, "C": concept_C}

def assemble(key, phone_angle=0.0, mirror=None):
    c = CONCEPTS[key]()
    parts = c["metal"] + c["wood"] + head_parts() + extras(c["top"]) + c["devices"] + phone_parts(phone_angle)
    mirror = s.MIRROR if mirror is None else mirror
    if mirror:
        parts = [(n, mirror_x(p), m) for n, p, m in parts]
    c["all"] = parts
    c["mirrored"], c["phone_angle"] = bool(mirror), phone_angle
    return c

def mirror_x(p):
    return mirror(p, Plane.YZ.offset(FW / 2))

# ---- Numbers ---------------------------------------------------------------
def mass_and_cg(c):
    m_tot, mom = 0.0, Vector(0, 0, 0)
    rows = []
    for group, rho in ((c["metal"] + [h for h in head_parts() if h[2] == "brass"], BRASS), (c["wood"], WALNUT)):
        for n, p, mat in group:
            m = p.volume / 1000 * rho
            m_tot += m; mom += p.center(CenterOf.MASS) * m
            rows.append((n, m))
    return m_tot / 1000, mom / m_tot, rows            # kg, centre of mass, per-part grams

def stability(c, mu=0.5):
    """Largest pull on each device, in each direction, before the dock tips or slides.  Hand statics."""
    m, cg, _ = mass_and_cg(c)
    W = m * 9.81
    t = math.radians(TILT)
    px, py, pz = PHONE_XY[0], PHONE_XY[1], PHONE_Z
    res = {}
    # phone pulled straight off, square to its face: tips about the front edge
    res["phone straight off (tip)"] = W * cg.Y / (math.cos(t) * pz + math.sin(t) * py)
    res["phone straight off (slide)"] = mu * W / (math.cos(t) + mu * math.sin(t))
    # phone slid sideways along its face: tips about the nearer end, or slides
    res["phone sideways, toward its end (tip)"] = W * (FW - cg.X) / pz
    res["phone sideways, toward the middle (tip)"] = W * cg.X / pz
    res["phone sideways (slide)"] = mu * W
    res["phone lifted straight up"] = W
    zc = c["top"] + WATCH_RISE
    res["watch pulled forward (tip)"] = W * cg.Y / zc
    res["watch or AirPods (slide)"] = mu * W
    res["AirPods lifted straight up"] = W
    return m, cg, res

def sweep_clearance(c, step=15):
    """Smallest gap between the rotating phone (worst-case ring position) and everything except the puck and clamp ring."""
    others = [(n, p) for n, p, mat in c["metal"] + c["wood"] + extras(c["top"]) + c["devices"] + head_parts() if n not in ("phone_puck", "phone_clamp")]
    others.append(("table", rbox(-400, 600, -400, 500, -20, 0)))          # the nightstand top counts too
    worst = (1e9, None, None)
    for ring in (0.0, s.RING_ABOVE_CENTRE_MAX):
        for a in range(0, 360, step):
            ph = phone_parts(a, ring)[0][1]
            for n, p in others:
                d = ph.distance_to(p)
                if d < worst[0]:
                    worst = (d, n, (a, ring))
    return worst

def export_scene(c, outdir):
    os.makedirs(outdir, exist_ok=True)
    items = []
    for n, p, mat in c["all"]:
        fn = f"{n}.stl"
        export_stl(p, os.path.join(outdir, fn), tolerance=0.04, angular_tolerance=0.15)
        items.append({"file": fn, "mat": mat})
    t = math.radians(TILT)
    fx = (lambda x: FW - x) if c.get("mirrored") else (lambda x: x)
    th = s.PHONE_T_IN_CASE + 0.4
    land = abs(c.get("phone_angle", 0.0)) % 180 == 90
    pw, ph = s.PHONE_W_AT_BUTTONS - 12, s.PHONE_H_IN_CASE - 12
    L, S, T = WATCH_CASE
    screens = [
        {"kind": "phone", "o": [fx(PHONE_XY[0]), PHONE_XY[1] - th * math.cos(t), PHONE_Z + th * math.sin(t)], "x": [1, 0, 0],
         "y": [0, math.sin(t), math.cos(t)], "w": ph if land else pw, "h": pw if land else ph, "landscape": land},
        {"kind": "watch", "o": [fx(WATCH_XY[0]), WATCH_XY[1] - T - 0.4, c["top"] + WATCH_RISE], "x": [1, 0, 0], "y": [0, 0, 1], "w": L - 11, "h": S - 11},
    ]
    json.dump({"parts": items, "top": c["top"], "screens": screens}, open(os.path.join(outdir, "scene.json"), "w"))

if __name__ == "__main__" and "sweep" in sys.argv:
    for key in "ABC":
        c = assemble(key, mirror=False)
        d, part, (ang, ring) = sweep_clearance(c)
        print(f"{key}: smallest gap {d:.2f} mm, to '{part}', phone at {ang} deg, ring {ring} mm above centre -> {'PASS' if d >= s.SWEEP_CLEARANCE_MIN else 'FAIL'}")
    # prove the check can fail: lower the phone 12 mm
    PHONE_Z -= 12
    c = assemble("A", mirror=False)
    d, part, (ang, ring) = sweep_clearance(c)
    print(f"deliberately bad (phone 12 mm lower): smallest gap {d:.2f} mm, to '{part}' -> {'CAUGHT' if d < s.SWEEP_CLEARANCE_MIN else 'NOT CAUGHT'}")
    sys.exit()

if __name__ == "__main__":
    print(f"sweep radius {SWEEP_R:.1f} mm; ring centre {PHONE_Z} mm above the table")
    for key in "ABC":
        c = assemble(key)
        bad = [n for n, p, m in c["all"] if not p.is_valid]
        m, cg, res = stability(c)
        print(f"\n{key} {c['name']}: top {c['top']:.1f} mm, mass {m:.2f} kg, centre of mass ({cg.X:.0f}, {cg.Y:.0f}, {cg.Z:.0f}), invalid parts: {bad or 'none'}")
        for k, v in res.items():
            print(f"   {k:<42} {v:5.1f} N")
