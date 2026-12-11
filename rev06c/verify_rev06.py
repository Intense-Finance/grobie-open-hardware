# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06 - verification of the coat-support frame.
# 1 H2 clearance (all 34 links, URDF zero pose x1.0260, exact point-to-triangle). 2 Heightfield intrusion into the torso back. 3 BANDED coat check:
#   signed distance to coat envelope ENV_003 (outside = negative) minus the 3.0 mm ASA wall, min per 10 mm Z band; pass = >= 3.0 mm margin everywhere.
# 4 Bumper gaps (ray along -n to torso_link). 5 Shoulder sweep: L+R pitch (5 deg) x roll (7 steps) over URDF limits, pitch+roll+yaw+elbow links vs every
#   frame part; poses where the arm already intrudes the torso_link (robot self-collision) are listed separately. 6 Coat-lug gaps at the ring and rails.
import sys, json, glob, numpy as np
exec(open("/workspace/grobie/cad/rev05-shop/verify_rev05.py").read().split("H2 = {")[0])
W = "/var/tmp/grobie-cad/rev06/"; OUT = "/workspace/grobie/cad/rev06-shop/work/"
F = json.load(open(OUT + "frame_rev06.json")); fr = F["frame"]
def samples(k):
    m = json.load(open(W + k + ".mesh.json")); v = np.array(m["v"]); f = np.array(m["f"]); a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]; pts = [v]
    for s, t in ((1/3, 1/3), (0.5, 0.25), (0.25, 0.5), (0.25, 0.25), (0.6, 0.2), (0.2, 0.6), (0.2, 0.2)): pts.append(a + (b - a) * s + (c - a) * t)
    return np.unique(np.round(np.concatenate(pts), 2), axis=0)
def tris(k):
    m = json.load(open(W + k + ".mesh.json")); v = np.array(m["v"]); f = np.array(m["f"]); return np.stack([v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]], 1)
H2 = {f.split("INT_")[-1][:-4]: read_stl(f) for f in glob.glob("/workspace/grobie/cad/rev00-internals/parts/INT_*.stl")}
COAT = read_stl("/workspace/grobie/cad/current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-ENV_003_COAT_TORSO.stl")
parts = [k for k in F["parts"] if "SPC-001_stock" not in k] + ["FIT-SPC-001_at-LOWER-L", "FIT-SPC-001_at-LOWER-R"]
rep = {"criteria": {"h2_min_mm": 2.0, "coat_wall_margin_mm": 3.0, "sweep_min_mm": 3.0}}; tor = H2["torso_link"]; cache = {}
def intrusion(P):
    worst = -1e9
    for p in P[::3]:
        z = round(p[2] / 2) * 2
        if z not in cache: cache[z] = slice_z(tor, z + 0.01).reshape(-1, 2)
        s = cache[z]
        if not len(s): continue
        m = (np.abs(s[:, 1] - p[1]) < 2.0) & (s[:, 0] < 0)
        if m.any(): worst = max(worst, p[0] - s[m, 0].min())
    return round(float(worst), 2)
for k in parts:
    P = samples(k); r = {"n_points": len(P)}; worst = []
    for nm, tri in H2.items(): worst.append((nm, float(mindist(P, tri).min())))
    worst.sort(key=lambda x: x[1]); r["h2_nearest"] = [[a, round(b, 2)] for a, b in worst[:3]]
    ins = inside(P, COAT); d = mindist(P, COAT); sd = np.where(ins, d, -d) - 3.0
    bands = {}
    for z0 in np.arange(np.floor(P[:, 2].min() / 10) * 10, P[:, 2].max() + 0.01, 10):
        m = (P[:, 2] >= z0) & (P[:, 2] < z0 + 10)
        if m.any(): bands["%d-%d" % (z0, z0 + 10)] = round(float(sd[m].min()), 2)
    r["coat_wall_margin_by_band_mm"] = bands; r["coat_wall_margin_min_mm"] = round(float(sd.min()), 2); r["points_outside_coat_env"] = int((~ins).sum())
    if any(s in k for s in ("BMP", "SPN", "SPC")): r["torso_back_intrusion_mm (neg = clear)"] = intrusion(P)
    if "SPC-001_at" in k:  # bearing part: touches the H2 boss by design; pass = no intrusion beyond 0.2 mm (faced to the gap at fit-up)
        r["note"] = "bearing spacer: contact with the H2 boss is intended"; r["pass"] = bool(sd.min() >= 3.0 and r["torso_back_intrusion_mm (neg = clear)"] <= 0.2)
    else: r["pass"] = bool(worst[0][1] >= 2.0 and sd.min() >= 3.0 and r.get("torso_back_intrusion_mm (neg = clear)", -1) < 0)
    rep[k] = r; print(k, r["h2_nearest"][0], r["coat_wall_margin_min_mm"], r["pass"], flush=True)
