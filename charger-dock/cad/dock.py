"""
GATE 2 MODEL -- the complete dock: Concept B (walnut deck), steel plate, aluminum posts.

Every dimension comes from settings.py.  Built un-mirrored; mirror_all() flips it.
Axes: X along the base, Y front (0) to back, Z up from the table.
"""
import sys, os, math, json
sys.path.insert(0, os.path.dirname(__file__))
from build123d import *
import settings as s

T = math.radians(s.PHONE_TILT)
Z_STEEL0, Z_STEEL1 = s.CORK_T, s.CORK_T + s.STEEL_T
Z_DECK1 = Z_STEEL1 + s.DECK_T
SWEEP_R = math.hypot(s.PHONE_W_AT_BUTTONS / 2, s.PHONE_H_IN_CASE / 2 + s.RING_ABOVE_CENTRE_MAX)
PHONE_Z = math.ceil(SWEEP_R * math.cos(T) + s.SWEEP_CLEARANCE_MIN + 2.0)
WATCH_ZC = Z_DECK1 + s.WATCH_RISE
PODS_FACE_Z = Z_STEEL1 + s.CM_SEAT                 # AirPods cartridge sits straight on the steel
SOCKET_BACK = s.CM_SEAT + s.SOCKET_FLOOR_T         # back of the phone socket = front edge of the fin
FIN_X0 = s.PHONE_X + s.FIN_FACE_DX
FIN_X1 = FIN_X0 + s.FIN_T
PED_Y0 = s.WATCH_FACE_Y + s.CW_SEAT - 6.0          # upright's front face (the bore is 6 deep)
PED_Y1 = PED_Y0 + s.PED_T
ALIGN_MIN = (Align.CENTER, Align.CENTER, Align.MIN)

class P:                                            # one part
    def __init__(self, name, solid, mat, proc, group="dock"):
        self.name, self.solid, self.mat, self.proc, self.group = name, solid, mat, proc, group

# ---- helpers ----------------------------------------------------------------
def rbox(x0, x1, y0, y1, z0, z1, r=0.0):
    b = Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)
    return fillet(b.edges().filter_by(Axis.Z), r) if r else b

def cyl(p0, p1, r):
    v = Vector(*p1) - Vector(*p0)
    return Plane(origin=(Vector(*p0) + v / 2), z_dir=v).location * Cylinder(r, v.length)

def vcyl(x, y, z0, z1, r):
    return Pos(x, y, z0) * Cylinder(r, z1 - z0, align=ALIGN_MIN)

def prism_yz(points, x0, x1):
    p = extrude(Plane.YZ * Polygon(*points, align=None), x1 - x0)
    return Pos(x0 - p.bounding_box().min.X, 0, 0) * p

def tube(points, r):
    """A round cable along a list of 3D points: a chain of short capsules kept as separate solids (robust for checks and rendering)."""
    pts = [points[0]] + [q for p, q in zip(points[:-1], points[1:]) if (Vector(*q) - Vector(*p)).length > 0.5]
    segs = []
    for a, b in zip(pts[:-1], pts[1:]):
        segs.append(cyl(a, b, r))
        segs.append(Pos(*b) * Sphere(r))
    return Compound(children=segs)

def phone_frame():
    """Origin at the puck's face centre; local X = world X, local Y = up the phone, local Z = toward the viewer."""
    return Plane(origin=(s.PHONE_X, s.PHONE_Y, PHONE_Z), x_dir=(1, 0, 0), z_dir=(0, -math.cos(T), math.sin(T)))

def l2w(u, back, x=0.0):
    """Phone-frame point (u up the phone, 'back' behind the puck face) -> world."""
    return (s.PHONE_X + x, s.PHONE_Y + back * math.cos(T) + u * math.sin(T), PHONE_Z - back * math.sin(T) + u * math.cos(T))

def pods_frame():
    return Plane(origin=(s.PODS_X, s.PODS_Y, PODS_FACE_Z), x_dir=(-1, 0, 0), z_dir=(0, 0, 1))   # local -Y = world +Y (cable to the rear)

def watch_frame():
    return Plane(origin=(s.WATCH_X, s.WATCH_FACE_Y, WATCH_ZC), x_dir=(1, 0, 0), z_dir=(0, -1, 0))  # local Y = up

def ring(r_out, r_in, z0, z1):
    return Pos(0, 0, z0) * (Cylinder(r_out, z1 - z0, align=ALIGN_MIN) - Cylinder(r_in, z1 - z0, align=ALIGN_MIN))

def polar(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))

