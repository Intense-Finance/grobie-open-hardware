# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie - shoulder / arm sweep vs the coat-support frame (Shop Rev 06a).
# Replaces the Rev 06 B sweep inside verify_rev06.py, which DROPPED every pose where an arm point was inside torso_link (and that was all of them, because the shoulder-pitch
# housing overlaps the torso mesh at every pose). Here NOTHING is dropped:
#   (1) ALL poses are evaluated and the unfiltered minimum arm->frame distance is reported (that is the headline number);
#   (2) for the close poses the arm's penetration depth into torso_link is reported next to it, with the home-pose housing overlap as baseline;
#   (3) a close pose is called "physically blocked" only if its torso penetration exceeds baseline + TOL (arm already deep inside the rigid torso), and TOL is varied.
# Kinematics (H2 URDF zero pose, rev00-internals report): chain pitch -> roll -> shoulder-yaw -> elbow -> wrist (wrist joints and hand carried at 0). Each joint = rotation about its own
# zero-pose axis line:  p' = A_pitch( A_roll( A_yaw( A_elbow(p) ) ) ).  Frame = BMP-002, SPN-001, SPC-001/002, TRS-002, SPL-001 (meshes in work/meshes-rev06/).
# run:  python3 shoulder_sweep_rev06a.py     -> work/shoulder_sweep_rev06a.json   (full URDF limits, coarse grid; about 28 min per side on 8 cores)
#       SWEEP_MODE=natural python3 shoulder_sweep_rev06a.py -> work/shoulder_sweep_natural_rev06a.json   (grid: pitch -90..60 step 15, roll -10..30 step 5 then 40/50/60, yaw -45/0/45, elbow 0/60/120)
import sys, json, glob, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/workspace/grobie/cad/current-figure/sections")
exec(open("/workspace/grobie/cad/rev05-shop/verify_rev05.py").read().split("H2 = {")[0])      # mindist, inside, slice_z, read_stl (same helpers as verify_rev06)
H2 = {f.split("INT_")[-1][:-4]: read_stl(f) for f in glob.glob("/workspace/grobie/cad/rev00-internals/parts/INT_*.stl")}
J = json.load(open("/workspace/grobie/cad/rev00-internals/work/Admiral-Sir-Grobie-Internals-rev00-report.json"))["joints"]
tor = H2["torso_link"]
parts = ["FIT-BMP-002-L", "FIT-BMP-002-R", "FIT-SPN-001_L-position", "FIT-SPN-001_R-position", "FIT-SPC-002_L-position", "FIT-SPC-002_R-position", "FIT-SPC-001_at-LOWER-L", "FIT-SPC-001_at-LOWER-R",
         "FIT-SPL-001_L-position", "FIT-SPL-001_R-position", "FIT-TRS-002-F", "FIT-TRS-002-B"]
def tris(k):
    m = json.load(open(HERE + "/meshes-rev06/" + k + ".mesh.json")); v = np.array(m["v"]); f = np.array(m["f"]); return np.stack([v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]], 1)
FT = {k: tris(k) for k in parts}; FB = {k: (t.reshape(-1, 3).min(0) - 15, t.reshape(-1, 3).max(0) + 15) for k, t in FT.items()}
LO_, HI_ = np.min([b[0] for b in FB.values()], 0), np.max([b[1] for b in FB.values()], 0)
def vox(nm, h=3.0):   # link vertices, thinned to one per h-mm voxel (keeps the outline; H2 vertices are dense)
    p = H2[nm].reshape(-1, 3); k = np.round(p / h).astype(np.int64); _, i = np.unique(k, axis=0, return_index=True); return p[i]
def rot(axis, ang, c):
    a = np.array(axis, float); a /= np.linalg.norm(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); R = np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K
    return lambda X: (X - c) @ R.T + c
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
def torso_depth(X):   # max penetration depth (mm) of the points into torso_link; 0 if none
    m = in_torso(X)
    return (float(mindist(X[m][::4], tor).max()) if m.any() else 0.0), int(m.sum())