# 4 bumper gaps
def ray(o, d, tri):
    e1 = tri[:, 1] - tri[:, 0]; e2 = tri[:, 2] - tri[:, 0]; pv = np.cross(d, e2); det = (e1 * pv).sum(1); ok = np.abs(det) > 1e-9; inv = 1 / np.where(ok, det, 1)
    tv = o - tri[:, 0]; uu = (tv * pv).sum(1) * inv; qv = np.cross(tv, e1); vv = (qv * d).sum(1) * inv; t = (e2 * qv).sum(1) * inv
    h = ok & (uu >= 0) & (vv >= 0) & (uu + vv <= 1) & (t > 0); return float(t[h].min()) if h.any() else None
LO, n, u = np.array(fr["LO"]), np.array(fr["n"]), np.array(fr["u"]); C0 = fr["C0"]; Pl = lambda a, b, c: LO + u * a + np.array([0, 0, 1.0]) * b + n * (c + C0)
bp = {}
for nm, (a, b, c) in {"BPR-A (plate, v+36)": (fr["BPR_A"][0], fr["BPR_A"][1], 0.0), "BPR-B (rail, Z 1350)": (0.0, fr["Z_BPR_B"] - LO[2], fr["T"] + fr["G"])}.items():
    gs = [ray(Pl(a + da, b + db, c), -n, tor) for da in (-6, 0, 6) for db in (-6, 0, 6)]
    bp[nm] = {"gap_to_torso_mm_centre": round(gs[4], 1) if gs[4] else None, "gap_range_over_dia12_pad": [round(min(g for g in gs if g), 1), round(max(g for g in gs if g), 1)] if any(gs) else None}