# ---- cartridges (built in a local frame: +Z toward the device, origin at the puck face) --------
def cartridge(kind, puck_d=None, puck_t=None, lip=True):
    """Returns local-frame solids for one cartridge.  kind 'M' (MagSafe) or 'W' (watch)."""
    if kind == "M":
        pd = s.PHONE_PUCK_DIA if puck_d is None else puck_d
        pt = s.PHONE_PUCK_THICK if puck_t is None else puck_t
        body_od, bolt_r, seat, body_t, boss_d, ring_od = s.CM_BODY_OD, s.CM_BOLT_R, s.CM_SEAT, s.CM_BODY_T, s.CM_BOSS_D, s.CM_RING_OD
        angles = (90, 210, 330)
    else:
        pd = s.WATCH_PUCK_DIA if puck_d is None else puck_d
        pt = s.WATCH_PUCK_THICK if puck_t is None else puck_t
        body_od, bolt_r, seat, body_t, boss_d, ring_od = s.CW_BODY_OD, s.CW_BOLT_R, s.CW_SEAT, s.CW_BODY_T, s.CW_BOSS_D, s.CW_RING_OD
        angles = (0, 180); lip = False
    body_top = -(seat - body_t)                    # top of the cartridge body = underside of the insert flange
    flange_top = body_top + s.CM_FLANGE_T
    # the insert sets where the puck sits: a thicker puck simply stands further forward
    face = pt + s.PAD_T + (body_top + (seat - body_t - (s.PHONE_PUCK_THICK if kind == "M" else s.WATCH_PUCK_THICK) - s.PAD_T)) - 0  # boss top is fixed
    boss_top = -( (s.PHONE_PUCK_THICK if kind == "M" else s.WATCH_PUCK_THICK) + s.PAD_T)
    shift = pt - (s.PHONE_PUCK_THICK if kind == "M" else s.WATCH_PUCK_THICK)   # how far a different puck's face moves forward
    puck = Pos(0, 0, boss_top + s.PAD_T) * Cylinder(pd / 2, pt, align=ALIGN_MIN)
    pad = Pos(0, 0, boss_top) * Cylinder(min(boss_d, pd) / 2 - 1, s.PAD_T, align=ALIGN_MIN)
    r_in = pd / 2 + s.INSERT_CLEAR / 2
    top = shift + (s.LIP_T if lip else -0.4)
    ins = ring(ring_od / 2, r_in, flange_top, top) + ring(body_od / 2, r_in, body_top, flange_top)
    if lip:
        ins += ring(ring_od / 2, pd / 2 - s.LIP_OVER, shift, shift + s.LIP_T)
    ins -= Pos(0, -(r_in + body_od / 2 + 1) / 2, (body_top + shift - 0.3) / 2) * Box(5.0, body_od / 2 + 1 - r_in + 2, (shift - 0.3) - body_top)       # cable notch at 6 o'clock, through ring and flange
    body = Pos(0, 0, -seat) * Cylinder(body_od / 2, body_t, align=ALIGN_MIN) + Pos(0, 0, body_top) * Cylinder(boss_d / 2, boss_top - body_top, align=ALIGN_MIN)
    screws, holes = None, None
    for a in angles:
        x, y = polar(bolt_r, a)
        h = Pos(x, y, -seat - 6) * Cylinder(s.CM_HOLE_D / 2, seat + 6 + flange_top, align=ALIGN_MIN)
        ins -= Pos(x, y, flange_top) * Cylinder(3.3, 30, align=ALIGN_MIN)            # scallop in the ring so the screw head and hex key fit
        holes = h if holes is None else holes + h
        sc = Pos(x, y, flange_top) * Cylinder(2.85, 1.65, align=ALIGN_MIN) + Pos(x, y, flange_top - 14) * Cylinder(1.5, 14, align=ALIGN_MIN)
        screws = sc if screws is None else screws + sc
    ins -= holes; body -= holes
    info = dict(angles=angles, bolt_r=bolt_r, head_top=flange_top + 1.65, ring_od=ring_od, wall=ring_od / 2 - r_in, face_shift=shift,
                ring_front=top, flange_top=flange_top, body_od=body_od, seat=seat)
    return dict(puck=puck, pad=pad, insert=ins, body=body, screws=screws), info

