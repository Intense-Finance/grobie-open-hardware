# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0.txt).
# (The older dual-licence note below is kept unchanged; for this repository the code is GPL-3.0-only.)
# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06d - SHL-012 yoke cowl, OPTION STUDY (not a release).
# Method (same rules as the unfinished Rev 05b envelope study, cad/rev05-shop/cowl/, updated to Rev 06c parts):
#   outer = convex hull of [ H2 torso_link above Z 1540 grown 6.0 (3.0 clearance + 3.0 ASA wall, D2/E1) , FIT-BMP-002-L/R grown 6.0 ,
#           coat envelope ENV_003 outer surface in Z 1540..1586 (so the cowl meets the coat line) ]
#   inner = outer offset 3.0 mm inward (exact for a convex hull: half-spaces shifted by the wall)
#   shell = (outer - inner) in the slab Z_LO..1640 (collar COL-001 B seats at Z 1640, A6a)
#   minus shoulder keep-outs: shoulder pitch + roll links revolved a full turn about the pitch axis, + 8.0 mm (Rev 05b rule; conservative)
#   minus head keep-out: lowest swept point of head pitch + yaw links over the FULL H2 limits (not the soft limits), minus 12.0 mm (Rev 05b rule)
# Options (drawn on sheet GRO-MS-101, the choice is the Proprietor's): A1 one piece, A2 split L/R at Y 0, A3 split front/back at X = shoulder axis.
# Lower edge: butt at Z 1560 (coat trimmed above Z 1560, decision log H3) OR a 20 mm lap down to Z 1540. Both are built so the sheet can show both.
import sys, time, json, numpy as np, trimesh, manifold3d as mf
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop/rev06d/scripts"); from r6d_common import *
from scipy.spatial import ConvexHull, HalfspaceIntersection
ZB, GROW, WALL, KO, ZTOP, HEADKO = 1540.0, 6.0, 3.0, 8.0, 1640.0, 12.0
def uverts(n): return np.unique(np.round(load(INT + n + ".stl").vertices, 2), axis=0)
T = uverts("torso_link"); T = T[T[:, 2] >= ZB - 10]
PL = np.concatenate([np.array(json.load(open(S6 + "work/meshes-rev06/%s.mesh.json" % k))["v"]) for k in ("FIT-BMP-002-L", "FIT-BMP-002-R")])
COAT = load(FIG + "ENV_003_COAT_TORSO.stl"); CV = COAT.vertices[(COAT.vertices[:, 2] >= ZB) & (COAT.vertices[:, 2] <= 1586.0)]
d = np.random.default_rng(0).normal(size=(300, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; d = np.concatenate([d, np.eye(3), -np.eye(3)])
def grow(P, g):
    h = ConvexHull(P); HV = P[h.vertices]; return (HV[:, None, :] + g * d[None]).reshape(-1, 3)
P = np.concatenate([grow(np.concatenate([T, PL]), GROW), CV])
H = ConvexHull(P); eq = H.equations.copy()                       # n.x + c <= 0 inside
eq_in = eq.copy(); eq_in[:, 3] += WALL                            # shift every face plane inward by the wall
inner_pts = HalfspaceIntersection(eq_in, np.array([0.0, 0.0, 1600.0])).intersections
OUT = hull_mf(P[H.vertices]); INN = hull_mf(inner_pts)
# shoulder keep-outs (lathes)
def lathe(links, jn, nseg=96):
    c = np.array(J[jn]["centre_mm"]); a = np.array(J[jn]["axis"], float); a /= np.linalg.norm(a)
    X = np.concatenate([uverts(l) for l in links]); r = X - c; s = r @ a; rho = np.linalg.norm(r - s[:, None] * a, axis=1)
    sb = np.arange(np.floor(s.min()) - 2, np.ceil(s.max()) + 4, 2.0); Rr = []
    for s0 in sb:
        m = np.abs(s - s0) <= 2.0 + KO; Rr.append(float(rho[m].max() + KO) if m.any() else 0.0)
    S = [sb[0] - KO] + sb.tolist() + [sb[-1] + KO]; Rr = [Rr[0]] + Rr + [Rr[-1]]
    e1 = np.cross(a, [1, 0, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(a, e1); pts = []
    for s0, r0 in zip(S, Rr):
        r0 = max(r0, 1.0)
        for t in np.linspace(0, 2 * np.pi, nseg, endpoint=False): pts.append(c + s0 * a + r0 * (np.cos(t) * e1 + np.sin(t) * e2))
    # profile is piecewise; hull per consecutive ring pair keeps it near-exact and manifold
    pts = np.array(pts).reshape(len(S), nseg, 3); M = None
    for i in range(len(S) - 1):
        h = hull_mf(np.concatenate([pts[i], pts[i + 1]])); M = h if M is None else M + h
    return M, dict(centre=c.tolist(), axis=a.tolist(), s_range=[float(min(S)), float(max(S))], r_max=float(max(Rr)))
t0 = time.time(); KL, kl = lathe(["left_shoulder_pitch_link", "left_shoulder_roll_link"], "left_shoulder_pitch_joint")
KR, kr = lathe(["right_shoulder_pitch_link", "right_shoulder_roll_link"], "right_shoulder_pitch_joint"); print("lathes", round(time.time() - t0, 1), flush=True)
# head keep-out: heightfield of the lowest swept head point (full H2 limits), minus HEADKO, as a solid from that surface up to Z 2200
hp, hy = J["head_pitch_joint"], J["head_yaw_joint"]; cp, cy = np.array(hp["centre_mm"]), np.array(hy["centre_mm"])
HPL = uverts("head_pitch_link"); HYL = uverts("head_yaw_link"); HYL = HYL[HYL[:, 2] < 1790]
def sweep(pl, yl):
    SW = []
    for ya in np.radians(np.arange(yl[0], yl[1] + 0.1, 5)):
        Y = (HYL - cy) @ rot(hy["axis"], ya).T + cy; B = np.concatenate([HPL, Y])
        for pa in np.radians(np.arange(pl[0], pl[1] + 0.1, 3)): SW.append((B - cp) @ rot(hp["axis"], pa).T + cp)
    return np.concatenate(SW)
lim = [np.degrees(float(x)) for x in hp["limits_rad"]]; ylim = [np.degrees(float(x)) for x in hy["limits_rad"]]
SWF = sweep(lim, ylim); SWS = sweep((1, 48), (-55, 55))
g = 4.0; xs = np.arange(-200, 201, g); ys = np.arange(-200, 201, g); Hf = np.full((len(xs), len(ys)), 2100.0)
ix = np.clip(np.round((SWF[:, 0] + 200) / g).astype(int), 0, len(xs) - 1); iy = np.clip(np.round((SWF[:, 1] + 200) / g).astype(int), 0, len(ys) - 1); np.minimum.at(Hf, (ix, iy), SWF[:, 2])
Hs = Hf.copy(); n = int(np.ceil(HEADKO / g))
for dx in range(-n, n + 1):
    for dy in range(-n, n + 1):
        rr = np.hypot(dx * g, dy * g)
        if rr <= HEADKO: Hs = np.minimum(Hs, np.roll(np.roll(Hf, dx, 0), dy, 1) - np.sqrt(HEADKO ** 2 - rr ** 2))
Hs = np.minimum(Hs, 2150.0)
# heightfield solid: closed grid mesh from the cut surface up to Z 2200 (as Rev 05b), only over the cells where the surface is below ZTOP
def hfield(xs, ys, Z, ztop=2200.0):
    nx, ny = len(xs), len(ys); V = []; F = []
    B = lambda i, j: i * ny + j; Tt = lambda i, j: nx * ny + i * ny + j
    for i in range(nx):
        for j in range(ny): V.append((xs[i], ys[j], Z[i, j]))
    for i in range(nx):
        for j in range(ny): V.append((xs[i], ys[j], ztop))
    for i in range(nx - 1):
        for j in range(ny - 1):
            F += [(B(i, j), B(i, j + 1), B(i + 1, j + 1)), (B(i, j), B(i + 1, j + 1), B(i + 1, j))]
            F += [(Tt(i, j), Tt(i + 1, j + 1), Tt(i, j + 1)), (Tt(i, j), Tt(i + 1, j), Tt(i + 1, j + 1))]
    edge = [(i, 0) for i in range(nx)] + [(nx - 1, j) for j in range(1, ny)] + [(i, ny - 1) for i in range(nx - 2, -1, -1)] + [(0, j) for j in range(ny - 2, 0, -1)]
    for (i0, j0), (i1, j1) in zip(edge, edge[1:] + edge[:1]): F += [(B(i0, j0), B(i1, j1), Tt(i1, j1)), (B(i0, j0), Tt(i1, j1), Tt(i0, j0))]
    m = trimesh.Trimesh(np.array(V), np.array(F), process=True); m.fix_normals(); return m
t0 = time.time(); HM = hfield(xs, ys, np.minimum(Hs, 2190.0)); HEAD = to_mf(HM); print("head keep-out built", round(time.time() - t0, 1), "s, watertight", HM.is_watertight, flush=True)
# pitch-link-only revolve (for option B caps)
def prof_only(links, jn):
    c = np.array(J[jn]["centre_mm"]); a = np.array(J[jn]["axis"], float); a /= np.linalg.norm(a)
    X = np.concatenate([uverts(l) for l in links]); r = X - c; s_ = r @ a; rho = np.linalg.norm(r - s_[:, None] * a, axis=1)
    return c, a, float(s_.min()), float(s_.max()), float(rho.max())
def cyl_between(c, a, s0, s1, r, nseg=96):
    e1 = np.cross(a, [1, 0, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(a, e1); t = np.linspace(0, 2 * np.pi, nseg, endpoint=False)
    ring = lambda s: [c + s * a + r * (np.cos(u) * e1 + np.sin(u) * e2) for u in t]
    return hull_mf(np.array(ring(s0) + ring(s1)))
CAPS = {}; capinfo = {}
for sd, sg in (("L", 1), ("R", -1)):
    c, a, smin, smax, rmax = prof_only(["%s_shoulder_pitch_link" % ("left" if sd == "L" else "right")], "%s_shoulder_pitch_joint" % ("left" if sd == "L" else "right"))
    # axial span: from the torso side (inboard end of the pitch link) to the roll joint plane (outboard); radius = pitch link + KO (inner) and + KO + WALL (outer)
    rj = np.array(J["%s_shoulder_roll_joint" % ("left" if sd == "L" else "right")]["centre_mm"]); s_roll = float((rj - c) @ a)
    lo_s, hi_s = (smin - KO, s_roll) if sg > 0 else (s_roll, smax + KO)
    rin = rmax + KO; rout = rin + WALL
    capinfo[sd] = dict(axis_centre=c.round(1).tolist(), axis=a.round(4).tolist(), pitch_link_r_max=round(rmax, 1), cap_inner_r=round(rin, 1), cap_outer_r=round(rout, 1), axial_span_s=[round(lo_s, 1), round(hi_s, 1)], roll_joint_s=round(s_roll, 1))
def shell_B(zlo):
    S = (OUT - INN) ^ box((-400, -400, zlo), (400, 400, ZTOP))
    S = S - KL - KR
    for sd in "LR":
        capo, capi = CAPS[sd]; S = (S + (capo - capi)) - capi
    S = S - to_mf(load(INT + "torso_link.stl").convex_hull) if False else S
    if HEAD is not None: S = S - HEAD
    return S
def shell(zlo):
    S = (OUT - INN) ^ box((-400, -400, zlo), (400, 400, ZTOP))
    S = S - KL - KR
    if HEAD is not None: S = S - HEAD
    return S
res = {"option_B_caps": capinfo, "method": "see header", "params": dict(ZB=ZB, GROW=GROW, WALL=WALL, KO=KO, ZTOP=ZTOP, HEADKO=HEADKO),
       "shoulder_keepout_L": kl, "shoulder_keepout_R": kr, "head_sweep_lowest_Z_full_limits": round(float(SWF[:, 2].min()), 1),
       "head_cut_surface_min_Z": round(float(Hs.min()), 1), "options": {}}
TM = load(INT + "torso_link.stl"); COL = load(S6 + "print-parts/COL-001-revB-trimmed-Z1640.stl")
EPA = load(FIG + "DET_EPA_epaulette_boards_straps.stl")
def mind(a_pts, mesh):
    q = trimesh.proximity.ProximityQuery(mesh); return float(np.abs(q.signed_distance(a_pts)).min()), q
for lab, zlo in (("butt_Z1560", 1560.0), ("lap_Z1540", 1540.0)):
    t0 = time.time(); S = shell(zlo); m = from_mf(S); print(lab, "shell", round(time.time() - t0, 1), len(m.faces), flush=True); parts = {"A1_one_piece": [m]}

    for nm, cut in (("A2_split_LR_at_Y0", ("Y", 0.0)), ("A3_split_front_back_at_X0", ("X", 0.0))):
        ax = {"X": 0, "Y": 1}[cut[0]]; lo = [-400, -400, 0]; hi = [400, 400, 2200]; hi2 = list(hi); lo2 = list(lo); hi2[ax] = cut[1]; lo2[ax] = cut[1]
        parts[nm] = [from_mf(S ^ box(lo, hi2)), from_mf(S ^ box(lo2, hi))]
    for nm, ps in parts.items():
        info = []
        for k, p in enumerate(ps):
            ext = (p.bounds[1] - p.bounds[0]).round(1).tolist()
            info.append(dict(piece=k + 1, bounds=p.bounds.round(1).tolist(), extents=ext, fits_350_bed_axis_aligned=fits_bed(ext), watertight=bool(p.is_watertight), volume_cm3=round(p.volume / 1000, 1),
                             mass_ASA_g=round(p.volume / 1000 * 1.07), mass_PA12_g=round(p.volume / 1000 * 1.01)))
            tag = {"A1_one_piece": "A1", "A2_split_LR_at_Y0": "A2-%s" % ("R" if k == 0 else "L"), "A3_split_front_back_at_X0": "A3-%s" % ("BACK" if k == 0 else "FRONT"), "B1_capped_one_piece": "B1", "B2_capped_split_LR_at_Y0": "B2-%s" % ("R" if k == 0 else "L")}[nm]
            save_stl(p, R + "cad/SHL-012-rev06d-OPTION-%s-%s.stl" % (tag, lab), "SHL-012 option %s %s" % (tag, lab))
        res["options"].setdefault(lab, {})[nm] = info
    # checks (on the one-piece body; splits are subsets)
    surf = np.concatenate([m.sample(6000), m.vertices[np.random.default_rng(2).choice(len(m.vertices), min(len(m.vertices), 4000), replace=False)]])
    t0 = time.time(); dt, _ = mind(surf, TM); print("dist", round(time.time() - t0, 1), flush=True); qT = trimesh.proximity.ProximityQuery(TM)
    inside_torso = int((qT.signed_distance(surf) > 0).sum())
    hq = trimesh.proximity.ProximityQuery(m)
    def head_clear(SW):
        sub = SW[np.random.default_rng(1).choice(len(SW), min(len(SW), 15000), replace=False)]
        sd = hq.signed_distance(sub); return round(float(-sd.max()), 2) if (sd > 0).any() else round(float(np.abs(sd).min()), 2), int((sd > 0).sum())
    hf, hfin = head_clear(SWF); hs, hsin = head_clear(SWS)
    # collar seat: overlap of the cowl top rim with the collar base
    top = m.section(plane_origin=[0, 0, ZTOP - 0.5], plane_normal=[0, 0, 1]); cb = COL.section(plane_origin=[0, 0, ZTOP + 0.5], plane_normal=[0, 0, 1])
    rim = None
    if top is not None and cb is not None:
        import shapely.geometry as sg, shapely.ops as so
        def poly(sec):
            pl, _ = sec.to_2D(to_2D=np.eye(4)); return so.unary_union([p for p in pl.polygons_full])
        pt, pc = poly(top), poly(cb); rim = dict(cowl_top_ring_area_mm2=round(pt.area), collar_base_area_mm2=round(pc.area), overlap_mm2=round(pt.intersection(pc).area),
                                              cowl_top_bounds=[round(x, 1) for x in pt.bounds], collar_base_bounds=[round(x, 1) for x in pc.bounds])
    eq_ = trimesh.proximity.ProximityQuery(m).signed_distance(EPA.vertices)
    # Option B (moving shoulder cap carried by the shoulder pitch link, a surface of revolution about the pitch axis, so it sweeps only itself):
    # radial room between the fixed cowl and the pitch axis inside the cap's axial span. A cap of outer radius r_out fits if room >= r_out + 3.0 running clearance.
    roomB = {}
    for sd in "LR":
        ci = capinfo[sd]; c = np.array(ci["axis_centre"]); a = np.array(ci["axis"]); r_ = surf - c; s_ = r_ @ a; rho = np.linalg.norm(r_ - s_[:, None] * a, axis=1)
        sel = (s_ >= min(ci["axial_span_s"])) & (s_ <= max(ci["axial_span_s"]))
        roomB[sd] = dict(min_radius_from_pitch_axis_to_fixed_cowl_mm=round(float(rho[sel].min()), 1) if sel.any() else None, cap_outer_r_needed_mm=ci["cap_outer_r"], running_clearance_mm=3.0,
                         fits=bool(sel.any() and rho[sel].min() >= ci["cap_outer_r"] + 3.0) if sel.any() else True)
    res["options"][lab]["option_B_moving_cap_room"] = roomB
    res["options"][lab]["checks_one_piece"] = dict(min_to_H2_torso_mm=round(dt, 2), surface_points_inside_torso=inside_torso,
        head_full_H2_limits=dict(min_clearance_mm=hf, points_inside_cowl=hfin), head_soft_limits_pitch1_48_yaw55=dict(min_clearance_mm=hs, points_inside_cowl=hsin),
        collar_seat_at_Z1640=rim, epaulette_vertices_inside_cowl_wall=int((eq_ > 0).sum()), epaulette_vertices_total=len(EPA.vertices))
json.dump(res, open(R + "work/shl012_cowl_options_rev06d.json", "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "options"}, indent=1))
for lab in res["options"]:
    print(lab, json.dumps(res["options"][lab]["checks_one_piece"]))
    for nm, info in res["options"][lab].items():
        if nm[0] in "AB": print("  ", nm, [(i["extents"], i["fits_350_bed_axis_aligned"], i["watertight"], i["mass_ASA_g"]) for i in info])
