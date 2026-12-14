# SPDX-License-Identifier: GPL-3.0-only
# (Intense Finance). Admiral Sir Grobie Shop Rev 06 - print-ready parts (STEP where solid-modelled + STL).
# FreeCAD 1.1 headless. Lug Rev B (radial slot resolves the 3.3-7.7 mm ring-edge-to-coat gap), BPR-B rail bumper pad (shaped to the H2 back), boots STL,
# collar/cuff stars (flexible SLA), logo STL copies. Every STL header carries the SPDX id.
import FreeCAD as App, Part, Mesh, MeshPart, json, math, struct, numpy as np, sys
sys.path.insert(0, "/workspace/grobie/cad/current-figure/sections"); from stl_io import read_stl
V = App.Vector; O = "/workspace/grobie/cad/rev06-shop/print-parts/"; R = {}
# REUSE-IgnoreStart
HDR = b"SPDX-License-Identifier: CERN-OHL-W-2.0\nLicensor: Intense Finance (Sir Grobie)"[:80].ljust(80, b" ")   # id on its own line
# REUSE-IgnoreEnd
def stl_write(path, tri):
    tri = np.asarray(tri, float).reshape(-1, 3, 3); n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); n /= (np.linalg.norm(n, axis=1)[:, None] + 1e-12)
    with open(path, "wb") as f:
        f.write(HDR); f.write(struct.pack("<I", len(tri)))
        for a, t in zip(n, tri): f.write(struct.pack("<12fH", *a, *t[0], *t[1], *t[2], 0))
def shape_tris(s, tol=0.05):
    v, f = s.tessellate(tol); v = np.array([[p.x, p.y, p.z] for p in v]); return v[np.array(f)]
def manifold(tri):
    v = np.round(tri.reshape(-1, 3), 3); u, inv = np.unique(v, axis=0, return_inverse=True); inv = inv.reshape(-1, 3)
    e = np.sort(np.concatenate([inv[:, [0, 1]], inv[:, [1, 2]], inv[:, [2, 0]]]), 1); _, c = np.unique(e, axis=0, return_counts=True); return int((c != 2).sum())
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop/qa"); import stl_qa
def out(name, tri, info):
    tri = stl_qa.repair(np.asarray(tri, float).reshape(-1, 3, 3))   # Rev 06a: consistent outward winding (signed volume > 0)
    stl_write(O + name + ".stl", tri); info.update(stl=name + ".stl", triangles=len(tri), nonmanifold_edges=manifold(np.asarray(tri))); R[name] = info
# 1 boots (Rev 02 trimmed Z 104), ankle boot decided
for nm in ("SHL_010_BOOT_L", "SHL_011_BOOT_R"):
    s = Part.read("/workspace/grobie/cad/rev05-shop/print-parts/%s-rev02-trimmed-Z104.step" % nm)
    out("%s-rev02-trimmed-Z104" % nm, shape_tris(s), {"valid": s.isValid(), "volume_mm3": round(s.Volume), "bbox_z": [round(s.BoundBox.ZMin, 1), round(s.BoundBox.ZMax, 1)], "material": "ASA, 3.0 wall, gloss black", "status": "PRINT-READY"})
# 2 lug Rev B: wall (bonded to coat inner) + foot with radial slot; hole centre 12.5..18.5 from the wall outer face (measured 13.2..17.7)
FOOT_L, W_, FT, WT, WH = 27.0, 20.0, 4.0, 4.0, 30.0
foot = Part.makeBox(FOOT_L, W_, FT); wall = Part.makeBox(WT, W_, WH); lug = foot.fuse(wall).removeSplitter()
slot = Part.makeCylinder(2.75, FT + 2, V(12.5, W_ / 2, -1)).fuse(Part.makeCylinder(2.75, FT + 2, V(18.5, W_ / 2, -1))).fuse(Part.makeBox(6.0, 5.5, FT + 2, V(12.5, W_ / 2 - 2.75, -1)))
lug = lug.cut(slot); lug = lug.makeFillet(1.0, [e for e in lug.Edges if abs(e.Length - W_) < 1e-3 and abs(e.Vertexes[0].Point.x - WT) < 1e-3 and abs(e.Vertexes[0].Point.z - FT) < 1e-3]) if True else lug
lug.exportStep(O + "SHL-003-LUG-revB.step")
out("SHL-003-LUG-revB", shape_tris(lug), {"valid": lug.isValid(), "volume_mm3": round(lug.Volume), "qty": 12, "material": "ASA", "status": "PRINT-READY",
    "note": "foot 27x20x4, slot 5.5 x 11.5 (hole centre 12.5-18.5 from wall face; measured ring 13.2-17.7, rail see verify); wall 4x20x30 bonded to coat inner at fit-up (Plexus MA300)"})