def socket_m():
    """Aluminum socket behind the phone (local frame)."""
    wall = ring(s.SOCKET_OD / 2, s.SOCKET_BORE / 2, -s.CM_SEAT, -s.SOCKET_WALL_TOP)
    floor = Pos(0, 0, -SOCKET_BACK) * Cylinder(s.SOCKET_OD / 2, s.SOCKET_FLOOR_T, align=ALIGN_MIN)
    sock = wall + floor
    sock -= Pos(0, -s.SOCKET_OD / 2, -(s.SOCKET_WALL_TOP + SOCKET_BACK) / 2) * Box(5.0, 14, SOCKET_BACK - s.SOCKET_WALL_TOP + 1)   # slot in the rim where the cable leaves at 6 o'clock
    for a in (90, 210, 330):
        x, y = polar(s.CM_BOLT_R, a)
        sock -= Pos(x, y, -SOCKET_BACK + 0.6) * Cylinder(1.25, s.SOCKET_FLOOR_T, align=ALIGN_MIN)        # M3 tapped, blind
    for y in (-14, 14):                                                                                  # 2 x M5 countersunk into the fin
        sock -= Pos(FIN_X0 + s.FIN_T / 2 - s.PHONE_X, y, -SOCKET_BACK - 1) * Cylinder(2.75, s.SOCKET_FLOOR_T + 2, align=ALIGN_MIN)
        sock -= Pos(FIN_X0 + s.FIN_T / 2 - s.PHONE_X, y, -s.CM_SEAT - 2.8) * Cone(2.75, 5.5, 2.8, align=ALIGN_MIN)
    return sock

# ---- cable paths (world points) ----------------------------------------------
def arc_pts(c, r, a0, a1, plane="yz", x=0.0, n=14):
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((x, c[0] + r * math.cos(a), c[1] + r * math.sin(a)))
    return pts

def phone_cable():
    """Leaves the puck at 6 o'clock, one 90 degree bend, then straight through the fin to its heel."""
    R = s.BEND_R
    u0, b0 = -s.PHONE_PUCK_DIA / 2, s.CABLE_Z_IN_PUCK
    pts = []
    for i in range(15):                                   # quarter arc in the phone frame: from heading 'down the phone' to heading 'straight back'
        a = math.radians(90 * i / 14)
        pts.append(l2w(u0 - R * math.sin(a), b0 + R * (1 - math.cos(a))))
    end = pts[-1]
    d = (0, math.cos(T), -math.sin(T))                    # straight back, 15 degrees below level
    # run until the fin's rear edge (found numerically by build_fin), then a little further onto the rear ledge
    for dist in (20, 40, 60, 78, 92):
        pts.append((end[0], end[1] + d[1] * dist, end[2] + d[2] * dist))
    return pts

def watch_cable():
    R = s.BEND_R
    x = s.WATCH_X
    y0 = s.WATCH_FACE_Y + s.WATCH_PUCK_THICK / 2
    z0 = WATCH_ZC - s.WATCH_PUCK_DIA / 2
    pts = [(x, y0 + R * (1 - math.cos(math.radians(a))), z0 - R * math.sin(math.radians(a))) for a in range(0, 91, 6)]
    y, z = pts[-1][1], pts[-1][2]
    pts.append((x, PED_Y1 + 0.5, z))
    y = PED_Y1 + 0.5
    drop = z - (Z_STEEL1 + 4.25)
    th = math.acos(1 - drop / (2 * R))
    for i in range(1, 11):                                # S-bend down under the deck
        a = th * i / 10
        pts.append((x, y + R * math.sin(a), z - R * (1 - math.cos(a))))
    ym, zm = pts[-1][1], pts[-1][2]
    for i in range(1, 11):
        a = th * (1 - i / 10)
        pts.append((x, ym + R * (math.sin(th) - math.sin(a)), zm - R * (math.cos(a) - math.cos(th))))
    pts.append((x, s.BASE_D - s.DECK_INSET + 2.5, Z_STEEL1 + 4.25))
    return pts

def pods_cable():
    """Leaves the puck toward the rear, lies on the deck, then goes over the back."""
    x = s.PODS_X
    y0 = s.PODS_Y + s.PHONE_PUCK_DIA / 2
    z0 = PODS_FACE_Z - s.CABLE_Z_IN_PUCK
    return [(x, y0, z0), (x, s.BASE_D - 4.0, z0)]

GATHER = (s.BASE_L / 2, s.BASE_D + 62.0, 9.0)        # where the three cables meet and the single sleeve begins

def tail(p_from, heading, n=24):
    """Smooth run from a cable's exit to the gather point behind the dock (cubic curve, checked for bend radius)."""
    p0 = Vector(*p_from); h0 = Vector(*heading).normalized()
    p3 = Vector(*GATHER); h3 = Vector(0.0, 1.0, -0.12).normalized()
    k0, k3 = 34.0, 30.0
    p1, p2 = p0 + h0 * k0, p3 - h3 * k3
    out = []
    for i in range(1, n + 1):
        t = i / n
        q = p0 * (1 - t) ** 3 + p1 * 3 * (1 - t) ** 2 * t + p2 * 3 * (1 - t) * t ** 2 + p3 * t ** 3
        out.append((q.X, q.Y, q.Z))
    return out