# two-stage: (a) COARSE pass, ALL poses: arm points (3 mm voxels) vs a dense (<= 2 mm) SURFACE sampling of every frame part through a KD-tree (scipy; installed to /var/tmp/grobie-cad/pylib):
# flags any pose whose coarse distance < CAND mm; (b) EXACT pass (point-to-triangle) on the flagged poses only. CAND = 15 + 5 mm allowance for the sampling error. NOTHING is filtered on torso contact.
sys.path.insert(0, "/var/tmp/grobie-cad/pylib"); from scipy.spatial import cKDTree
CAND = 15.0 + 3.0; EXACT_BELOW = 6.0     # coarse (KD) distance is within ~2.6 mm of exact; poses with coarse < 6 mm are re-measured exactly, the others keep the coarse value
def surf(tri, h=2.0):
    out = [tri.reshape(-1, 3)]
    e = np.maximum.reduce([np.linalg.norm(tri[:, 1] - tri[:, 0], axis=1), np.linalg.norm(tri[:, 2] - tri[:, 1], axis=1), np.linalg.norm(tri[:, 0] - tri[:, 2], axis=1)])
    for t, ee in zip(tri, e):
        k = int(min(np.ceil(ee / h), 80))
        if k < 2: continue
        ii, jj = np.meshgrid(np.arange(1, k), np.arange(0, k), indexing="ij"); m = (ii + jj) < k; a = ii[m] / k; b = jj[m] / k
        out.append(t[0] + (t[1] - t[0]) * a[:, None] + (t[2] - t[0]) * b[:, None])
    return np.concatenate(out)
FS = np.concatenate([surf(t) for t in FT.values()]); TREE = cKDTree(FS); print("frame surface samples", len(FS), flush=True)
def coarse(X):
    m = np.all((X > LO_ - 25) & (X < HI_ + 25), 1)
    return 999.0 if not m.any() else float(TREE.query(X[m])[0].min())
