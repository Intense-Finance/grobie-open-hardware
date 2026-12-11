# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie - STL print QA (Shop Rev 06a).
# Checks per STL: weld, edge manifold (every undirected edge in exactly 2 faces), WINDING (every directed edge appears once and its reverse once),
# SIGNED VOLUME > 0 (outward normals), degenerate triangles, stored-normal agreement. The old nonmanifold-edge check alone missed inverted/mixed winding.
# usage: python3 stl_qa.py [--repair OUT_DIR] file.stl ...        (repair: BFS re-orient, flip all if volume < 0, rewrite with the same 80-byte header)
import sys, struct, json, os, numpy as np
def read(path):
    b = open(path, "rb").read(); n = struct.unpack("<I", b[80:84])[0]
    if 84 + 50 * n != len(b): raise ValueError("not binary STL: " + path)
    d = np.frombuffer(b[84:], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]), count=n)
    return b[:80], d["n"].astype(float), d["v"].astype(float).reshape(-1, 3, 3)
def weld(tri, tol=1e-3):
    p = np.round(tri.reshape(-1, 3) / tol).astype(np.int64); u, inv = np.unique(p, axis=0, return_inverse=True); return u * tol, inv.reshape(-1, 3)
def signed_volume(tri): return float(np.einsum("ij,ij->i", tri[:, 0], np.cross(tri[:, 1], tri[:, 2])).sum() / 6.0)
def analyse(tri, normals=None):
    _, f = weld(tri); keep = (f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2]); deg = int((~keep).sum()); f = f[keep]
    de = np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]); key = de[:, 0].astype(np.int64) * (f.max() + 1) + de[:, 1]
    uk, cnt = np.unique(key, return_counts=True); dup_dir = int((cnt > 1).sum())      # same directed edge used twice = inconsistent winding
    und = np.sort(de, 1); _, c2 = np.unique(und, axis=0, return_counts=True); nonman = int((c2 != 2).sum())
    rk = de[:, 1].astype(np.int64) * (f.max() + 1) + de[:, 0]; unmatched = int((~np.isin(key, rk)).sum())
    vol = signed_volume(tri); ok_n = None
    if normals is not None:
        g = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); g /= (np.linalg.norm(g, axis=1)[:, None] + 1e-12); ok_n = float(((g * normals).sum(1) > 0).mean())
    return {"triangles": int(len(tri)), "degenerate": deg, "nonmanifold_edges": nonman, "winding_conflicts": dup_dir, "unmatched_directed_edges": unmatched,
            "signed_volume_mm3": round(vol, 1), "stored_normals_agree_frac": None if ok_n is None else round(ok_n, 4),
            "PASS": bool(deg == 0 and nonman == 0 and dup_dir == 0 and unmatched == 0 and vol > 0)}
def repair(tri):
    v, f = weld(tri); f = f.copy(); n = len(f); edges = {}
    for i, t in enumerate(f):
        for a, b in ((0, 1), (1, 2), (2, 0)): edges.setdefault(tuple(sorted((t[a], t[b]))), []).append(i)
    seen = np.zeros(n, bool); out = f.copy()
    for s in range(n):
        if seen[s]: continue
        seen[s] = True; st = [s]
        while st:
            i = st.pop(); t = out[i]
            for a, b in ((0, 1), (1, 2), (2, 0)):
                for j in edges[tuple(sorted((t[a], t[b])))]:
                    if j == i or seen[j]: continue
                    u = out[j]; same = any((u[c], u[(c + 1) % 3]) == (t[a], t[b]) for c in range(3))   # neighbour uses the same directed edge -> flip it
                    if same: out[j] = u[[0, 2, 1]]
                    seen[j] = True; st.append(j)
    tri2 = v[out]
    if signed_volume(tri2) < 0: tri2 = tri2[:, ::-1]
    return tri2
def write(path, hdr, tri):
    g = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); g /= (np.linalg.norm(g, axis=1)[:, None] + 1e-12)
    with open(path, "wb") as fh:
        fh.write(hdr); fh.write(struct.pack("<I", len(tri)))
        for a, t in zip(g, tri): fh.write(struct.pack("<12fH", *a, *t[0], *t[1], *t[2], 0))
if __name__ == "__main__":
    a = sys.argv[1:]; rep = None
    if a and a[0] == "--repair": rep = a[1]; a = a[2:]; os.makedirs(rep, exist_ok=True)
    res = {}
    for p in a:
        h, nm, tri = read(p); r = analyse(tri, nm); res[os.path.basename(p)] = r
        if rep:
            t2 = repair(tri); r["after_repair"] = analyse(t2); write(os.path.join(rep, os.path.basename(p)), h, t2)
        print(os.path.basename(p), json.dumps(r))
    json.dump(res, open("/var/tmp/grobie-cad/rev06a/stl_qa_last.json", "w"), indent=1)
