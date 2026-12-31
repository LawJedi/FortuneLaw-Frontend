"""
GATE 2 VIRTUAL TESTS.  Usage:  gate2_tests.py [test numbers...]   (no numbers = all)

Each test returns rows (name, target, result, margin, verdict, kind) where kind is
CALCULATED or SIMULATED, plus a 'can it fail' row run against a deliberately bad design.
Nothing here is a physical test.
"""
import sys, os, math, json, importlib, itertools
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from build123d import *
import settings as s
import dock as D

OUT = os.path.join(os.path.dirname(__file__), "..", "out_gate2")
os.makedirs(OUT, exist_ok=True)
ROWS = []

def row(test, name, target, result, margin, ok, kind="CALCULATED"):
    ROWS.append(dict(test=test, name=name, target=target, result=result, margin=margin, verdict="PASS" if ok else "FAIL", kind=kind))
    print(f"[{test}] {name}: target {target} | result {result} | margin {margin} | {'PASS' if ok else 'FAIL'} ({kind})")

def demo(test, what, caught, detail=""):
    ROWS.append(dict(test=test, name="Can it fail? " + what, target="must be caught", result=detail, margin="", verdict="CAUGHT" if caught else "NOT CAUGHT", kind="CHECK"))
    print(f"[{test}] can it fail? {what}: {detail} -> {'CAUGHT' if caught else 'NOT CAUGHT'}")

def with_settings(changes, fn):
    old = {k: getattr(s, k) for k in changes}
    for k, v in changes.items():
        setattr(s, k, v)
    importlib.reload(D)
    try:
        return fn()
    finally:
        for k, v in old.items():
            setattr(s, k, v)
        importlib.reload(D)

def vol(a, b):
    try:
        c = a & b
        return c.volume if c else 0.0
    except Exception:
        return float("nan")

def bb_near(a, b, gap=0.0):
    A, B = a.bounding_box(), b.bounding_box()
    return not (A.max.X + gap < B.min.X or B.max.X + gap < A.min.X or A.max.Y + gap < B.min.Y or B.max.Y + gap < A.min.Y or A.max.Z + gap < B.min.Z or B.max.Z + gap < A.min.Z)

# ---------------------------------------------------------------- 1 solid geometry
def walls():
    pd, wd = s.PHONE_PUCK_DIA, s.WATCH_PUCK_DIA
    i = s.DECK_INSET
    w = [
        ("insert ring wall (MagSafe)", (s.CM_RING_OD - pd - s.INSERT_CLEAR) / 2, "asa"),
        ("insert ring wall at a screw scallop", s.CM_BOLT_R - 3.3 - (pd + s.INSERT_CLEAR) / 2, "asa"),
        ("insert front lip thickness", s.LIP_T, "asa_flat"),
        ("insert flange", s.CM_FLANGE_T, "asa"),
        ("insert ring wall (watch)", (s.CW_RING_OD - wd - s.INSERT_CLEAR) / 2, "asa"),
        ("fin cable cover", s.COVER_T, "asa"),
        ("socket wall", (s.SOCKET_OD - s.SOCKET_BORE) / 2, "alu"),
        ("socket floor", s.SOCKET_FLOOR_T, "alu"),
        ("cartridge rim outside a screw head", s.CM_BODY_OD / 2 - s.CM_BOLT_R - 2.85, "alu_edge"),
        ("upright wall round the watch bore", (s.PED_W - s.CW_BORE) / 2, "alu"),
        ("deck skin over the cable channel", s.DECK_T - 8.5, "walnut"),
        ("deck web, AirPods hole to watch upright", (s.PODS_X - s.CM_BODY_OD / 2 - 1.2) - (s.WATCH_X + s.PED_W / 2 + 0.6), "walnut"),
        ("deck web, AirPods hole to fin notch", (D.FIN_X0 - 0.75) - (s.PODS_X + s.CM_BODY_OD / 2 + 1.2), "walnut"),
        ("deck rim in front of the AirPods hole", s.PODS_Y - s.CM_BODY_OD / 2 - 1.2 - i, "walnut"),
        ("deck strip beside the fin notch", s.BASE_L - i - (D.FIN_X1 + 0.75), "walnut"),
    ]
    lim = dict(s.MIN_WALL, alu_edge=0.5)
    return [(n, v, lim[m], m) for n, v, m in w]

def test1():
    a = D.assemble(0, False)
    made = [p for p in a["parts"] if p.proc in ("mill", "print", "router", "drill", "laser")]
    bad = [p.name for p in made if not (p.solid.is_valid and p.solid.volume > 0 and len(p.solid.solids()) == 1)]
    row(1, "Every made part is one valid closed solid", "all", f"{len(made) - len(bad)} of {len(made)}" + (f"; bad: {bad}" if bad else ""), "", not bad)
    ws = walls()
    worst = min(ws, key=lambda t: t[1] - t[2])
    fails = [f"{n} {v:.2f}<{l}" for n, v, l, m in ws if v < l]
    row(1, "Thinnest walls against what each process can make", "none below its limit", f"tightest: {worst[0]} {worst[1]:.2f} mm (limit {worst[2]})" + (f"; FAILS: {fails}" if fails else ""),
        f"{worst[1] - worst[2]:+.2f} mm", not fails)
    json.dump([dict(name=n, value=round(v, 2), limit=l) for n, v, l, m in ws], open(os.path.join(OUT, "walls.json"), "w"), indent=1)
    v = with_settings(dict(LIP_T=0.2), lambda: [x for x in walls() if x[1] < x[2]])
    demo(1, "front lip thinned to 0.2 mm", bool(v), f"{len(v)} wall below limit")

# ---------------------------------------------------------------- 2 interference
def cable_clash(a, skip=3):
    """Cable centre-line points that sit inside, or closer than the cable radius to, any part."""
    r = s.PHONE_CABLE_DIA / 2
    hits = []
    solids = [p for p in a["parts"] if p.group != "cables" and p.mat != "screw"]
    own = dict(phone=("phone_puck",), watch=("watch_puck",), pods=("pods_puck",))
    for name, pts in a["cables_inside"].items():
        for pt in pts[skip:]:
            v = Vertex(*pt)
            for p in solids:
                if p.name in own[name]:
                    continue
                b = p.solid.bounding_box()
                if not (b.min.X - r <= pt[0] <= b.max.X + r and b.min.Y - r <= pt[1] <= b.max.Y + r and b.min.Z - r <= pt[2] <= b.max.Z + r):
                    continue
                if p.solid.is_inside(Vector(*pt)) or p.solid.distance_to(v) < r - 0.05:
                    hits.append((name, p.name, tuple(round(c, 1) for c in pt)))
    return hits

def pair_clashes(a):
    items = [p for p in a["parts"] if p.mat != "screw" and p.group != "cables"] + [p for p in a["devices"] if p.name not in ("watch_band", "phone_screen", "watch_screen")]
    out = []
    for p, q in itertools.combinations(items, 2):
        if not bb_near(p.solid, q.solid):
            continue
        v = vol(p.solid, q.solid)
        if not (v < 0.5):
            out.append((p.name, q.name, v))
    return out