def full_cable(pts):
    a, b = Vector(*pts[-2]), Vector(*pts[-1])
    return pts + tail(pts[-1], (b - a))

def min_bend_radius(pts):
    """Smallest radius through any three consecutive points (circumradius)."""
    best = 1e9
    for a, b, c in zip(pts[:-2], pts[1:-1], pts[2:]):
        A, B, C = Vector(*a), Vector(*b), Vector(*c)
        ab, bc, ca = (B - A).length, (C - B).length, (A - C).length
        area = (B - A).cross(C - A).length / 2
        if area > 1e-6:
            best = min(best, ab * bc * ca / (4 * area))
    return best

# ---- the parts ---------------------------------------------------------------
def fin_profile():
    """Outline of the fin in the Y-Z plane: top front, top rear, heel, toe, knee."""
    A = l2w(s.FIN_TOP_U, SOCKET_BACK); Dd = l2w(s.FIN_TOP_U, SOCKET_BACK + s.FIN_TOP_LEN); K = l2w(s.FIN_KNEE_U, SOCKET_BACK)
    return [(A[1], A[2]), (Dd[1], Dd[2]), (s.FIN_HEEL_Y, Z_STEEL1), (s.FIN_TOE_Y, Z_STEEL1), (s.FIN_TOE_Y, Z_DECK1 + 1.0), (K[1], K[2])]

def fin_depth(z):
    """Fore-aft depth of the fin at height z (from its outline)."""
    pts = fin_profile(); ys = []
    for (y0, z0), (y1, z1) in zip(pts, pts[1:] + pts[:1]):
        if (z0 - z) * (z1 - z) <= 0 and abs(z1 - z0) > 1e-9:
            ys.append(y0 + (y1 - y0) * (z - z0) / (z1 - z0))
    return (max(ys) - min(ys)) if len(ys) >= 2 else 0.0

def build_fin():
    prof = fin_profile()
    Bp = (0.0, s.FIN_TOE_Y, Z_STEEL1)
    fin = prism_yz(prof, FIN_X0, FIN_X1)
    fin = fillet(fin.edges().filter_by(Axis.X), 5)
    pc = phone_cable()
    a, b = pc[14], pc[-1]                                   # the straight run
    back = (a[0], a[1] - (b[1] - a[1]) * 0.2, a[2] - (b[2] - a[2]) * 0.2)
    v = Vector(*b) - Vector(*back)
    ang = math.degrees(math.atan2(v.Z, v.Y))
    mid = (Vector(*back) + v / 2)
    def slot(width, x0, x1):
        return Pos((x0 + x1) / 2, mid.Y, mid.Z) * Rot(ang, 0, 0) * Box(x1 - x0, v.length, width)
    slot_cut = slot(s.CABLE_SLOT_W, FIN_X0 - 1, s.PHONE_X + s.CABLE_SLOT_W / 2) + slot(9.0, FIN_X0 - 1, FIN_X0 + s.COVER_T)
    cover = (slot(9.0 - 0.3, FIN_X0, FIN_X0 + s.COVER_T) & fin)
    fin -= slot_cut
    xm = FIN_X0 + s.FIN_T / 2
    for y in (Bp[1] + 9, s.FIN_HEEL_Y - 9):                 # foot: 2 x M5 tapped from below
        fin -= vcyl(xm, y, Z_STEEL1 - 1, Z_STEEL1 + 12, 2.1)
    for u in (-14, 14):                                     # head: 2 x M5 tapped along the phone's axis
        fin -= cyl(l2w(u, SOCKET_BACK - 1, xm - s.PHONE_X), l2w(u, SOCKET_BACK + 12, xm - s.PHONE_X), 2.1)
    return fin, cover, (Bp[1], s.FIN_HEEL_Y), xm

