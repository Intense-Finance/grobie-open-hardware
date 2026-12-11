# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). H2 shoulder_pitch_link protrusion beyond the outer envelope (Shop Rev 06a).
# The decision-log figure B5 "71.4 mm" came from Rev 04 (rev04-shop/architecture_protrusion_rev04.py): max distance of shoulder_pitch_link zero-pose vertices OUTSIDE the PROVISIONAL Rev 01
# shells. It is a keep-out/relief figure at ZERO pose, not a sweep result. Here it is recomputed against the CURRENT envelopes ENV_003 (coat torso) + ENV_004/005 (arms) + ENV_002 (neck),
# exact point-to-triangle distance, vertices thinned 2 mm. run: python3 shoulder_protrusion_rev06a.py -> shoulder_protrusion_rev06a.json
import sys, json, numpy as np
sys.path.insert(0, "/workspace/grobie/cad/current-figure/sections")
exec(open("/workspace/grobie/cad/rev05-shop/verify_rev05.py").read().split("H2 = {")[0])
P = "/workspace/grobie/cad/current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-"
ENV = {"ENV_003_COAT_TORSO": read_stl(P + "ENV_003_COAT_TORSO.stl"), "ENV_004_ARM_L": read_stl(P + "ENV_004_ARM_L.stl"), "ENV_005_ARM_R": read_stl(P + "ENV_005_ARM_R.stl"), "ENV_002_NECK": read_stl(P + "ENV_002_NECK.stl")}
out = {}
for sd in ("left", "right"):
    v = read_stl("/workspace/grobie/cad/rev00-internals/parts/INT_%s_shoulder_pitch_link.stl" % sd).reshape(-1, 3); k = np.round(v / 2).astype(np.int64); _, i = np.unique(k, axis=0, return_index=True); X = v[i]
    ins = np.zeros(len(X), bool); dmin = np.full(len(X), np.inf)
    for nm, t in ENV.items():
        ins |= inside(X, t); dmin = np.minimum(dmin, mindist(X, t))
    prot = np.where(ins, 0.0, dmin); j = int(np.argmax(prot))
    out[sd] = {"vertices": len(X), "outside_pct": round(100 * float((~ins).mean()), 1), "max_protrusion_mm": round(float(prot.max()), 1), "at_xyz": [round(float(c), 1) for c in X[j]],
               "z_range_outside": [round(float(X[~ins, 2].min()), 1), round(float(X[~ins, 2].max()), 1)] if (~ins).any() else None}
    print(sd, out[sd], flush=True)
out["note"] = "Rev 04 figure 71.4 mm (L) / 71.3 mm (R) vs provisional shells; recomputed here vs current envelopes. Keep-out relief = protrusion + 8 mm packing + 3 mm wall (Rev 04 method)."
json.dump(out, open("/workspace/grobie/cad/rev06-shop/work/shoulder_protrusion_rev06a.json", "w"), indent=1)
