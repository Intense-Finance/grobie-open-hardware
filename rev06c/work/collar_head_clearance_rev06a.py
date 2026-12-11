# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie - COL-001 collar vs moving head, pitch x yaw clearance (Shop Rev 06a).
# Run:  blender -b --python collar_head_clearance_rev06a.py -- <collar.stl> <out.json> [pitch_step] [yaw_step] [pitch_csv] [yaw_csv]
# MODEL: moving set = smooth head skin HEAD5ALT_SKN_001 (chosen head; the mesh IS the outer surface, no extra skin offset) + HEAD5_EAR_rims (unsigned). Collar fixed to the torso (model frame).
# KINEMATICS (H2 URDF, rev00-internals report, scale 1.026): head_pitch axis +Y through (-0.12, y, 1624.88); head_yaw axis +Z through (-0.12, 0, 1761.85) is a CHILD of pitch,
#   so a head point p moves as  p' = Rp( Ry(p - yc) + yc - pc ) + pc.  Positive pitch = nose DOWN (x -> z' = -x sin).  Limits: pitch -30..+48 deg, yaw +-100 deg.
# METHOD: exact point-to-triangle distance both ways (collar samples -> head BVH in the head frame; head vertices -> collar BVH). Signed: a collar sample inside the head
#   (normal test) or a head vertex inside the collar solid counts as NEGATIVE clearance. Collar sampled <= 1.5 mm. Pose grid pitch x yaw; min over all of both directions.
import sys, json, struct, math, numpy as np, mathutils
from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index("--") + 1:]; COLLAR, OUT = a[0], a[1]; PS = float(a[2]) if len(a) > 2 else 6.0; YS = float(a[3]) if len(a) > 3 else 10.0
P = "/workspace/grobie/cad/current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-"
def rd(path):
    b = open(path, "rb").read(); n = struct.unpack("<I", b[80:84])[0]
    return np.frombuffer(b[84:], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]), count=n)["v"].astype(float).reshape(-1, 3, 3)
skin = rd(P + "HEAD5ALT_SKN_001_HEAD_rev05_smooth__ALT_smooth_NOT_DECIDED.stl"); ears = rd(P + "HEAD5_EAR_rims.stl")   # skin = closed solid (signed test); ear mesh is NOT clean -> unsigned distance only
col = rd(COLLAR)
def bvh(tri):
    v = tri.reshape(-1, 3); return BVHTree.FromPolygons([mathutils.Vector(p) for p in v], [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(len(tri))]), v
bh, hv = bvh(skin); be, ev = bvh(ears); bc, cv = bvh(col)
ev = ev[::4]   # every 4th ear vertex (dense enough, ~0.5 mm)
def sample(tri, h):   # points on every triangle, spacing <= h
    out = [tri.reshape(-1, 3)]
    for t in tri:
        e = max(np.linalg.norm(t[1] - t[0]), np.linalg.norm(t[2] - t[1]), np.linalg.norm(t[0] - t[2]))
        k = int(e / h)
        for i in range(1, k):
            for j in range(0, k - i):
                out.append((t[0] + (t[1] - t[0]) * i / k + (t[2] - t[0]) * j / k)[None])
    return np.concatenate(out)
cs = sample(col, 3.0); print("collar samples", len(cs))

DIRS = [mathutils.Vector(v).normalized() for v in ((0.31, 0.52, 0.79), (-0.63, 0.21, -0.74), (0.12, -0.91, 0.40))]
def inside(bv, p):          # ray-parity test on a CLOSED solid, majority vote of 3 directions (normal-sign tests are unreliable near sharp rim edges)
    votes = 0
    for dv in DIRS:
        o = mathutils.Vector(p); n = 0
        while True:
            h = bv.ray_cast(o, dv)
            if h[0] is None: break
            n += 1; o = h[0] + dv * 1e-3
            if n > 50: break
        votes += n % 2
    return votes >= 2
def sgn(bv, p, loc, dd): return -dd if (dd < 8.0 and inside(bv, p)) else dd
hp = np.array([0, 0, 0.0]); pc = np.array([-0.12, 0.0, 1624.88]); yc = np.array([-0.12, 0.0, 1761.85])
def Ry(t): c, s = math.cos(t), math.sin(t); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])
def Rp(t): c, s = math.cos(t), math.sin(t); return np.array([[c, 0, s], [0, 1.0, 0], [-s, 0, c]])      # rotation about +Y: x -> z' = -x s (nose down for +t)
def fwd(p, pitch, yaw): return (Rp(pitch) @ (Ry(yaw) @ (p - yc).T + (yc - pc)[:, None])).T + pc
def inv(p, pitch, yaw): return (Ry(-yaw) @ (Rp(-pitch) @ (p - pc).T - (yc - pc)[:, None])).T + yc
# prefilter head vertices that can ever be near the collar (bbox of collar +-40 over all poses is large, so test per pose below)
cmin, cmax = cv.min(0) - 40, cv.max(0) + 40
def clearance(pitch, yaw):
    d = 1e9; where = None
    q = inv(cs, pitch, yaw)                       # collar samples in the head frame
    for p, s in zip(q, cs):
        r = bh.find_nearest(mathutils.Vector(p), 40.0)
        if r[0] is not None:
            dd = float(np.linalg.norm(p - np.array(r[0]))); dd = sgn(bh, p, r[0], dd)
            if dd < d: d = dd; where = ("collar->skin", [round(float(x), 1) for x in s])
        r = be.find_nearest(mathutils.Vector(p), 40.0)
        if r[0] is not None:
            dd = float(np.linalg.norm(p - np.array(r[0])))
            if dd < d: d = dd; where = ("collar->ear", [round(float(x), 1) for x in s])
    for nm_, pts in (("skin", hv), ("ear", ev)):
        hf = fwd(pts, pitch, yaw); m = ((hf > cmin) & (hf < cmax)).all(1)
        for p in hf[m]:
            r = bc.find_nearest(mathutils.Vector(p), 40.0)
            if r[0] is None: continue
            dd = float(np.linalg.norm(p - np.array(r[0]))); dd = sgn(bc, p, r[0], dd)
            if dd < d: d = dd; where = (nm_ + "->collar", [round(float(x), 1) for x in p])
    return d, where
pitches = [x for x in np.arange(-30, 48.001, PS)]; yaws = [x for x in np.arange(-100, 100.001, YS)]
if len(a) > 4: pitches = [float(x) for x in a[4].split(",")]       # optional explicit lists: ... pitch_csv yaw_csv
if len(a) > 5: yaws = [float(x) for x in a[5].split(",")]
tab = {}; wh = {}
for pt in pitches:
    row = {}
    for yw in yaws:
        d, w = clearance(math.radians(pt), math.radians(yw)); row["%g" % yw] = round(d, 1); wh["%g/%g" % (pt, yw)] = w
    tab["%g" % pt] = row; print("pitch", pt, min(row.values()), flush=True)
json.dump({"collar": COLLAR.split("/")[-1], "model": "head skin smooth + ear rims; mesh = outer surface; pitch about +Y (nose down +), yaw child of pitch", "pitch_step": PS, "yaw_step": YS,
           "clearance_mm[pitch_deg][yaw_deg]": tab, "closest_point_model_xyz[pitch/yaw]": wh}, open(OUT, "w"), indent=1)
