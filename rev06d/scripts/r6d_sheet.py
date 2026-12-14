# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0-only.txt).
# Admiral Sir Grobie Shop Rev 06d - sheet helpers for the option-study sheets GRO-MS-101..104.
import sys, numpy as np
sys.path.insert(0, "/workspace/grobie/drawings"); from cnc_common import sheet, T, dim_h, dim_v
from matplotlib.collections import PolyCollection
from matplotlib.patches import Rectangle, Circle, Polygon
import matplotlib.pyplot as plt
# REUSE-IgnoreStart
LIC_ID = "SPDX-License-Identifier: CERN-OHL-W-2.0"          # the SPDX id is printed on its own line (REUSE parses one id per line)
# REUSE-IgnoreEnd
LIC_NOTE = "Licensor: Intense Finance. Admiral Sir Grobie open-source build plans."
def lic_note(ax, x, y): T(ax, x, y + 2.0, LIC_ID, fontsize=4.3, color="#444"); T(ax, x, y, LIC_NOTE, fontsize=4.3, color="#444")
STATUS = "OPTION STUDY - NOT FOR MANUFACTURE. Choice is the Proprietor's (see QUESTIONS). Machine-shop release = Rev 06c, unchanged."
def title06d(ax, W, pn, name, mat, qty, dwg, rev="A", scale="as shown", date="Dec 7, 2026 (CST)", extra=None):
    x, y, w, h = W - 10 - 250, 10, 250, 64
    ax.add_patch(Rectangle((x, y), w, h, fc="white", ec="k", lw=0.8, zorder=15))
    yy = y + h - 7; T(ax, x + 3, yy, "ADMIRAL SIR GROBIE - SHOP REV 06d DESIGN SHEET", fontsize=8.2, fontweight="bold", va="center"); yy -= 9
    for k, v in (("PART NO.", pn), ("NAME", name), ("MATERIAL", mat), ("QTY / GROBIE", qty)):
        T(ax, x + 3, yy, k, fontsize=5.2, va="center", color="#333"); T(ax, x + 40, yy, v, fontsize=5.6, va="center", fontweight="bold" if k == "PART NO." else "normal"); yy -= 7.2
    ax.plot([x, x + w], [y + 15, y + 15], color="k", lw=0.4, zorder=16)
    T(ax, x + 3, y + 10, "DWG %s   REV %s   SCALE %s   SHEET 1 of 1   DATE %s   UNITS mm" % (dwg, rev, scale, date), fontsize=5.0, va="center")
    T(ax, x + 3, y + 4, STATUS, fontsize=4.6, va="center", fontweight="bold", color="#a00000")
    lic_note(ax, x, y + h + 2.5)
    return x
def notes(ax, x, y, lines, fs=5.0, step=None, color="k"):
    step = step or fs * 1.3
    for i, t in enumerate(lines):
        T(ax, x, y - i * step, t, fontsize=fs + (0.8 if i == 0 else 0), fontweight="bold" if i == 0 else "normal", va="top", color=color)
    return y - len(lines) * step
def boxed(ax, x, y, w, lines, fs=4.8, ec="#8a5a00", fc="#fff8e6", color="k"):
    step = fs * 1.32; h = len(lines) * step + 4
    ax.add_patch(Rectangle((x - 2, y - h + 2), w, h, fc=fc, ec=ec, lw=0.6, zorder=1))
    notes(ax, x, y, lines, fs=fs, step=step, color=color); return y - h
def mview(ax, m, i, j, ox, oy, sc, u0, v0, fc, a=0.4, z=3, si=1.0, sj=1.0, ec="none", lw=0.05):
    """project mesh triangles onto model axes (i, j); model (u0, v0) -> sheet (ox, oy); sc = sheet mm per model mm; si/sj flip"""
    t = m.triangles[:, :, [i, j]].copy(); t[:, :, 0] = ox + sc * si * (t[:, :, 0] - u0); t[:, :, 1] = oy + sc * sj * (t[:, :, 1] - v0)
    ax.add_collection(PolyCollection(t, facecolors=fc, edgecolors=ec, alpha=a, zorder=z, linewidths=lw))
def mp(ox, oy, sc, u0, v0, si=1.0, sj=1.0):
    return lambda u, v: (ox + sc * si * (np.asarray(u) - u0), oy + sc * sj * (np.asarray(v) - v0))
def table(ax, x, y, cols, rows, fs=4.4, step=None, hdr_fs=None, color_fn=None):
    step = step or fs * 1.45
    for nm, dx in cols: T(ax, x + dx, y, nm, fontsize=hdr_fs or fs + 0.3, fontweight="bold", va="top")
    y -= step * 1.2; ax.plot([x, min(x + cols[-1][1] + 40, 408)], [y + step * 0.35, y + step * 0.35], color="k", lw=0.35)
    for r in rows:
        for (nm, dx), v in zip(cols, r): T(ax, x + dx, y, str(v), fontsize=fs, va="top", color=(color_fn(r, nm) if color_fn else "k"))
        y -= step
    return y
def save(fig, path_stem):
    for e in ("pdf", "png", "svg"): fig.savefig(path_stem + "." + e, dpi=200 if e == "png" else None)
    plt.close(fig)