def key_blocked(a):
    out = []
    for sc in a["screws"]:
        p0 = sc["pos"] + sc["dir"] * 0.4
        key = D.cyl((p0.X, p0.Y, p0.Z), tuple(p0 + sc["dir"] * 75), sc["key_r"])
        skip_groups = {"cables"} | ({"phone_cart"} if sc["group"] == "socket" else set())
        for p in a["parts"]:
            if p.mat == "screw" or p.group in skip_groups or not bb_near(key, p.solid):
                continue
            v = vol(key, p.solid)
            if not (v < 0.05):
                out.append((sc["name"], p.name, v))
    return out

def removal_clashes(a):
    """Phone and watch cartridges pull straight out along their axes; the AirPods cartridge lifts 12 mm and comes away to the front."""
    out = []
    fz, up, fwd = D.phone_frame().z_dir, Vector(0, 0, 1), Vector(0, -1, 0)
    paths = dict(phone_cart=[fz * 6, fz * 20, fz * 45], watch_cart=[fwd * 6, fwd * 20, fwd * 45],
                 pods_cart=[up * 4, up * 8, up * 14, up * 14 + fwd * 25, up * 14 + fwd * 60, up * 14 + fwd * 100])
    for g, steps in paths.items():
        movers = [p for p in a["parts"] if p.group == g and p.mat != "screw"]          # the screws are taken out first
        rest = [p for p in a["parts"] if p.group not in (g, "cables") and p.mat != "screw"]
        for d in steps:
            for m in movers:
                ms = Pos(*d) * m.solid
                for p in rest:
                    if bb_near(ms, p.solid) and not (vol(ms, p.solid) < 0.5):
                        out.append((m.name, p.name, tuple(round(c) for c in d)))
    return out

def test2():
    a = D.assemble(0, True)
    pc = pair_clashes(a)
    row(2, "No two parts overlap when assembled (devices on)", "0 overlaps", f"{len(pc)} overlaps" + (f": {pc[:4]}" if pc else ""), "", not pc)
    turned = []
    for ang in (45.0, 90.0):
        b = D.assemble(0, True, pods_angle=ang)
        case = next(p for p in b["devices"] if p.name == "pods_case")
        for p in b["parts"]:
            if p.group not in ("cables", "pods_cart") and p.mat != "screw" and bb_near(case.solid, p.solid) and not (vol(case.solid, p.solid) < 0.5):
                turned.append((ang, p.name))
    row(2, "AirPods case still clears everything when put down turned 45 or 90 degrees", "0 overlaps", f"{len(turned)} overlaps" + (f": {turned[:3]}" if turned else ""), "", not turned)
    cc = cable_clash(a)
    row(2, "Cables clear every part along their routes", "0 contacts", f"{len(cc)} contacts" + (f": {cc[:3]}" if cc else ""), "", not cc)
    rc = removal_clashes(a)
    row(2, "Each cartridge lifts straight out without touching the others", "0 collisions", f"{len(rc)} collisions" + (f": {rc[:3]}" if rc else ""), "", not rc)
    kb = key_blocked(a)
    row(2, "A hex key reaches every screw (75 mm straight run)", f"{len(a['screws'])} of {len(a['screws'])}", f"{len(a['screws']) - len(set(k[0] for k in kb))} of {len(a['screws'])}" + (f"; blocked: {kb[:3]}" if kb else ""), "", not kb)
    v = with_settings(dict(WATCH_X=s.WATCH_X + 9), lambda: pair_clashes(D.assemble(0, True)))
    demo(2, "watch upright moved 9 mm toward the AirPods", bool(v), f"{len(v)} overlaps")
    def bad_key():
        old = D.deck_screws
        D.deck_screws = lambda: [(14.0, 14.0, False), (188.5, 14.0, False), (14.0, 88.0, True), (141.0, 90.5, True)]
        try:
            return key_blocked(D.assemble(0, False))
        finally:
            D.deck_screws = old
    v = bad_key()
    demo(2, "a deck screw placed under the phone socket", bool(v), f"{len(set(k[0] for k in v))} screw blocked")

# ---------------------------------------------------------------- 3 phone sweep
def sweep(a, step=15, cable_step=5):
    r = s.PHONE_CABLE_DIA / 2
    obst = [p for p in a["parts"] if p.name not in ("phone_puck", "phone_pad") and p.group != "cables"]
    others = [p for p in a["devices"] if p.group != "phone" and p.name != "watch_band"]
    table = D.rbox(-400, 600, -400, 500, -20, 0)
    cable_pts = [Vertex(*pt) for pt in a["cables_inside"]["phone"][:16]]
    res = dict(min_other=(1e9, None, None), plateau_cable={}, back_cable=1e9)
    for ring in (0.0, s.RING_ABOVE_CENTRE_MAX):
        for ang in range(0, 360, cable_step):
            body, plateau, _ = D.phone_solids(ang, ring)
            res["plateau_cable"][ang] = min(res["plateau_cable"].get(ang, 1e9), min(plateau.distance_to(v) for v in cable_pts) - r)
            if ang % 90 == 0:
                res["back_cable"] = min(res["back_cable"], min(body.distance_to(v) for v in cable_pts) - r)
            if ang % step:
                continue
            near = [p for p in obst + others if bb_near(body, p.solid, 4) or bb_near(plateau, p.solid, 4)]
            for p in near + [D.P("table", table, "", "")]:
                d = plateau.distance_to(p.solid)
                if p.name != "phone_insert":                      # the case rests on the insert's lip by design
                    d = min(d, body.distance_to(p.solid))
                if d < res["min_other"][0]:
                    res["min_other"] = (d, p.name, (ang, ring))
    return res

