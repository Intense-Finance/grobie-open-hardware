# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0.txt).
# (The older dual-licence note below is kept unchanged; for this repository the code is GPL-3.0-only.)
# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Rev 06d scratch check plots (not a deliverable).
import sys, numpy as np, trimesh, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop/rev06d/scripts"); from r6d_common import *
from matplotlib.collections import PolyCollection
def proj(ax, m, i, j, fc, ec="none", a=0.5, z=1):
    t = m.triangles[:, :, [i, j]]; ax.add_collection(PolyCollection(t, facecolors=fc, edgecolors=ec, alpha=a, zorder=z, linewidths=0.1))
items = [(load(INT + "torso_link.stl"), "0.6"), (load(INT + "left_shoulder_pitch_link.stl"), "0.4"), (load(INT + "left_shoulder_roll_link.stl"), "0.4"), (load(INT + "head_pitch_link.stl"), "0.3"),
         (load(S6 + "print-parts/COL-001-revB-trimmed-Z1640.stl"), "navy"), (load(FIG + "DET_EPA_epaulette_boards_straps.stl"), "gold")]
cow = load(sys.argv[1]); out = sys.argv[2]
fig, axs = plt.subplots(1, 3, figsize=(24, 8))
for ax, (i, j, t) in zip(axs, ((1, 2, "front (Y-Z)"), (0, 2, "side (X-Z)"), (1, 0, "top (Y-X)"))):
    for m, c in items: proj(ax, m, i, j, c, a=0.35)
    proj(ax, cow, i, j, "tab:red", a=0.25, z=3)
    ax.autoscale(); ax.set_aspect("equal"); ax.grid(True); ax.set_title(t)
plt.tight_layout(); plt.savefig(out, dpi=55)
