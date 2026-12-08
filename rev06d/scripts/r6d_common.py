# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0.txt).
# (The older dual-licence note below is kept unchanged; for this repository the code is GPL-3.0-only.)
# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06d - shared helpers (mesh IO, booleans, STL with SPDX header).
import json, struct, numpy as np, trimesh, manifold3d as mf
CAD = "/workspace/grobie/cad/"; S6 = CAD + "rev06-shop/"; R = S6 + "rev06d/"
INT = CAD + "rev00-internals/parts/INT_"; FIG = CAD + "current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-"
J = json.load(open(CAD + "rev00-internals/work/Admiral-Sir-Grobie-Internals-rev00-report.json"))["joints"]
LIC = b"SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later Intense Finance Grobie Rev06d"
def load(p): return trimesh.load(p, force="mesh")
def to_mf(m): return mf.Manifold(mf.Mesh(vert_properties=np.asarray(m.vertices, np.float32), tri_verts=np.asarray(m.faces, np.uint32)))
def from_mf(M, min_vol=500.0, simplify=0.02):
    """manifold -> trimesh; drops slivers (components under min_vol mm3) and merges near-coincident vertices (simplify tol, mm)"""
    comps = [c for c in M.decompose() if c.volume() >= min_vol] if min_vol else [M]
    if not comps: return trimesh.Trimesh()
    M = mf.Manifold.batch_boolean(comps, mf.OpType.Add) if len(comps) > 1 else comps[0]
    if simplify: M = M.simplify(simplify)
    g = M.to_mesh(); return trimesh.Trimesh(np.asarray(g.vert_properties)[:, :3], np.asarray(g.tri_verts), process=True)
def hull_mf(pts):
    h = trimesh.convex.convex_hull(np.asarray(pts)); return to_mf(h)
def save_stl(m, path, name=""):
    """binary STL, 80-byte header carries the SPDX id (qa/stl_qa checks b'SPDX' in the header)"""
    m = m.copy(); m.vertices = np.round(m.vertices, 3); m.merge_vertices(); m.update_faces(m.nondegenerate_faces(height=1e-6)); m.remove_unreferenced_vertices(); m.fix_normals()
    tri = m.triangles.astype(np.float32); n = m.face_normals.astype(np.float32)
    hdr = (LIC + b" " + name.encode()[:80])[:80].ljust(80, b" ")
    with open(path, "wb") as f:
        f.write(hdr); f.write(struct.pack("<I", len(tri)))
        rec = np.zeros(len(tri), dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")])); rec["n"] = n; rec["v"] = tri.reshape(-1, 9); f.write(rec.tobytes())
def rot(axis, ang):
    a = np.array(axis, float); a /= np.linalg.norm(a); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K
def box(lo, hi):
    lo, hi = np.array(lo, float), np.array(hi, float); return mf.Manifold.cube((hi - lo).tolist()).translate(lo.tolist())
def fits_bed(ext, bed=(350.0, 350.0, 350.0)):
    """axis-aligned check in the 6 axis permutations (conservative: no tilted nesting)"""
    import itertools
    return any(all(e <= b for e, b in zip(p, bed)) for p in itertools.permutations(ext))