def build_pedestal():
    x = s.WATCH_X
    ped = rbox(x - s.PED_W / 2, x + s.PED_W / 2, PED_Y0, PED_Y1, Z_STEEL1, WATCH_ZC)
    ped += Pos(x, (PED_Y0 + PED_Y1) / 2, WATCH_ZC) * Rot(90, 0, 0) * Cylinder(s.PED_W / 2, s.PED_T)
    ped -= Pos(x, PED_Y0 + 3, WATCH_ZC) * Rot(90, 0, 0) * Cylinder(s.CW_BORE / 2, 6.01)               # bore for Cartridge W
    hole_top = WATCH_ZC - s.CW_BORE / 2 + 1.0
    mouse = rbox(x - 8, x + 8, PED_Y0 - 1, PED_Y1 + 1, Z_STEEL1 - 1, hole_top - 8) + Pos(x, (PED_Y0 + PED_Y1) / 2, hole_top - 8) * Rot(90, 0, 0) * Cylinder(8, s.PED_T + 2)
    ped -= mouse
    for a in (0, 180):                                       # 2 x M3 tapped for the cartridge
        px, pz = polar(s.CW_BOLT_R, a)
        ped -= Pos(x + px, PED_Y0 + 6 + 3, WATCH_ZC + pz) * Rot(90, 0, 0) * Cylinder(1.25, 6)
    for dx in (-17, 17):                                     # 2 x M5 tapped from below
        ped -= vcyl(x + dx, (PED_Y0 + PED_Y1) / 2, Z_STEEL1 - 1, Z_STEEL1 + 12, 2.1)
    return ped

def deck_screws():
    """(x, y, slotted) -- front pair fixed, rear pair in slots so the walnut can move."""
    return [(14.0, 14.0, False), (188.5, 40.0, False), (14.0, 88.0, True), (141.0, 90.5, True)]

def build_deck(fin_foot):
    i = s.DECK_INSET
    deck = rbox(i, s.BASE_L - i, i, s.BASE_D - i, Z_STEEL1, Z_DECK1, 7)
    deck = fillet(deck.edges().group_by(Axis.Z)[-1], 2.0)
    deck -= rbox(FIN_X0 - 0.75, FIN_X1 + 0.75, fin_foot[0] - 1.5, s.BASE_D, Z_STEEL1 - 1, Z_DECK1 + 1)             # notch for the fin, open to the rear
    deck -= rbox(s.WATCH_X - s.PED_W / 2 - 0.6, s.WATCH_X + s.PED_W / 2 + 0.6, PED_Y0 - 1.2, PED_Y1 + 1.2, Z_STEEL1 - 1, Z_DECK1 + 1, 2)
    deck -= vcyl(s.PODS_X, s.PODS_Y, Z_STEEL1 - 1, Z_DECK1 + 1, s.CM_BODY_OD / 2 + 1.2)                             # AirPods cartridge sits on the steel
    wc = watch_cable()
    y_dive_end = max(p[1] for p in wc[:-1])
    deck -= rbox(s.WATCH_X - 7.5, s.WATCH_X + 7.5, PED_Y1 + 1.0, y_dive_end, Z_STEEL1 - 1, Z_DECK1 + 1, 3)          # slot where the watch cable dives (plug passes)
    deck -= rbox(s.WATCH_X - 7.75, s.WATCH_X + 7.75, y_dive_end - 4, s.BASE_D, Z_STEEL1 - 1, Z_STEEL1 + 8.5)        # channel under the deck to the rear
    wc_low = min((p[1] for p in wc if p[2] + s.PHONE_CABLE_DIA / 2 < Z_DECK1 - 1.6), default=PED_Y1 + 12)        # where the diving cable is below the leather
    ly0 = max(PED_Y1 + 3, wc_low + 1.0)
    deck -= rbox(22, 70, ly0, s.BASE_D - i - 3, Z_DECK1 - 1.2, Z_DECK1 + 1, 5)                                   # rebate for the leather landing
    for x, y, slotted in deck_screws():
        if slotted:
            deck -= rbox(x - 2.3, x + 2.3, y - 3.8, y + 3.8, Z_STEEL1 - 1, Z_DECK1 + 1, 2.2)
            deck -= rbox(x - 4.2, x + 4.2, y - 5.7, y + 5.7, Z_DECK1 - 2.6, Z_DECK1 + 1, 4.1)
        else:
            deck -= vcyl(x, y, Z_STEEL1 - 1, Z_DECK1 + 1, 2.3)
            deck -= Pos(x, y, Z_DECK1 - 2.6) * Cylinder(4.2, 3, align=ALIGN_MIN)
    leather = rbox(22.3, 69.7, ly0 + 0.3, s.BASE_D - i - 3.3, Z_DECK1 - 1.2, Z_DECK1 + 0.3, 4.7)
    return deck, leather