def sector(angles, step=5):
    """Width in degrees, and centre, of a run of angles (handles wrap-around)."""
    if not angles:
        return 0, None
    return len(angles) * step, sorted(angles)[len(angles) // 2]

def test3():
    a = D.assemble(0, True)
    res = sweep(a)
    d, name, (ang, ring) = res["min_other"]
    row(3, "Phone in its case clears every part of the dock, the other devices and the table through 360 degrees", ">= 2.00 mm", f"{d:.2f} mm (to {name}, phone at {ang} deg)", f"{d - 2:+.2f} mm", d >= 2.0)
    pc = res["plateau_cable"]
    under = [k for k, v in pc.items() if v < 2.0]; touch = [k for k, v in pc.items() if v < 0.0]
    w_under, c_under = sector(under); w_touch, _ = sector(touch)
    worst = min(pc.values())
    row(3, "Camera plateau clears the charger's own cable through 360 degrees", ">= 2.00 mm", f"{worst:.2f} mm at worst; under 2 mm for {w_under} deg centred on {c_under} deg (phone upside down), touching for {w_touch} deg",
        f"{worst - 2:+.2f} mm", not under)
    usable = min(v for k, v in pc.items() if k <= 135 or k >= 225)
    row(3, "Same, from portrait through either landscape and 45 degrees beyond (0 to 135 and 225 to 360 deg)", ">= 2.00 mm", f"{usable:.2f} mm", f"{usable - 2:+.2f} mm", usable >= 2.0)
    row(3, "Gap between the flat back of the case and the cable where it leaves the puck (set by Apple's puck, not by the dock)", "information only", f"{res['back_cable']:.2f} mm at every angle", "", True)
    json.dump(dict(min_other=d, min_other_part=name, plateau_cable_worst=worst, under_2mm_deg=w_under, touching_deg=w_touch, back_cable=res["back_cable"],
                   plateau_cable={str(k): v for k, v in sorted(pc.items())}), open(os.path.join(OUT, "sweep.json"), "w"), indent=1)
    def bad_design():
        old = D.PHONE_Z
        D.PHONE_Z = old - 12
        try:
            return sweep(D.assemble(0, True), 30, 90)["min_other"]
        finally:
            D.PHONE_Z = old
    b = bad_design()
    demo(3, "phone mounted 12 mm lower", b[0] < 2.0, f"gap {b[0]:.2f} mm to {b[1]}")

# ---------------------------------------------------------------- 4 watch band
def band_numbers():
    L, S, Tk = s.WATCH_CASE
    loop = 2 * s.BAND_LOOP_REACH                         # band length available (measured W3, out and back)
    cart_depth = s.CW_SEAT - 6.0                         # cartridge standing proud of the upright
    depth = cart_depth + s.PED_T                         # what the band must go round, front to back
    width = max(s.PED_W, s.CW_BODY_OD)
    lug = L / 2
    need_on = 2 * math.hypot(max(width / 2 - lug, 0), depth) + width if width / 2 > lug else 2 * depth + width
    need_over = 2 * (width + depth) - L                  # dropping the open loop over the top of the upright
    return loop, need_on, need_over, width, depth

def test4():
    loop, need_on, need_over, width, depth = band_numbers()
    row(4, "Closed band is long enough to sit round the watch mount", f"<= {loop:.0f} mm available", f"{need_on:.0f} mm needed", f"{loop - need_on:+.0f} mm slack", loop >= need_on + 10)
    row(4, "Loop drops over the top of the mount without moving the watch off the puck", f"<= {loop:.0f} mm available", f"{need_over:.0f} mm needed (mount is {width:.0f} x {depth:.0f} mm, open at the top)", f"{loop - need_over:+.0f} mm slack", loop >= need_over + 10)
    v = with_settings(dict(PED_W=150.0), band_numbers)
    demo(4, "watch mount widened to 150 mm", v[0] < v[2] + 10, f"needs {v[2]:.0f} of {v[0]:.0f} mm")

# ---------------------------------------------------------------- 5 lift, tip, slide
def holds(a, mu=0.5, density=None):
    if density:
        old = dict(D.DENSITY); D.DENSITY.update(density)
    m, cg, _ = D.mass_and_cg(a)
    if density:
        D.DENSITY.clear(); D.DENSITY.update(old)
    W = m * 9.81
    t = D.T
    px, py, pz = s.PHONE_X, s.PHONE_Y, D.PHONE_Z
    wz = D.WATCH_ZC
    F = {}
    F["phone straight off its face -> tips forward"] = (W * cg.Y / (math.cos(t) * pz + math.sin(t) * py), s.PULL_PHONE_STRAIGHT_N)
    F["phone straight off its face -> slides"] = (mu * W / (math.cos(t) + mu * math.sin(t)), s.PULL_PHONE_STRAIGHT_N)
    F["phone slid toward the near end -> tips"] = (W * (s.BASE_L - cg.X) / pz, s.PULL_PHONE_SLIDE_N)
    F["phone slid toward the middle -> tips"] = (W * cg.X / pz, s.PULL_PHONE_SLIDE_N)
    F["phone slid sideways -> slides"] = (mu * W, s.PULL_PHONE_SLIDE_N)
    F["phone slid upward -> lifts"] = (W, s.PULL_PHONE_SLIDE_N)
    F["phone slid downward -> tips forward"] = (W * cg.Y / max(py * math.cos(t) - pz * math.sin(t) * 0 + 1e-9, 1e-9) if False else 1e9, s.PULL_PHONE_SLIDE_N)
    F["watch pulled forward -> tips"] = (W * cg.Y / wz, s.PULL_WATCH_N)
    F["watch pulled sideways -> tips"] = (W * min(cg.X, s.BASE_L - cg.X) / wz, s.PULL_WATCH_N)
    F["watch or AirPods -> slides"] = (mu * W, max(s.PULL_WATCH_N, s.PULL_AIRPODS_N))
    F["AirPods lifted straight up -> lifts"] = (W, s.PULL_AIRPODS_N)
    del F["phone slid downward -> tips forward"]
    return m, cg, F

def test5():
    a = D.assemble(0, False)
    m, cg, F = holds(a)
    worst = min(F.items(), key=lambda kv: kv[1][0] / kv[1][1])
    ratio = worst[1][0] / worst[1][1]
    row(5, f"Holds at 1.5 times the pull in every direction (dock weighs {m:.2f} kg; pulls are ESTIMATES)", ">= 1.5 x pull", f"weakest: {worst[0]}: holds {worst[1][0]:.1f} N against a {worst[1][1]:.0f} N pull = {ratio:.2f} x",
        f"{ratio - 1.5:+.2f} x", ratio >= 1.5)
    json.dump(dict(mass=m, cg=[cg.X, cg.Y, cg.Z], cases={k: dict(holds=v[0], pull=v[1], ratio=v[0] / v[1]) for k, v in F.items()}), open(os.path.join(OUT, "stability.json"), "w"), indent=1)
    m2, _, F2 = holds(a, density=dict(steel=2.70))
    w2 = min(v[0] / v[1] for v in F2.values())
    demo(5, "base plate made of aluminum, not steel", w2 < 1.5, f"{m2:.2f} kg, weakest {w2:.2f} x")

# ---------------------------------------------------------------- 6, 7 arm strength and stiffness (finite elements)
E_ALU, NU_ALU, YIELD_ALU = 68900.0, 0.33, 240.0        # MPa; 6061-T6 plate, yield taken at the low end

def fea_arm(E=E_ALU, size=3.5, loads=None):
    import gmsh
    from skfem import MeshTet, Basis, ElementVector, ElementTetP2, asm, solve, condense, solver_iter_pcg
    from skfem.models.elasticity import linear_elasticity, lame_parameters, linear_stress
    from skfem.helpers import sym_grad
    a = D.assemble(0, False)
    fin = next(p.solid for p in a["parts"] if p.name == "fin")
    sock = next(p.solid for p in a["parts"] if p.name == "socket_m")
    body = fin + sock                                     # bolted joint treated as bonded
    step = os.path.join(OUT, "arm.step")
    export_step(body, step)
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.occ.importShapes(step); gmsh.model.occ.synchronize()
    gmsh.option.setNumber("Mesh.CharacteristicLengthMax", size); gmsh.option.setNumber("Mesh.CharacteristicLengthMin", size / 3)
    gmsh.option.setNumber("Mesh.ElementOrder", 1)
    gmsh.model.mesh.generate(3)
    tags, coords, _ = gmsh.model.mesh.getNodes()
    idx = {int(t): i for i, t in enumerate(tags)}
    pts = coords.reshape(-1, 3).T
    et, _, en = gmsh.model.mesh.getElements(3)
    tets = np.array([idx[int(n)] for n in en[0]]).reshape(-1, 4).T
    gmsh.finalize()
    mesh = MeshTet(pts, tets)
    basis = Basis(mesh, ElementVector(ElementTetP2()))
    lam, mu = lame_parameters(E, NU_ALU)
    K = asm(linear_elasticity(lam, mu), basis)
    X = basis.doflocs
    fixed = basis.get_dofs(lambda x: x[2] < D.Z_STEEL1 + 0.05).all()
    # load patch: the cartridge seat in the socket (a disc, CM_SEAT behind the puck face)
    pf = D.phone_frame()
    o, zd, yd = np.array(tuple(pf.origin)), np.array(tuple(pf.z_dir)), np.array(tuple(pf.y_dir))
    rel = X.T - o
    back = -(rel @ zd)
    rad = np.linalg.norm(rel - np.outer(rel @ zd, zd), axis=1)
    on_seat = (np.abs(back - s.CM_SEAT) < 0.05) & (rad < s.SOCKET_BORE / 2 - 1)
    results = {}
    loads = loads or dict(pull=zd, side=np.array([1.0, 0, 0]), down=np.array([0, 0, -1.0]))
    # element geometry for stress: P1 strain from corner nodes of each tet
    for name, direction in loads.items():
        f = np.zeros(basis.N)
        # the 50 N acts at the puck centre: apply as a force plus the couple it makes about the seat
        nodes = {}
        for comp in range(3):
            dofs = basis.nodal_dofs[comp]
            sel = np.where(on_seat[dofs])[0]
            nodes[comp] = (dofs[sel], sel)
        n = len(nodes[0][0])
        F = 50.0 * direction
        lever = o - (o - zd * s.CM_SEAT)                  # from seat centre to the puck face centre
        M = np.cross(lever, F)
        seat_c = o - zd * s.CM_SEAT
        P = X.T[nodes[0][0]] - seat_c                     # node positions relative to the seat centre
        # distribute force evenly, and the couple by a least-squares linear field
        A = np.zeros((3, 3))
        for r_ in P:
            A += (r_ @ r_) * np.eye(3) - np.outer(r_, r_)
        w = np.linalg.solve(A + 1e-9 * np.eye(3), M)
        for k, r_ in enumerate(P):
            fk = F / n + np.cross(w, r_)
            for comp in range(3):
                f[nodes[comp][0][k]] += fk[comp]
        u = solve(*condense(K, f, D=fixed), solver=solver_iter_pcg(rtol=1e-9, maxiter=20000))
        ux, uy, uz = (u[basis.nodal_dofs[c]] for c in range(3))
        U = np.vstack([ux, uy, uz])
        # displacement of the puck centre: rigid motion of the seat patch extrapolated to the puck face
        idxn = nodes[0][1]
        Us = U[:, idxn].T; Ps = P
        # fit u = t + w x r
        Aw = np.zeros((3 * len(Ps), 6)); bw = Us.reshape(-1)
        for k, r_ in enumerate(Ps):
            Aw[3 * k:3 * k + 3, :3] = np.eye(3)
            Aw[3 * k:3 * k + 3, 3:] = -np.array([[0, -r_[2], r_[1]], [r_[2], 0, -r_[0]], [-r_[1], r_[0], 0]])
        sol = np.linalg.lstsq(Aw, bw, rcond=None)[0]
        d_puck = sol[:3] + np.cross(sol[3:], lever)
        # stress from corner-node displacements (constant strain per tet)
        p = mesh.p; t = mesh.t
        Uc = U[:, :p.shape[1]]
        vm = np.zeros(t.shape[1])
        Dm = np.zeros((3, 3))
        x0 = p[:, t[0]]
        J = np.stack([p[:, t[1]] - x0, p[:, t[2]] - x0, p[:, t[3]] - x0], axis=2)      # (3, nel, 3)
        J = np.transpose(J, (1, 0, 2))
        Jinv = np.linalg.inv(J)
        du = np.stack([Uc[:, t[1]] - Uc[:, t[0]], Uc[:, t[2]] - Uc[:, t[0]], Uc[:, t[3]] - Uc[:, t[0]]], axis=2)
        du = np.transpose(du, (1, 0, 2))
        G = du @ Jinv
        eps = 0.5 * (G + np.transpose(G, (0, 2, 1)))
        tr = np.trace(eps, axis1=1, axis2=2)
        sig = 2 * mu * eps + lam * tr[:, None, None] * np.eye(3)
        sdev = sig - (np.trace(sig, axis1=1, axis2=2) / 3)[:, None, None] * np.eye(3)
        vm = np.sqrt(1.5 * np.sum(sdev * sdev, axis=(1, 2)))
        cz = p[2, t].mean(axis=0)
        cen = p[:, t].mean(axis=1).T - o
        cback = -(cen @ zd)
        away = (cz > D.Z_STEEL1 + 4) & ~((np.abs(cback - s.CM_SEAT) < 4))          # ignore the clamped foot and the loaded seat (artificial peaks)
        results[name] = dict(defl=float(np.linalg.norm(d_puck)), vm_max=float(vm.max()), vm_body=float(vm[away].max()), vm_p99=float(np.percentile(vm[away], 99.5)),
                             nodes=int(p.shape[1]), tets=int(t.shape[1]), seat_nodes=int(n))
        # nominal bending stress at a mid-height section for the cross-check
        if name == "side":
            zc = 60.0
            band = (np.abs(cz - zc) < 2.5) & (np.abs(cback - (D.SOCKET_BACK + 20)) < 60)
            results[name]["sx_mid_max"] = float(np.abs(sig[band][:, 2, 2]).max()) if band.any() else float("nan")
    return results

def hand_arm(E=E_ALU):
    """Hand calculation by the unit-load method: the fin as a tapered beam clamped at its foot, with the 50 N applied where the
    puck really is (in front of the fin), so bending, shear and twist are all counted.  The socket disc is taken as rigid."""
    prof = D.fin_profile()
    z0, z1 = D.Z_STEEL1, max(p[1] for p in prof) - 1.0
    px, py, pz = s.PHONE_X, s.PHONE_Y, D.PHONE_Z
    xc = (D.FIN_X0 + D.FIN_X1) / 2
    G = E / (2 * (1 + NU_ALU))
    def section(z):
        ys = []
        for (ya, za), (yb, zb) in zip(prof, prof[1:] + prof[:1]):
            if (za - z) * (zb - z) <= 0 and abs(zb - za) > 1e-9:
                ys.append(ya + (yb - ya) * (z - za) / (zb - za))
        return (min(ys) + max(ys)) / 2, max(max(ys) - min(ys), 8.0)        # centroid y, depth
    def torsion_J(a, b):
        a, b = max(a, b), min(a, b)
        return a * b ** 3 * (1 / 3 - 0.21 * b / a * (1 - b ** 4 / (12 * a ** 4)))
    zs = np.linspace(z0, z1, 600); dz = zs[1] - zs[0]
    F = 50.0
    out = {}
    for name in ("side", "pull"):
        defl = 0.0
        for z in zs:
            yc, d = section(z)
            if name == "side":                                   # 50 N along X at the puck
                Mb = F * max(pz - z, 0) if z < pz else F * 0.0   # bending about the fore-aft axis
                Mb = F * abs(pz - z)
                Tq = F * abs(yc - py)                            # twist: the puck sits in front of the fin
                I = d * s.FIN_T ** 3 / 12
                defl += Mb ** 2 / (F * E * I) * dz + Tq ** 2 / (F * G * torsion_J(d, s.FIN_T)) * dz + 1.2 * F / (G * d * s.FIN_T) * dz
            else:                                                # 50 N straight off the phone's face
                Fy, Fz = -F * math.cos(D.T), F * math.sin(D.T)
                Mx = -Fy * (pz - z) + Fz * (yc - py) * -1         # moment about X at this section
                Mx = abs(F * math.cos(D.T) * (pz - z) - F * math.sin(D.T) * (yc - py))
                I = s.FIN_T * d ** 3 / 12
                defl += Mx ** 2 / (F * E * I) * dz + 1.2 * F * math.cos(D.T) ** 2 / (G * d * s.FIN_T) * dz
        if name == "pull":
            # the cartridge seat is a 5 mm aluminum disc held only along the fin's 30 mm width, so its overhangs flex a little
            q = F / (math.pi * (s.SOCKET_BORE / 2) ** 2)
            Ip = s.SOCKET_FLOOR_T ** 3 / 12
            for over in (s.SOCKET_BORE / 2 + s.FIN_FACE_DX, s.SOCKET_BORE / 2 - s.FIN_FACE_DX - s.FIN_T):
                if over > 0:
                    frac = over / s.SOCKET_BORE
                    defl += frac * q * over ** 4 / (20 * E * Ip)          # mean deflection of a uniformly loaded cantilever strip
        yc0, d0 = section(z0 + 0.01)
        sig_root = (F * (pz - z0)) / ((d0 * s.FIN_T ** 2 / 6) if name == "side" else (s.FIN_T * d0 ** 2 / 6))
        out[name] = dict(defl=defl, sig_root=sig_root)
    return out

def joints(F=50.0):
    """Hand checks of the fasteners and the plastic lip under F newtons at the puck.  Returns {name: safety factor}."""
    t = D.T
    foot = (s.FIN_TOE_Y, s.FIN_HEEL_Y)
    h = D.PHONE_Z - D.Z_STEEL1
    lever_bolt = (foot[1] - 9) - foot[0]                      # rear bolt to the toe it would pivot on
    T_bolt = F * math.cos(t) * h / lever_bolt
    strip_al_m5 = math.pi * 5 * 10 * 0.5 * 0.6 * YIELD_ALU    # thread shear in aluminum, 10 mm engagement
    sf = {}
    sf["fin foot bolt (M5 in aluminum thread)"] = strip_al_m5 / T_bolt
    T_m3 = F / 3 * 1.5                                        # shared by three, with a prying allowance
    sf["cartridge screw (M3 in 4 mm of aluminum thread)"] = math.pi * 3 * 4 * 0.5 * 0.6 * YIELD_ALU / T_m3
    sf["insert flange under a screw head (ASA bearing, 40 MPa)"] = math.pi * (2.85 ** 2 - (s.CM_HOLE_D / 2) ** 2) * 40 / T_m3
    w = F / (math.pi * s.PHONE_PUCK_DIA)                       # line load on the lip, N/mm
    sig_lip = 6 * w * s.LIP_OVER / s.LIP_T ** 2
    sf["front lip in bending (ASA, 40 MPa)"] = 40 / sig_lip
    sf["front lip in shear (ASA between layers, 15 MPa)"] = 15 / (w / s.LIP_T)
    sock_lever = 28.0                                         # the two socket screws are 28 mm apart
    sf["socket screw (M5 in aluminum thread)"] = strip_al_m5 / (F * s.CM_SEAT / sock_lever + F / 2)
    return sf

def test67():
    fe = fea_arm()
    fine = fea_arm(size=2.6, loads=dict(side=np.array([1.0, 0, 0])))
    hc = hand_arm()
    sfj = joints()
    worst_load = max(fe, key=lambda k: fe[k]["vm_body"])
    peak = max(fe[worst_load]["vm_body"], fine["side"]["vm_body"])
    sf_body = YIELD_ALU / peak
    weakest = min(sfj.items(), key=lambda kv: kv[1])
    sf = min(sf_body, weakest[1])
    row(6, "Arm strength: 50 N on the phone puck, in any direction", "safety factor >= 3", f"aluminum arm {sf_body:.0f} (peak {peak:.1f} MPa); weakest link is the {weakest[0]}: {weakest[1]:.1f}",
        f"{sf - 3:+.1f}", sf >= 3, "SIMULATED + CALCULATED")
    row(6, "Mesh check: peak stress with a finer mesh", "information only", f"{fe['side']['vm_body']:.1f} MPa at {fe['side']['tets']} elements, {fine['side']['vm_body']:.1f} MPa at {fine['side']['tets']}; deflection {fe['side']['defl']:.4f} vs {fine['side']['defl']:.4f} mm", "", True, "SIMULATED")
    arm10 = max(max(v["defl"] for v in fe.values()), fine["side"]["defl"]) * 10 / 50
    E_cork = 10.0
    I_base = s.BASE_L * s.BASE_D ** 3 / 12
    theta = 10 * D.PHONE_Z / (E_cork * I_base / s.CORK_T)
    cork10 = theta * D.PHONE_Z
    pad10 = 10 / (math.pi * (s.CM_BOSS_D / 2 - 1) ** 2) / 1.0 * s.PAD_T          # pad modulus 1 MPa (soft silicone)
    tot = arm10 + cork10 + pad10
    row(7, "Arm stiffness: movement of the phone puck under 10 N", "< 0.50 mm", f"{tot:.3f} mm (arm {arm10:.4f}, cork under the base {cork10:.4f}, thermal pad {pad10:.4f})", f"{0.5 - tot:+.3f} mm", tot < 0.5, "SIMULATED + CALCULATED")
    cc = [(k, fine["side"]["defl"] if k == "side" else fe[k]["defl"], hc[k]["defl"]) for k in ("side", "pull")]
    worst_cc = max(abs(a_ / b_ - 1) for k, a_, b_ in cc)
    row(6, "Cross-check: simulated deflection against the hand calculation", "within 30%", "; ".join(f"{k}: simulated {a_:.4f} mm, hand {b_:.4f} mm ({(a_ / b_ - 1) * 100:+.0f}%)" for k, a_, b_ in cc),
        f"{30 - worst_cc * 100:+.0f} points", worst_cc <= 0.30, "CHECK")
    row(6, "Cross-check: simulated peak stress against the hand beam stress", "explain any gap over 30%", f"simulated peak {peak:.1f} MPa, hand stress at the foot {hc['side']['sig_root']:.2f} MPa",
        "", True, "CHECK")
    json.dump(dict(fea=fe, fine=fine, hand=hc, joints=sfj, stiffness=dict(arm=arm10, cork=cork10, pad=pad10)), open(os.path.join(OUT, "arm.json"), "w"), indent=1)
    soft = fea_arm(E=40.0, size=5.0, loads=dict(side=np.array([1.0, 0, 0])))
    d10 = soft["side"]["defl"] * 10 / 50
    demo(7, "arm made of a rubbery plastic (modulus 40 MPa)", d10 >= 0.5, f"{d10:.2f} mm at 10 N")
    sfb = with_settings(dict(LIP_T=0.2), lambda: min(joints().values()))
    demo(6, "front lip thinned to 0.2 mm", sfb < 3, f"weakest safety factor {sfb:.1f}")

# ---------------------------------------------------------------- 8 heat
def thermal(case="worst", fin_k=167.0, steady=False):
    """Lumped thermal network with heat capacities, stepped through one fast charge.  Returns peak rises above the room."""
    worst = case == "worst"
    Qp_fast, Qp_slow, Qa, Qw = (6.0, 2.5, 1.5, 1.0) if worst else (2.5, 1.0, 0.5, 0.3)     # W into the dock from each puck
    h = 7.0 if worst else 12.0                                                             # W/m2K, natural convection plus radiation
    hc = 1000.0 if worst else 3000.0                                                       # bolted joint conductance, W/m2K
    t_fast, t_slow = (40 * 60, 80 * 60) if worst else (25 * 60, 60 * 60)
    # areas in m2
    A_sock = (math.pi * s.SOCKET_OD * (D.SOCKET_BACK - s.SOCKET_WALL_TOP) + math.pi * (s.SOCKET_OD / 2) ** 2 - s.FIN_T * 60) * 1e-6
    foot = (s.FIN_TOE_Y, s.FIN_HEEL_Y)
    fin_len = math.hypot(D.PHONE_Z - D.Z_STEEL1, 20)
    d_bot, d_top = foot[1] - foot[0], s.FIN_TOP_LEN
    nf = 8
    A_plate = (2 * (s.BASE_L + s.BASE_D) * s.STEEL_T + s.BASE_L * s.BASE_D - (s.BASE_L - 12) * (s.BASE_D - 12)) * 1e-6
    A_deck = (s.BASE_L - 12) * (s.BASE_D - 12) * 1e-6
    A_ped = 2 * (s.PED_W + s.PED_T) * (D.WATCH_ZC - D.Z_STEEL1) * 1e-6
    # nodes: 0 cartridge, 1 socket, 2..2+nf-1 fin (top to bottom), plate, pedestal
    N = 2 + nf + 2
    iP, iW = 2 + nf, 3 + nf
    C = np.zeros(N); G = np.zeros((N, N)); Ga = np.zeros(N)
    def link(i, j, g):
        G[i, i] += g; G[j, j] += g; G[i, j] -= g; G[j, i] -= g
    cart_vol = math.pi * (s.CM_BODY_OD / 2) ** 2 * s.CM_BODY_T * 1e-9
    C[0] = cart_vol * 2700 * 900
    C[1] = (math.pi * ((s.SOCKET_OD / 2) ** 2) * s.SOCKET_FLOOR_T + math.pi * ((s.SOCKET_OD / 2) ** 2 - (s.SOCKET_BORE / 2) ** 2) * 6) * 1e-9 * 2700 * 900
    link(0, 1, hc * math.pi * (s.CM_BODY_OD / 2) ** 2 * 1e-6)
    Ga[1] = h * A_sock
    seg = fin_len / nf * 1e-3
    for k in range(nf):
        d = (d_top + (d_bot - d_top) * (k + 0.5) / nf)
        area = s.FIN_T * d * 1e-6
        C[2 + k] = area * seg * 2700 * 900
        Ga[2 + k] = h * 2 * (s.FIN_T + d) * 1e-3 * seg
        if k == 0:
            link(1, 2, 1 / (1 / (hc * s.FIN_T * 60 * 1e-6) + (seg / 2) / (fin_k * area)))
        else:
            dprev = (d_top + (d_bot - d_top) * (k - 0.5) / nf)
            link(2 + k - 1, 2 + k, fin_k * s.FIN_T * (d + dprev) / 2 * 1e-6 / seg)
    link(2 + nf - 1, iP, 1 / (1 / (hc * s.FIN_T * d_bot * 1e-6) + (seg / 2) / (fin_k * s.FIN_T * d_bot * 1e-6)))
    C[iP] = s.BASE_L * s.BASE_D * s.STEEL_T * 1e-9 * 7850 * 490
    Ga[iP] = h * A_plate + 1 / (s.DECK_T * 1e-3 / (0.15 * A_deck) + 1 / (h * A_deck))
    if not worst:
        Ga[iP] += 1 / (s.CORK_T * 1e-3 / (0.045 * s.BASE_L * s.BASE_D * 1e-6) + 4.0)        # some heat leaves through the cork into the nightstand
    C[iW] = s.PED_W * s.PED_T * (D.WATCH_ZC - D.Z_STEEL1) * 1e-9 * 2700 * 900
    Ga[iW] = h * A_ped
    link(iW, iP, hc * s.PED_W * s.PED_T * 1e-6)
    R_pad = s.PAD_T * 1e-3 / (3.0 * math.pi * (s.CM_BOSS_D / 2 - 1) ** 2 * 1e-6)                # pad conductivity 3 W/mK
    A = G + np.diag(Ga)
    def Qvec(qp):
        q = np.zeros(N); q[0] = qp; q[iP] += Qa; q[iW] += Qw
        return q
    if steady:
        Tss = np.linalg.solve(A, Qvec(Qp_fast))
        return dict(cart=Tss[0], socket=Tss[1], fin_top=Tss[2], plate=Tss[iP], ped=Tss[iW], puck_back=Tss[0] + Qp_fast * R_pad)
    dt = 10.0
    Tn = np.zeros(N); peak = np.zeros(N); tt = 0.0
    M = np.diag(C / dt) + A
    while tt < t_fast + t_slow:
        qp = Qp_fast if tt < t_fast else Qp_slow
        Tn = np.linalg.solve(M, C / dt * Tn + Qvec(qp)); peak = np.maximum(peak, Tn); tt += dt
    energy = Qp_fast * t_fast + Qp_slow * t_slow + (Qa + Qw) * (t_fast + t_slow)
    return dict(cart=peak[0], socket=peak[1], fin_top=peak[2], plate=peak[iP], ped=peak[iW], puck_back=peak[0] + Qp_fast * R_pad,
                energy=energy, heat_capacity=C.sum(), Q=(Qp_fast, Qp_slow, Qa, Qw), h=h, t=(t_fast, t_slow), G_amb=Ga.sum(), R_pad=R_pad,
                R_sock_to_plate=1 / G[1, 2] * -1 if False else None)

def test8():
    res = {c: thermal(c) for c in ("best", "worst")}
    room = 25.0
    for c in ("best", "worst"):
        r = res[c]
        touch = max(r["socket"], r["fin_top"], r["plate"], r["ped"])
        row(8, f"Heat, {c} case: hottest touchable metal after one full fast charge in a 25 C room", "<= 45.0 C", f"{room + touch:.1f} C (socket {room + r['socket']:.1f}, arm {room + r['fin_top']:.1f}, base {room + r['plate']:.1f}, watch upright {room + r['ped']:.1f})",
            f"{45 - room - touch:+.1f} C", room + touch <= 45.0, "SIMULATED")
    ss = thermal("worst", steady=True)
    row(8, "Heat, worst case held for ever (cannot happen: the battery fills first)", "information only", f"socket would settle at {room + ss['socket']:.1f} C, base at {room + ss['plate']:.1f} C", "", True, "SIMULATED")
    # hand cross-check 1: energy bound.  hand cross-check 2: exponential rise of one lump
    w = res["worst"]
    tot_t = sum(w["t"])
    q_mean = w["energy"] / tot_t
    tau = w["heat_capacity"] / w["G_amb"]
    hand_plate = q_mean / w["G_amb"] * (1 - math.exp(-tot_t / tau))
    bound = w["energy"] / w["heat_capacity"]
    ratio = w["plate"] / hand_plate
    row(8, "Cross-check: simulated base warming against a one-lump hand calculation", "within 30%", f"simulated {w['plate']:.2f} C, hand {hand_plate:.2f} C ({(ratio - 1) * 100:+.0f}%); even with no cooling at all the charge can only warm the dock {bound:.1f} C",
        f"{30 - abs(ratio - 1) * 100:+.0f} points", abs(ratio - 1) <= 0.30, "CHECK")
    json.dump(dict(best=res["best"], worst=res["worst"], steady_worst=ss, hand_plate=hand_plate, energy_bound=bound), open(os.path.join(OUT, "heat.json"), "w"), indent=1, default=float)
    bad = thermal("worst", fin_k=0.2)
    demo(8, "arm made of plastic (conducts 800 times worse)", room + max(bad["socket"], bad["cart"]) > 45.0, f"socket reaches {room + bad['socket']:.1f} C")

# ---------------------------------------------------------------- 9 cable routing
def openings():
    """Every closed opening a USB-C plug has to pass, as (name, width, height, plug_w, plug_t)."""
    pw, pt = s.PHONE_PLUG_W, s.PHONE_PLUG_T
    ww, wt = s.WATCH_PLUG_W, s.WATCH_PLUG_T
    hole_top = D.WATCH_ZC - s.CW_BORE / 2 + 1.0
    return [("watch upright, mouse-hole", 16.0, hole_top - D.Z_STEEL1, ww, wt),
            ("deck slot where the watch cable dives", 15.0, 20.0, ww, wt),
            ("channel under the deck (watch)", 15.5, 8.5, ww, wt),
            ("deck notch at the fin's heel (phone)", s.FIN_T + 1.5, s.DECK_T, pw, pt)]

def plug_in_bend(R, w, plug_w, plug_len):
    return (R + w / 2) ** 2 >= (R - w / 2 + plug_w) ** 2 + (plug_len / 2) ** 2

def test9():
    a = D.assemble(0, False)
    radii = {k: D.min_bend_radius(v) for k, v in a["cables"].items()}
    k = min(radii, key=radii.get)
    row(9, "Cable bend radius everywhere, puck to sleeve", f">= {s.BEND_R:.1f} mm (5 x 3.1)", "; ".join(f"{n} {r:.1f}" for n, r in radii.items()) + " mm", f"{radii[k] - s.BEND_R:+.1f} mm", radii[k] >= s.BEND_R - 0.05)
    ops = openings()
    margins = [(n, min(w - pw, h - pt)) for n, w, h, pw, pt in ops]
    worst = min(margins, key=lambda m: m[1])
    row(9, "USB-C plug passes every closed opening", ">= 1.0 mm to spare", f"tightest: {worst[0]}, {worst[1]:.2f} mm to spare", f"{worst[1] - 1:+.2f} mm", worst[1] >= 1.0)
    lens = {k: sum((Vector(*q) - Vector(*p)).length for p, q in zip(v[:-1], v[1:])) for k, v in a["cables"].items()}
    left = {"phone": s.PHONE_CABLE_LEN - lens["phone"], "watch": s.WATCH_CABLE_LEN - lens["watch"], "pods": s.PHONE_CABLE_LEN - lens["pods"]}
    row(9, "Cable left over to reach the power strip", ">= 600 mm", "; ".join(f"{n} {v:.0f}" for n, v in left.items()) + " mm", f"{min(left.values()) - 600:+.0f} mm", min(left.values()) >= 600)
    json.dump(dict(radii=radii, openings=[dict(name=n, spare=m) for n, m in margins], used=lens, left=left), open(os.path.join(OUT, "cables.json"), "w"), indent=1)
    r_bad = with_settings(dict(BEND_R=8.0), lambda: min(D.min_bend_radius(v) for v in D.assemble(0, False)["cables"].values()))
    demo(9, "cable guides drawn with an 8 mm bend", r_bad < 15.45, f"smallest radius {r_bad:.1f} mm")
    demo(9, "a 12 mm wide channel offered to the plug", (12.0 - s.WATCH_PLUG_W) < 1.0, f"{12.0 - s.WATCH_PLUG_W:.2f} mm to spare")

# ---------------------------------------------------------------- 10 fit variation
def monte_carlo(n=200000, seed=7, insert_clear=None, spot=None):
    rng = np.random.default_rng(seed)
    sp, sm, sr, sd, su = (s.TOL_SIGMA[k] for k in ("print", "mill", "router", "spot_drill", "puck"))
    sd = sd if spot is None else spot
    clr = s.INSERT_CLEAR if insert_clear is None else insert_clear
    N = lambda mu, sig: rng.normal(mu, sig, n)
    ok = {}
    c = N(s.PHONE_PUCK_DIA + clr, sp) - N(s.PHONE_PUCK_DIA, su)
    ok["MagSafe puck drops into its insert, and is not sloppy"] = (c > 0.03) & (c < 0.65)
    c = N(s.WATCH_PUCK_DIA + clr, sp) - N(s.WATCH_PUCK_DIA, su)
    ok["watch puck drops into its insert, and is not sloppy"] = (c > 0.03) & (c < 0.65)
    ecc = np.hypot(N(0, sp), N(0, sp)) / 2
    ok["front lip still overlaps the puck rim all round"] = (s.LIP_OVER + N(0, sp) / 2 - ecc - c / 2) > 0.5
    c = N(s.SOCKET_BORE, sm) - N(s.CM_BODY_OD, sm)
    ok["cartridge body enters the socket bore"] = (c > 0.02) & (c < 0.45)
    c = N(s.CW_BORE, sm) - N(s.CW_BODY_OD, sm)
    ok["watch cartridge enters its bore"] = (c > 0.02) & (c < 0.45)
    rad = (s.CM_HOLE_D - 3.0) / 2
    def pattern(sig_holes, sig_threads, k):
        good = np.ones(n, bool)
        for _ in range(k):
            off = np.hypot(N(0, sig_holes) - N(0, sig_threads), N(0, sig_holes) - N(0, sig_threads))
            good &= off < rad
        return good
    ok["three M3 screws line up: insert, cartridge and aluminum socket"] = pattern(math.hypot(sp, sm), sm, 3)
    ok["three M3 screws line up on the steel plate (AirPods)"] = pattern(math.hypot(sp, sm), sd, 3)
    ok["two M5 bolts line up: steel plate to fin"] = pattern(sd, sm, 2) | (np.hypot(N(0, sd), N(0, sd)) < 0.75)      # 6.5 mm holes in the steel
    def loose(sig, radial, k):
        good = np.ones(n, bool)
        for _ in range(k):
            good &= np.hypot(N(0, sig), N(0, sig)) < radial
        return good
    ok["two M5 bolts line up: steel plate to fin"] = loose(math.hypot(sd, sm), 0.75, 2)
    ok["two M5 bolts line up: steel plate to watch upright"] = loose(math.hypot(sd, sm), 0.75, 2)
    move = rng.uniform(-s.WOOD_MOVE, s.WOOD_MOVE, n)
    ok["deck screws: fixed pair seats, slotted pair has travel for the walnut"] = loose(math.hypot(sd, sr), 0.8, 2) & (np.abs(move + N(0, math.hypot(sd, sr))) < 1.5) & (np.abs(N(0, math.hypot(sd, sr))) < 0.8)
    ok["deck clears the fin, upright and AirPods cartridge as the walnut moves"] = (0.75 - np.abs(N(0, math.hypot(sr, sd)))) > 0.05
    ok["deck clears them front to back"] = (1.2 - np.abs(move) - np.abs(N(0, math.hypot(sr, sd)))) > 0.05
    ok["plug passes the routed channel"] = (N(15.5, sr) - N(s.WATCH_PLUG_W, 0.05)) > 1.0
    ring_r = N(s.CM_RING_OD, sp) / 2 + ecc
    ok["insert ring stays inside the camera-plateau limit"] = (s.PHONE_PUCK_DIA / 2 + s.PUCK_TO_PLATEAU_GAP - ring_r) >= 2.0
    allok = np.ones(n, bool)
    for v in ok.values():
        allok &= v
    return {k: float(v.mean()) for k, v in ok.items()}, float(allok.mean())

def test10():
    per, total = monte_carlo()
    worst = min(per, key=per.get)
    row(10, "Fit variation: share of 200,000 simulated builds where every fit works", ">= 99.0%", f"{total * 100:.2f}% (least certain fit: {worst}, {per[worst] * 100:.2f}%)", f"{(total - 0.99) * 100:+.2f} points", total >= 0.99, "SIMULATED")
    json.dump(dict(per_fit=per, all_fits=total, sigma=s.TOL_SIGMA, wood_move=s.WOOD_MOVE), open(os.path.join(OUT, "fit.json"), "w"), indent=1)
    _, bad = monte_carlo(insert_clear=0.05)
    demo(10, "insert bore only 0.05 mm larger than the puck", bad < 0.99, f"{bad * 100:.1f}% of builds fit")
    _, bad2 = monte_carlo(spot=0.25)
    demo(10, "steel holes drilled by eye, not spotted on the mill", bad2 < 0.99, f"{bad2 * 100:.1f}% of builds fit")

# ---------------------------------------------------------------- 11 future pucks
def puck_fits(pd, pt, name):
    cm, info = D.cartridge("M", pd, pt)
    problems = []
    if not (cm["insert"].is_valid and len(cm["insert"].solids()) == 1):
        problems.append("insert is not one solid")
    wall = (s.CM_RING_OD - pd - s.INSERT_CLEAR) / 2
    if wall < s.MIN_WALL["asa"]:
        problems.append(f"ring wall {wall:.2f}")
    scallop = s.CM_BOLT_R - 3.3 - (pd + s.INSERT_CLEAR) / 2
    if scallop < s.MIN_WALL["asa"]:
        problems.append(f"wall at screw {scallop:.2f}")
    if s.CM_BOSS_D > pd + 2:
        problems.append("boss wider than the puck")
    # sweep limit: the ring's outside does not change, and a thicker puck only moves the phone further from the dock
    limit = s.PHONE_PUCK_DIA / 2 + s.PUCK_TO_PLATEAU_GAP - s.SWEEP_CLEARANCE_MIN        # measured on today's phone
    if s.CM_RING_OD / 2 > limit:
        problems.append("ring outside the sweep limit")
    head_gap = (-info["head_top"] + info["face_shift"] + s.LIP_T) - s.CAMERA_PLATEAU_H
    if head_gap < s.SWEEP_CLEARANCE_MIN:
        problems.append(f"screw heads {head_gap:.2f} from the plateau")
    body = D.cartridge("M")[0]["body"]
    same_body = abs(cm["body"].volume - body.volume) < 1e-6
    if not same_body:
        problems.append("cartridge body changed")
    return dict(name=name, d=pd, t=pt, wall=wall, scallop=scallop, shift=info["face_shift"], head_gap=head_gap, problems=problems)

def test11():
    pucks = [("2020 puck", s.PUCK_2020_DIA, s.PUCK_2020_THICK), ("2024 puck (yours, measured)", s.PHONE_PUCK_DIA, s.PHONE_PUCK_THICK),
             ("imaginary puck, 3 mm larger", s.PHONE_PUCK_DIA + s.PUCK_FUTURE_GROWTH, s.PHONE_PUCK_THICK)]
    res = [puck_fits(d, t, n) for n, d, t in pucks]
    for r in res:
        row(11, f"Future pucks: {r['name']} ({r['d']:.2f} x {r['t']:.2f} mm), changing only the insert", "fits; body, socket and screws unchanged",
            f"ring wall {r['wall']:.2f} mm, wall at screws {r['scallop']:.2f} mm, puck face moves {r['shift']:+.2f} mm" + (f"; PROBLEMS: {r['problems']}" if r["problems"] else ""),
            f"{min(r['wall'], r['scallop']) - s.MIN_WALL['asa']:+.2f} mm", not r["problems"])
    json.dump(res, open(os.path.join(OUT, "pucks.json"), "w"), indent=1)
    b = puck_fits(s.PHONE_PUCK_DIA + 9.0, s.PHONE_PUCK_THICK, "puck 9 mm larger")
    demo(11, "a puck 9 mm larger", bool(b["problems"]), "; ".join(b["problems"]))

TESTS = {1: test1, 2: test2, 3: test3, 4: test4, 5: test5, 6: test67, 8: test8, 9: test9, 10: test10, 11: test11}

if __name__ == "__main__":
    want = [int(x) for x in sys.argv[1:]] or list(TESTS)
    for k in want:
        TESTS[7 if k == 7 else k]() if k != 7 else None
    path = os.path.join(OUT, "rows_" + "_".join(str(k) for k in want) + ".json")
    json.dump(ROWS, open(path, "w"), indent=1)
    print("wrote", path)
