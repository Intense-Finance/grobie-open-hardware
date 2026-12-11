# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Rail coat-lug standoff gap over the full 20 x 30 mm foot (Shop Rev 06a).
# Gap = distance from the rail back face to the coat INNER face (ENV_003 offset in by the 3.0 mm wall), ray along +n, on a 5 x 7 grid over the lug foot at Z 1300 / Z 1400.
# The Rev 06 B check measured the centre point only (19.6 / 29.6); Audi measured the spread. run: python3 lug_gap_rev06a.py -> lug_gap_rev06a.json
import sys, json, numpy as np
sys.path.insert(0, "/workspace/grobie/cad/current-figure/sections"); from stl_io import read_stl
F = json.load(open("/workspace/grobie/cad/rev06-shop/work/frame_rev06.json")); fr = F["frame"]
COAT = read_stl("/workspace/grobie/cad/current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-ENV_003_COAT_TORSO.stl")
def ray(o, d, tri):
    e1 = tri[:, 1] - tri[:, 0]; e2 = tri[:, 2] - tri[:, 0]; pv = np.cross(d, e2); det = (e1 * pv).sum(1); ok = np.abs(det) > 1e-9; inv = 1 / np.where(ok, det, 1)
    tv = o - tri[:, 0]; uu = (tv * pv).sum(1) * inv; qv = np.cross(tv, e1); vv = (qv * d).sum(1) * inv; t = (e2 * qv).sum(1) * inv
    h = ok & (uu >= 0) & (vv >= 0) & (uu + vv <= 1) & (t > 0); return float(t[h].min()) if h.any() else None
LO, n, u = np.array(fr["LO"]), np.array(fr["n"]), np.array(fr["u"]); w = np.array([0, 0, 1.0]); out = {}
for z in fr["lug_z"]:
    g = []
    for a in np.linspace(-10, 10, 5):          # across the rail width (u), lug foot 20 wide
        for b in np.linspace(-15, 15, 7):      # along Z, lug foot 30 tall
            o = LO + u * a + w * (z - LO[2] + b) + n * (fr["T"] + fr["G"] + fr["RAIL_T"] + fr["C0"]); t = ray(o, n, COAT); g.append(None if t is None else t - 3.0)
    g = [x for x in g if x is not None]; c = g[len(g) // 2]
    out["Z%d" % z] = {"gap_min": round(min(g), 1), "gap_max": round(max(g), 1), "gap_centre": round(c, 1), "min_minus_centre": round(min(g) - c, 1), "max_minus_centre": round(max(g) - c, 1),
                      "standoff_thickness_printed": round(c - 0.5, 1), "bond_line_range_mm [gap - standoff]": [round(min(g) - (c - 0.5), 1), round(max(g) - (c - 0.5), 1)], "n": len(g)}
json.dump(out, open("/workspace/grobie/cad/rev06-shop/work/lug_gap_rev06a.json", "w"), indent=1); print(json.dumps(out, indent=1))