def build_plate(fin_foot, fin_xm):
    pl = rbox(0, s.BASE_L, 0, s.BASE_D, Z_STEEL0, Z_STEEL1, 10)
    pl = chamfer(pl.edges().group_by(Axis.Z)[-1], 1.5)
    holes = []
    for y in (fin_foot[0] + 9, fin_foot[1] - 9):
        holes.append(("fin_bolt", fin_xm, y, 2.75, True))
    for dx in (-17, 17):
        holes.append(("ped_bolt", s.WATCH_X + dx, (PED_Y0 + PED_Y1) / 2, 2.75, True))
    for x, y, _ in deck_screws():
        holes.append(("deck_tap", x, y, 1.65, False))
    for a in (90, 210, 330):
        px, py = polar(s.CM_BOLT_R, a)
        holes.append(("pods_tap", s.PODS_X - px, s.PODS_Y - py, 1.25, False))        # pods frame has X and Y reversed
    for name, x, y, r, through in holes:
        pl -= vcyl(x, y, (Z_STEEL0 - 1) if through else (Z_STEEL1 - 9), Z_STEEL1 + 1, r)
    cork = rbox(1.5, s.BASE_L - 1.5, 1.5, s.BASE_D - 1.5, 0, s.CORK_T, 9)
    for name, x, y, r, through in holes:
        if through:
            cork -= vcyl(x, y, -1, s.CORK_T + 1, 6.0)
    return pl, cork, holes

def phone_solids(angle=0.0, ring_above=0.0):
    w, h, th = s.PHONE_W_AT_BUTTONS, s.PHONE_H_IN_CASE, s.PHONE_T_IN_CASE
    body = Pos(0, -ring_above, th / 2) * Box(w, h, th)
    body = fillet(body.edges().filter_by(Axis.Z), 13)
    body = fillet(body.edges().group_by(Axis.Z)[-1], 2.5)
    y0 = s.PHONE_PUCK_DIA / 2 + s.PUCK_TO_PLATEAU_GAP
    y1 = h / 2 - ring_above - 5
    plateau = Pos(0, (y0 + y1) / 2, -s.CAMERA_PLATEAU_H / 2) * Box(w - 10, y1 - y0, s.CAMERA_PLATEAU_H)
    plateau = fillet(plateau.edges().filter_by(Axis.Z), 8)
    screen = Pos(0, -ring_above, th + 0.15) * Box(w - 8, h - 8, 0.3)
    screen = fillet(screen.edges().filter_by(Axis.Z), 10)
    loc = phone_frame().location * Pos(0, 0, s.LIP_T) * Rot(0, 0, angle)        # the case rests on the insert's lip, not on the puck
    return loc * body, loc * plateau, loc * screen

def watch_solids():
    L, S, Tk = s.WATCH_CASE
    body = Pos(0, 0, Tk / 2) * Box(L, S, Tk)
    body = fillet(body.edges().filter_by(Axis.Z), 11)
    body = fillet(body.edges().group_by(Axis.Z)[-1], 1.5)
    crown = Pos(12, S / 2 + 1.5, Tk / 2) * Rot(90, 0, 0) * Cylinder(3.6, 4)
    screen = Pos(0, 0, Tk + 0.15) * Box(L - 9, S - 9, 0.3)
    screen = fillet(screen.edges().filter_by(Axis.Z), 8)
    loc = watch_frame().location
    band = extrude(Ellipse(33, 37) - Ellipse(30.6, 34.6), s.BAND_W)
    band = Pos(s.WATCH_X, s.WATCH_FACE_Y + 31, WATCH_ZC - s.BAND_W / 2 - 7) * Rot(-13, 0, 0) * band
    band = band - rbox(s.WATCH_X - 27, s.WATCH_X + 27, s.WATCH_FACE_Y - 20, s.WATCH_FACE_Y + 1, 0, 300)
    return loc * (body + crown), loc * screen, band

