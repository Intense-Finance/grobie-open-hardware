# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0.txt).
# (The older dual-licence note below is kept unchanged; for this repository the code is GPL-3.0-only.)
# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06d - CORE-001 core panel, DEFERRED (A2a): space-claim ENVELOPE only.
# Envelope = the free volume at the centre chest between the H2 torso_link front (+3.0 clearance) and the coat inner wall (ENV_003 offset 3.0 wall + 3.0 clearance),
# Z 1250..1440, Y -80..+80. It is where a core panel + glass window WIN-001 could sit in an open-front variant. Not built in build 1 (BOM qty 0). No mount is chosen.
import sys, json, numpy as np, trimesh, manifold3d as mf
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop/rev06d/scripts"); from r6d_common import *
from scipy.spatial import ConvexHull
E = load(FIG + "ENV_003_COAT_TORSO.stl"); E.merge_vertices(); E.fix_normals(); IN6 = trimesh.Trimesh(E.vertices - 6.0 * E.vertex_normals, E.faces, process=False)
TT = load(INT + "torso_link.stl"); V = TT.vertices[(TT.vertices[:, 2] > 1230) & (TT.vertices[:, 2] < 1460)]
d = np.random.default_rng(0).normal(size=(200, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
TG = hull_mf((V[ConvexHull(V).vertices][:, None, :] + 3.0 * d[None]).reshape(-1, 3))
BOX = box((0, -80, 1250), (200, 80, 1440))
ENV = (to_mf(IN6) ^ BOX) - TG; m = from_mf(ENV)
save_stl(m, R + "cad/CORE-001-rev06d-DEFERRED-space-claim-envelope.stl", "CORE-001 deferred space claim")
# depth map: free depth (X) at Y, Z
dep = {}
for z in (1260, 1300, 1340, 1380, 1420):
    row = {}
    for y in (-60, -30, 0, 30, 60):
        o = m.ray.intersects_location([[400, y, z]], [[-1, 0, 0]])[0]
        row[str(y)] = round(float(o[:, 0].max() - o[:, 0].min()), 1) if len(o) >= 2 else None
    dep[str(z)] = row
res = dict(envelope_bounds=m.bounds.round(1).tolist(), envelope_volume_cm3=round(m.volume / 1000, 1), free_depth_X_mm_by_Z_then_Y=dep,
           clearances_built_in=dict(to_H2_torso_mm=3.0, to_coat_inner_wall_mm=3.0, coat_wall_mm=3.0), status="DEFERRED (A2a), qty 0, not built in build 1")
json.dump(res, open(R + "work/core001_envelope_rev06d.json", "w"), indent=1); print(json.dumps(res))