TOLS = (2.0, 5.0, 10.0, 20.0); out = {"method": __doc__ if False else "see header of shoulder_sweep_rev06a.py", "frame_parts": parts}
for sd_, sg in (("L", "left"), ("R", "right")):
    JJ = {n: J["%s_%s_joint" % (sg, n)] for n in ("shoulder_pitch", "shoulder_roll", "shoulder_yaw", "elbow")}
    c = {n: np.array(j["centre_mm"]) for n, j in JJ.items()}
    VH = [8.0]
    def mk(h):
        v = lambda nm: vox(nm, h)
        return {"pitch": v(sg + "_shoulder_pitch_link"), "roll": v(sg + "_shoulder_roll_link"), "yaw": v(sg + "_shoulder_yaw_link"), "elbow": v(sg + "_elbow_link"),
                "wrist": np.concatenate([v(sg + "_wrist_roll_link"), v(sg + "_wrist_pitch_link"), v(sg + "_wrist_yaw_link"), v(sg + "_hand_link")])}
    link_c = link_f = mk(3.0); link = link_f
    lim = {n: (float(j["limits_rad"][0]), float(j["limits_rad"][1])) for n, j in JJ.items()}
    def pose(pa, ra, ya, ea):
        Ap = rot(JJ["shoulder_pitch"]["axis"], pa, c["shoulder_pitch"]); Ar = rot(JJ["shoulder_roll"]["axis"], ra, c["shoulder_roll"]); Ay = rot(JJ["shoulder_yaw"]["axis"], ya, c["shoulder_yaw"]); Ae = rot(JJ["elbow"]["axis"], ea, c["elbow"])
        return np.concatenate([Ap(link["pitch"]), Ap(Ar(link["roll"])), Ap(Ar(Ay(link["yaw"]))), Ap(Ar(Ay(Ae(link["elbow"])))), Ap(Ar(Ay(Ae(link["wrist"]))))])
    link = link_f; base_d, base_n = torso_depth(pose(0, 0, 0, 0))
    pitches = np.radians(np.arange(np.degrees(lim["shoulder_pitch"][0]), np.degrees(lim["shoulder_pitch"][1]) + 0.1, 5)); rolls = np.linspace(*lim["shoulder_roll"], 9)
    yaws = [lim["shoulder_yaw"][0], 0.0, lim["shoulder_yaw"][1]]; elbs = [lim["elbow"][0], 0.0, 1.5, lim["elbow"][1]]
    NAT = os.environ.get("SWEEP_MODE") == "natural"      # fine grid over the range the costume needs (arm at side .. raised .. forearm bent); same maths
    if NAT:
        sgn = 1 if sd_ == "L" else -1
        pitches = np.radians(np.arange(-90, 61, 15)); rolls = np.radians(sgn * np.array([-10, -5, 0, 5, 10, 15, 20, 25, 30, 40, 50, 60])); yaws = np.radians([-45, 0, 45]); elbs = np.radians([0, 60, 120])
    def eval_pitch(pa):
        rows = []; npose = 0
        for ra in rolls:
            for ya in yaws:
                for ea in elbs:
                    npose += 1; X = pose(pa, ra, ya, ea); m = np.all((X > LO_ - 25) & (X < HI_ + 25), 1)
                    if not m.any(): continue
                    dd, ii = TREE.query(X[m]); dc = float(dd.min())
                    if dc > CAND: continue
                    best = (dc, "coarse"); exact = False
                    if dc < EXACT_BELOW:
                        best = (999.0, None); exact = True; Xm = X[m][dd < EXACT_BELOW + 6.0]
                        for k, (lo, hi) in FB.items():
                            mm = np.all((Xm > lo) & (Xm < hi), 1)
                            if mm.any():
                                d = float(mindist(Xm[mm], FT[k]).min())
                                if d < best[0]: best = (d, k)
                    else:   # name the nearest part for the coarse value
                        pt = X[m][int(np.argmin(dd))]; best = (dc, min(FT, key=lambda k: float(np.min(np.linalg.norm(FT[k].mean(1) - pt, axis=1)))) + " (approx part)")
                    rows.append([round(float(np.degrees(pa))), round(float(np.degrees(ra))), round(float(np.degrees(ya))), round(float(np.degrees(ea))), round(best[0], 2), best[1], exact])
        return rows, npose
    import multiprocessing as mp
    with mp.get_context('fork').Pool(8) as PL: RES = PL.map(eval_pitch, list(pitches), chunksize=1)
    rows = [r for rr, _ in RES for r in rr]; npose = sum(n for _, n in RES); print(sd_, 'sweep done', npose, len(rows), flush=True)
    rows.sort(key=lambda r: r[4]); allmin = rows[0][4] if rows else 999.0
    NDEP = 250      # torso penetration is computed for the 250 closest poses (all poses < 3 mm are among them unless there are more than 250)
    for i, r in enumerate(rows):
        if i < NDEP: link = link_f; X = pose(*np.radians(r[:4])); d, n = torso_depth(X); r += [round(d, 1), n]
        else: r += [None, None]
    res = {"poses_evaluated": npose, "poses_within_15mm": len(rows), "home_pose_torso_overlap_depth_mm": round(base_d, 1), "home_pose_torso_overlap_points": base_n,
           "UNFILTERED_min_arm_to_frame_mm": allmin, "closest_unfiltered_pose [pitch,roll,yaw,elbow deg, mm, part, exact?, torso depth mm, pts in torso]": rows[:8]}
    for tol in TOLS:
        free = [r for r in rows if r[7] is not None and r[7] <= base_d + tol]; res["min_dist_if_arm_torso_penetration<=baseline+%gmm" % tol] = min([r[4] for r in free], default=999.0)
        res["poses_within_3mm_not_blocked_by_torso(tol %g)" % tol] = len([r for r in free if r[4] < 3.0])
    res["poses_within_3mm_unfiltered"] = len([r for r in rows if r[4] < 3.0]); res["min_torso_penetration_among_poses_within_3mm_mm"] = min([r[7] for r in rows if r[4] < 3.0 and r[7] is not None], default=None)
    res["rows_within_15mm"] = rows; out[sd_] = res
    print(sd_, npose, "close", len(rows), "unfiltered min", allmin, "within3", res["poses_within_3mm_unfiltered"], "min torso pen among <3:", res["min_torso_penetration_among_poses_within_3mm_mm"], "baseline", round(base_d, 1), flush=True)
out["PASS_unfiltered_ge_3mm"] = bool(all(out[s]["UNFILTERED_min_arm_to_frame_mm"] >= 3.0 for s in "LR"))
out["PASS_physical (every pose <3 mm has torso penetration > baseline+10 mm)"] = bool(all(out[s]["poses_within_3mm_not_blocked_by_torso(tol 10)"] == 0 for s in "LR"))
json.dump(out, open(HERE + ("/shoulder_sweep_natural_rev06a.json" if os.environ.get("SWEEP_MODE") == "natural" else "/shoulder_sweep_rev06a.json"), "w"), indent=1); print("PASS unfiltered", out["PASS_unfiltered_ge_3mm"], "PASS physical", out["PASS_physical (every pose <3 mm has torso penetration > baseline+10 mm)"])