def assemble(phone_angle=0.0, with_devices=True, pods_angle=0.0):
    parts, screws = [], []
    fin, cover, fin_foot, fin_xm = build_fin()
    ped = build_pedestal()
    deck, leather = build_deck(fin_foot)
    plate, cork, holes = build_plate(fin_foot, fin_xm)
    parts += [P("steel_plate", plate, "steel", "drill"), P("cork", cork, "cork", "laser"), P("deck", deck, "walnut", "router"),
              P("leather", leather, "leather", "laser"), P("fin", fin, "alu", "mill"), P("fin_cover", cover, "asa", "print"), P("pedestal", ped, "alu", "mill")]
    # phone position: socket + cartridge M
    pf = phone_frame().location
    cm, cm_info = cartridge("M")
    parts += [P("socket_m", pf * socket_m(), "alu", "mill"), P("phone_cart", pf * cm["body"], "alu", "mill", "phone_cart"),
              P("phone_insert", pf * cm["insert"], "asa", "print", "phone_cart"), P("phone_pad", pf * cm["pad"], "pad", "buy", "phone_cart"),
              P("phone_puck", pf * cm["puck"], "puck", "apple", "phone_cart"), P("phone_screws", pf * cm["screws"], "screw", "buy", "phone_cart")]
    for a in cm_info["angles"]:
        x, y = polar(cm_info["bolt_r"], a)
        head = phone_frame().location * Pos(x, y, cm_info["head_top"])
        screws.append(dict(name=f"phone cartridge M3 @{a}", pos=head.position, dir=phone_frame().z_dir, key_r=1.6, group="phone_cart"))
    # AirPods position: cartridge M straight on the steel
    af = pods_frame().location
    parts += [P("pods_cart", af * cm["body"], "alu", "mill", "pods_cart"), P("pods_insert", af * cm["insert"], "asa", "print", "pods_cart"),
              P("pods_pad", af * cm["pad"], "pad", "buy", "pods_cart"), P("pods_puck", af * cm["puck"], "puck", "apple", "pods_cart"),
              P("pods_screws", af * cm["screws"], "screw", "buy", "pods_cart")]
    for a in cm_info["angles"]:
        x, y = polar(cm_info["bolt_r"], a)
        head = af * Pos(x, y, cm_info["head_top"])
        screws.append(dict(name=f"AirPods cartridge M3 @{a}", pos=head.position, dir=Vector(0, 0, 1), key_r=1.6, group="pods_cart"))
    # watch position: cartridge W in the upright
    wf = watch_frame().location
    cw, cw_info = cartridge("W")
    parts += [P("watch_cart", wf * cw["body"], "alu", "mill", "watch_cart"), P("watch_insert", wf * cw["insert"], "asa", "print", "watch_cart"),
              P("watch_pad", wf * cw["pad"], "pad", "buy", "watch_cart"), P("watch_puck", wf * cw["puck"], "puck", "apple", "watch_cart"),
              P("watch_screws", wf * cw["screws"], "screw", "buy", "watch_cart")]
    for a in cw_info["angles"]:
        x, y = polar(cw_info["bolt_r"], a)
        head = wf * Pos(x, y, cw_info["head_top"])
        screws.append(dict(name=f"watch cartridge M3 @{a}", pos=head.position, dir=Vector(0, -1, 0), key_r=1.6, group="watch_cart"))
    for x, y, slotted in deck_screws():
        screws.append(dict(name=f"deck M4 at ({x:.0f},{y:.0f})", pos=Vector(x, y, Z_DECK1 - 0.3), dir=Vector(0, 0, 1), key_r=1.9, group="deck"))
        parts.append(P(f"deck_screw_{x:.0f}_{y:.0f}", vcyl(x, y, Z_DECK1 - 2.6, Z_DECK1 - 0.3, 3.9) + vcyl(x, y, Z_STEEL1 - 8, Z_DECK1 - 2.6, 2.0), "screw", "buy", "deck_screws"))
    for name, x, y, r, through in holes:
        if through:
            screws.append(dict(name=f"{name} M5 at ({x:.0f},{y:.0f})", pos=Vector(x, y, Z_STEEL0 - 2.75), dir=Vector(0, 0, -1), key_r=2.2, group="underside"))
            parts.append(P(f"{name}_{x:.0f}_{y:.0f}", vcyl(x, y, Z_STEEL0 - 2.75, Z_STEEL0, 4.75) + vcyl(x, y, Z_STEEL0, Z_STEEL1 + 10, 2.5), "screw", "buy", "underside_screws"))
    xm = fin_xm - s.PHONE_X
    for u in (-14, 14):
        head = phone_frame().location * Pos(xm, u, -s.CM_SEAT)
        screws.append(dict(name=f"socket-to-fin M5 at u={u}", pos=head.position, dir=phone_frame().z_dir, key_r=2.2, group="socket"))
    # cables
    pc, wc, ac = phone_cable(), watch_cable(), pods_cable()
    cables = dict(phone=pc, watch=wc, pods=ac)
    r = s.PHONE_CABLE_DIA / 2
    fc = {k: full_cable(v) for k, v in cables.items()}
    a_full = fc
    parts += [P("cable_phone", tube(fc["phone"], r), "cable", "apple", "cables"), P("cable_watch", tube(fc["watch"], r), "cable", "apple", "cables"),
              P("cable_pods", tube(fc["pods"], r), "cable", "apple", "cables")]
    g = GATHER
    sleeve = cyl(g, (g[0] + 6, g[1] + 60, 5), 4.8) + Pos(g[0] + 6, g[1] + 60, 5) * Sphere(4.8) + cyl((g[0] + 6, g[1] + 60, 5), (g[0] + 60, g[1] + 130, 5), 4.8)
    parts += [P("sleeve", sleeve, "sleeve", "buy", "cables")]
    devices = []
    if with_devices:
        body, plateau, screen = phone_solids(phone_angle)
        wb, ws, band = watch_solids()
        w, h, t = s.PODS_CASE_WHT
        top = PODS_FACE_Z + s.LIP_T
        case = rbox(s.PODS_X - h / 2, s.PODS_X + h / 2, s.PODS_Y - w / 2, s.PODS_Y + w / 2, top, top + t, 14)
        case = fillet(case.edges().group_by(Axis.Z)[-1], 6)
        case = case.rotate(Axis((s.PODS_X, s.PODS_Y, 0), (0, 0, 1)), pods_angle)   # the case can be put down at any angle
        devices = [P("phone_case", body + plateau, "case", "device", "phone"), P("phone_screen", screen, "screen", "device", "phone"),
                   P("watch_case", wb, "titanium", "device", "watch"), P("watch_screen", ws, "screen", "device", "watch"),
                   P("watch_band", band, "band", "device", "watch"), P("pods_case", case, "pods", "device", "pods")]
    return dict(parts=parts, devices=devices, screws=screws, cables=fc, cables_inside=cables, holes=holes, cm_info=cm_info, cw_info=cw_info, fin_foot=fin_foot, fin_xm=fin_xm)