# 3 BPR-B rail bumper pad, shaped from the H2 torso back (L; R = mirror); printed ASA, faces 2.5 mm short of the shell for a 2 mm neoprene pad + shim
F = json.load(open("/workspace/grobie/cad/rev06-shop/work/frame_rev06.json")); fr = F["frame"]
LO, n, u = np.array(fr["LO"]), np.array(fr["n"]), np.array(fr["u"]); C0 = fr["C0"]; w = np.array([0, 0, 1.0])
tor = read_stl("/workspace/grobie/cad/rev00-internals/parts/INT_torso_link.stl")
def ray(o, d):
    e1 = tor[:, 1] - tor[:, 0]; e2 = tor[:, 2] - tor[:, 0]; pv = np.cross(d, e2); det = (e1 * pv).sum(1); ok = np.abs(det) > 1e-9; inv = 1 / np.where(ok, det, 1)
    tv = o - tor[:, 0]; uu = (tv * pv).sum(1) * inv; qv = np.cross(tv, e1); vv = (qv * d).sum(1) * inv; t = (e2 * qv).sum(1) * inv
    h = ok & (uu >= 0) & (vv >= 0) & (uu + vv <= 1) & (t > 0); return float(t[h].min()) if h.any() else np.nan
c_face = fr["T"] + fr["G"]; vb = fr["Z_BPR_B"] - LO[2]; us = np.linspace(-12, 12, 13); vs = np.linspace(vb - 12, vb + 12, 13)
Hh = np.array([[ray(LO + u * a + w * b + n * (c_face + C0), -n) - 2.5 for b in vs] for a in us])   # block height from rail front face
loc = lambda a, b, h: LO + u * a + w * b + n * (c_face + C0 - h)
tris = []
for i in range(len(us) - 1):
    for j in range(len(vs) - 1):
        q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
        T_ = [loc(us[a], vs[b], Hh[a, b]) for a, b in q]; B_ = [loc(us[a], vs[b], 0.0) for a, b in q]
        tris += [[T_[0], T_[2], T_[1]], [T_[0], T_[3], T_[2]], [B_[0], B_[1], B_[2]], [B_[0], B_[2], B_[3]]]
edge = [(i, 0) for i in range(len(us))] + [(len(us) - 1, j) for j in range(1, len(vs))] + [(i, len(vs) - 1) for i in range(len(us) - 2, -1, -1)] + [(0, j) for j in range(len(vs) - 2, 0, -1)]
for (a0, b0), (a1, b1) in zip(edge, edge[1:] + edge[:1]):
    t0, t1, s0, s1 = loc(us[a0], vs[b0], Hh[a0, b0]), loc(us[a1], vs[b1], Hh[a1, b1]), loc(us[a0], vs[b0], 0), loc(us[a1], vs[b1], 0); tris += [[s0, s1, t1], [s0, t1, t0]]
tris = np.array(tris); mir = tris * np.array([1, -1, 1]); mir = mir[:, ::-1]
out("SHL-014-BPR-B-L-rail-bumper-pad-rev06a", tris, {"qty": 1, "material": "ASA, M6 brass heat-set insert (Ø8 x 12) in the rail face, 2 mm neoprene contact pad + shim at fit-up",
    "height_range_mm": [round(float(np.nanmin(Hh)), 1), round(float(np.nanmax(Hh)), 1)], "footprint": "24 x 24 on the rail front face at Z %.0f" % fr["Z_BPR_B"], "status": "PRINT-READY (fit-up shim)", "note": "insert hole drilled after print: Ø8.0 x 12 at the footprint centre"})
out("SHL-014-BPR-B-R-rail-bumper-pad-rev06a", mir, dict(R["SHL-014-BPR-B-L-rail-bumper-pad-rev06a"], note="mirror of L"))
# 4 stars: collar stars (2, from DET_STR_stars), cuff stars (2, new clean 5-point star, outer R 18 / inner R 7.2 / 1.5 thick), flexible SLA
S = "/workspace/grobie/cad/current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-"
cs = read_stl(S + "DET_STR_stars.stl"); out("STR-collar-stars-x2", cs, {"qty": 2, "material": "SLA flexible 80A resin + flexible metallic gold paint", "status": "PRINT-READY"})
pts = [V(math.cos(math.pi / 2 + k * math.pi / 5) * (18.0 if k % 2 == 0 else 7.2), math.sin(math.pi / 2 + k * math.pi / 5) * (18.0 if k % 2 == 0 else 7.2), 0) for k in range(10)]
star = Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(V(0, 0, 1.5)); star.exportStep(O + "STR-cuff-star.step")
out("STR-cuff-star", shape_tris(star), {"qty": 2, "valid": star.isValid(), "size_mm": "dia 36 tip-to-tip x 1.5", "material": "SLA flexible 80A resin + flexible metallic gold paint (conforms to the sleeve)", "status": "PRINT-READY",
    "placement": "outer cuff, L and R, centred as cad/current-figure DET6_STR_cuff_star_side_L (R = mirror, decided)"})
for nm in ("DET_LOG_yinyang_ring", "DET_LOG_yinyang_dark", "DET_LOG_yinyang_light"):
    t = read_stl(S + nm + ".stl"); out("LOG-" + nm.split("_", 2)[2], t, {"qty": 1, "material": "SLA tough resin, painted (gold ring, dark/light halves)", "status": "PRINT-READY" if manifold(t) == 0 else "CHECK"})
json.dump(R, open(O + "print_parts_rev06.json", "w"), indent=1); print("PRINT OK", {k: (v["nonmanifold_edges"], v["status"]) for k, v in R.items()})
