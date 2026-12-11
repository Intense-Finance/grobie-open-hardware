# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). FIT-SPN-001 bidirectional clearance to H2 torso (Shop Rev 06b).
# The 15.7 mm register figure was rail samples -> torso triangles only. Torso vertices/midpoints -> rail triangles give 14.16 L / 14.18 R (Audi 14.1). Adopted 14.2 mm.
import sys, json, glob, os, numpy as np
sys.path.insert(0, "/workspace/grobie/cad/current-figure/sections")
exec(open("/workspace/grobie/cad/rev05-shop/verify_rev05.py").read().split("H2 = {")[0])
tor = read_stl("/workspace/grobie/cad/rev00-internals/parts/INT_torso_link.stl")
# also load other links that were in the top-3
links = {
    "torso_link": tor,
    "left_shoulder_pitch_link": read_stl("/workspace/grobie/cad/rev00-internals/parts/INT_left_shoulder_pitch_link.stl"),
    "right_shoulder_pitch_link": read_stl("/workspace/grobie/cad/rev00-internals/parts/INT_right_shoulder_pitch_link.stl"),
}
HERE = "/workspace/grobie/cad/rev06-shop/work/meshes-rev06/"
def tris(path):
    m = json.load(open(path)); v = np.array(m["v"]); f = np.array(m["f"]); return np.stack([v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]], 1)
def samples_like_verify(T):
    # same as verify_rev06 samples(): verts + a few barycentric
    v = T.reshape(-1, 3)  # not unique yet
    a, b, c = T[:, 0], T[:, 1], T[:, 2]
    pts = [T.reshape(-1, 3)]
    for s, t in ((1/3, 1/3), (0.5, 0.25), (0.25, 0.5), (0.25, 0.25), (0.6, 0.2), (0.2, 0.6), (0.2, 0.2)):
        pts.append(a + (b - a) * s + (c - a) * t)
    return np.unique(np.round(np.concatenate(pts), 2), axis=0)

# also STEP if cadquery/pythonocc available? skip, use mesh.
out = {}
for side in ("L", "R"):
    T = tris(HERE + "FIT-SPN-001_%s-position.mesh.json" % side)
    P = samples_like_verify(T)
    print(side, "rail samples", len(P), "rail tris", len(T), flush=True)
    # rail samples -> torso (verify method)
    d_rt = float(mindist(P, tor).min())
    # torso vertices -> rail tris
    hv = np.unique(tor.reshape(-1, 3), axis=0)
    lo, hi = T.reshape(-1, 3).min(0) - 30, T.reshape(-1, 3).max(0) + 30
    m = np.all((hv > lo) & (hv < hi), 1)
    print("  torso verts in bbox", int(m.sum()), "of", len(hv), flush=True)
    d_tr = float(mindist(hv[m], T).min()) if m.any() else 999.0
    # denser torso surface samples (2 mm) in a tighter box around the rail
    # use triangle midpoints + verts only first
    ts = np.unique(np.round(np.concatenate([tor.reshape(-1, 3), tor.mean(1)]), 2), axis=0)
    m2 = np.all((ts > lo) & (ts < hi), 1)
    d_tr2 = float(mindist(ts[m2], T).min()) if m2.any() else 999.0
    # face-centre of rail to torso (maybe Audi used face)
    # report where the closest points are
    dt_all = mindist(P, tor)
    i = int(np.argmin(dt_all))
    print("  rail->torso min", round(d_rt, 3), "at rail pt", P[i].round(2).tolist(), flush=True)
    dt2 = mindist(hv[m], T)
    j = int(np.argmin(dt2))
    print("  torso_verts->rail min", round(d_tr, 3), "at torso vert", hv[m][j].round(2).tolist(), flush=True)
    print("  torso mid+verts->rail min", round(d_tr2, 3), flush=True)
    out[side] = {"rail_samples_to_torso": round(d_rt, 3), "torso_verts_to_rail": round(d_tr, 3), "torso_mid_verts_to_rail": round(d_tr2, 3),
                 "at_rail_pt": P[i].round(2).tolist(), "at_torso_vert": hv[m][j].round(2).tolist()}
json.dump(out, open("/var/tmp/grobie-cad/rev06a/spn_clearance.json", "w"), indent=1)
print("done", out)