rep["bumper_gaps_L (R = mirror)"] = bp; print(bp, flush=True)
# 5 shoulder sweep
J = json.load(open("/workspace/grobie/cad/rev00-internals/work/Admiral-Sir-Grobie-Internals-rev00-report.json"))["joints"]
v1 = lambda nm: np.unique(np.round(H2[nm].reshape(-1, 3), 0), axis=0)
def rot(axis, ang):
    a = np.array(axis, float); a /= np.linalg.norm(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K
FT = {k: tris(k) for k in parts}; FB = {k: (t.reshape(-1, 3).min(0) - 15, t.reshape(-1, 3).max(0) + 15) for k, t in FT.items()}
tcache = {}
def in_torso(X):
    res = np.zeros(len(X), bool); zs = np.round(X[:, 2] / 2) * 2
    for z in np.unique(zs):
        if z not in tcache: tcache[z] = slice_z(tor, z + 0.01)
        sg = tcache[z]
        if not len(sg): continue
        idx = np.where(zs == z)[0]; q = X[idx, :2]; x1, y1, x2, y2 = sg[:, 0, 0], sg[:, 0, 1], sg[:, 1, 0], sg[:, 1, 1]
        cr = ((y1[None] > q[:, 1:2]) != (y2[None] > q[:, 1:2])) & (q[:, 0:1] < x1[None] + (q[:, 1:2] - y1[None]) * (x2 - x1)[None] / (y2 - y1 + 1e-12)[None]); res[idx] = cr.sum(1) % 2 == 1
    return res
sw = {}
for sd_, sg in (("L", "left"), ("R", "right")):
    pj, rj = J[sg + "_shoulder_pitch_joint"], J[sg + "_shoulder_roll_joint"]; cp = np.array(pj["centre_mm"]); cr_ = np.array(rj["centre_mm"])
    PLK = v1(sg + "_shoulder_pitch_link"); CH = np.concatenate([v1(sg + "_shoulder_roll_link"), v1(sg + "_shoulder_yaw_link"), v1(sg + "_elbow_link")])
    rows = []
    for pa in np.radians(np.arange(np.degrees(float(pj["limits_rad"][0])), np.degrees(float(pj["limits_rad"][1])) + 0.1, 5)):
        Rp = rot(pj["axis"], pa)
        for ra in np.linspace(float(rj["limits_rad"][0]), float(rj["limits_rad"][1]), 7):
            X = np.concatenate([PLK, (CH - cr_) @ rot(rj["axis"], ra).T + cr_]); X = (X - cp) @ Rp.T + cp
            best = (999.0, None)
            for k, (lo, hi) in FB.items():
                m = np.all((X > lo) & (X < hi), 1)
                if m.any():
                    d = float(mindist(X[m], FT[k]).min())
                    if d < best[0]: best = (d, k)
            if best[0] < 15:
                selfc = int(in_torso(X).sum()); rows.append([round(float(np.degrees(pa))), round(float(np.degrees(ra))), round(best[0], 2), best[1], selfc])
    real = [r for r in rows if r[4] == 0]; sw[sd_] = {"poses_within_15mm": len(rows), "min_dist_all_poses": min([r[2] for r in rows], default=999),
        "min_dist_poses_without_arm_torso_self_collision": min([r[2] for r in real], default=999), "worst_real_poses [pitch, roll, mm, part, arm pts in torso]": sorted(real, key=lambda r: r[2])[:6],
        "worst_self_colliding_poses": sorted([r for r in rows if r[4] > 0], key=lambda r: r[2])[:4]}
    print(sd_, sw[sd_]["min_dist_all_poses"], sw[sd_]["min_dist_poses_without_arm_torso_self_collision"], flush=True)
rep["shoulder_sweep"] = sw
# 6 lug gaps: ring outer edge -> coat inner (radial), at each lug hole; rail back face -> coat inner at lug Z
lugs = np.array(F["lug_holes_xy"]); ro = np.array(F["ring_outer_xy"]); g = []
for x, y in lugs:
    th = np.arctan2(y, x); dvec = np.array([np.cos(th), np.sin(th), 0.0]); o = np.array([x, y, fr["Z_RING_TOP"] + 2.0])
    k = np.argmin(np.linalg.norm(ro - [x, y], axis=1)); edge = float(np.linalg.norm(ro[k] - [x, y]))
    t = ray(o, dvec, COAT); g.append({"hole_xy": [x, y], "hole_to_ring_edge_mm": round(edge, 1), "hole_to_coat_inner_radial_mm": round(t - 3.0, 1) if t else None, "ring_edge_to_coat_inner_mm": round(t - 3.0 - edge, 1) if t else None})
rail_g = []
for z in fr["lug_z"]:
    o = Pl(0, z - LO[2], fr["T"] + fr["G"] + fr["RAIL_T"]); t = ray(o, n, COAT); rail_g.append({"z": z, "rail_back_to_coat_inner_mm": round(t - 3.0, 1) if t else None})
rep["lug_gaps"] = {"ring": g, "rail_L": rail_g}; print(rep["lug_gaps"], flush=True)
rep["ALL_PASS"] = bool(all(rep[k]["pass"] for k in parts) and all(sw[s]["min_dist_poses_without_arm_torso_self_collision"] >= 3.0 for s in sw))
json.dump(rep, open(OUT + "verify_rev06.json", "w"), indent=1); print("ALL_PASS", rep["ALL_PASS"])