def mirror_solid(p):
    return mirror(p, Plane.YZ.offset(s.BASE_L / 2))

DENSITY = dict(steel=7.85, alu=2.70, walnut=0.61, asa=1.07, cork=0.24, leather=0.9, puck=2.0, pad=2.5, screw=7.8, cable=1.3, sleeve=0.4)

def mass_and_cg(a):
    m_tot, mom, rows = 0.0, Vector(0, 0, 0), {}
    for p in a["parts"]:
        m = p.solid.volume / 1000 * DENSITY.get(p.mat, 1.0)
        m_tot += m; mom += p.solid.center(CenterOf.MASS) * m
        rows[p.name] = m
    return m_tot / 1000, mom / m_tot, rows

def export_scene(a, outdir, mirrored, phone_angle=0.0):
    os.makedirs(outdir, exist_ok=True)
    matmap = dict(steel="steel", alu="alu", walnut="walnut", asa="asa", cork="cork", leather="leather", puck="puck", pad="asa", screw="screw",
                  cable="cablew", sleeve="sleeve", case="case", screen="screen", titanium="titanium", band="band", pods="pods")
    items = []
    for p in a["parts"] + a["devices"]:
        sol = mirror_solid(p.solid) if mirrored else p.solid
        export_stl(sol, os.path.join(outdir, p.name + ".stl"), tolerance=0.04, angular_tolerance=0.15)
        items.append({"file": p.name + ".stl", "mat": matmap.get(p.mat, "asa")})
    fx = (lambda x: s.BASE_L - x) if mirrored else (lambda x: x)
    th = s.PHONE_T_IN_CASE + s.LIP_T + 0.45
    land = abs(phone_angle) % 180 == 90
    pw, ph = s.PHONE_W_AT_BUTTONS - 12, s.PHONE_H_IN_CASE - 12
    L, S, Tk = s.WATCH_CASE
    screens = [{"kind": "phone", "o": [fx(s.PHONE_X), s.PHONE_Y - th * math.cos(T), PHONE_Z + th * math.sin(T)], "x": [1, 0, 0], "y": [0, math.sin(T), math.cos(T)],
                "w": ph if land else pw, "h": pw if land else ph, "landscape": land},
               {"kind": "watch", "o": [fx(s.WATCH_X), s.WATCH_FACE_Y - Tk - 0.4, WATCH_ZC], "x": [1, 0, 0], "y": [0, 0, 1], "w": L - 11, "h": S - 11}]
    json.dump({"parts": items, "screens": screens if a["devices"] else []}, open(os.path.join(outdir, "scene.json"), "w"))

if __name__ == "__main__":
    a = assemble()
    bad = [p.name for p in a["parts"] + a["devices"] if not p.solid.is_valid]
    m, cg, rows = mass_and_cg(a)
    print(f"parts {len(a['parts'])}, invalid: {bad or 'none'}")
    print(f"mass {m:.2f} kg, centre of mass ({cg.X:.1f}, {cg.Y:.1f}, {cg.Z:.1f}); phone ring centre z={PHONE_Z}; deck top {Z_DECK1}")
    print("heaviest:", ", ".join(f"{k} {v:.0f} g" for k, v in sorted(rows.items(), key=lambda kv: -kv[1])[:8]))
    for k, pts in a["cables"].items():
        print(f"cable {k}: min bend radius {min_bend_radius(pts):.1f} mm, length in dock {sum((Vector(*q) - Vector(*p)).length for p, q in zip(pts[:-1], pts[1:])):.0f} mm")
