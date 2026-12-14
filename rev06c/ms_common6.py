# SPDX-License-Identifier: GPL-3.0-only
# (Intense Finance). Helpers for Admiral Sir Grobie machine-shop sheets (Shop Rev 06a, sheets Rev C).
import sys; sys.path.insert(0, "/workspace/grobie/drawings")
from cnc_common import sheet, T, dim_h, dim_v, IN
import numpy as np
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch
STATUS = "STATUS: 7 machined part numbers RELEASED (Audi: Rev 06a 10:21 AM CST Dec 5, 2026; Rev 06b confirm pass). Register GRO-MS-REG Rev D (Shop Rev 06c). ISO 2768-mK u.o.s."
# REUSE-IgnoreStart
LIC_ID = "SPDX-License-Identifier: CERN-OHL-W-2.0"          # the SPDX id is printed / written on its own line (REUSE parses one id per line)
# REUSE-IgnoreEnd
LIC_NOTE = "Licensor: Intense Finance. Admiral Sir Grobie open-source build plans."
def lic_note(ax, x, y): T(ax, x, y + 2.0, LIC_ID, fontsize=4.3, color="#444"); T(ax, x, y, LIC_NOTE, fontsize=4.3, color="#444")
GEN = ["GENERAL NOTES (unless otherwise specified)",
       "1. Dimensions in mm. Third-angle projection. Model CSYS: +X forward, +Y wearer's LEFT, +Z up; L = wearer's left = +Y.",
       "2. General tolerances ISO 2768-mK. Tapped holes ISO 6H. Clearance holes dia 5.5 / 6.6 = ISO 273 medium, +0.2/0. Engagement >= 1.5 d on every structural joint (BPR-A adjustable bumper exempt, see calc 9).",
       "3. Break all edges 0.2-0.5 x 45 deg. Deburr all holes. Surface Ra 3.2 um max on machined faces.",
       "4. Finish: clear anodize MIL-A-8625 Type II Class 1, 8-12 um, AFTER FIT-UP DRILLING. Shop ships parts bare + deburred; re-chase threads after anodize.",
       "5. Allowance: saw blanks 1.0 mm min per face over finished size (blank = next whole mm >= finished + 2.0); on stock plate/bar thickness the stock oversize is the allowance. Program ONLY from the shop DXF.",
       "6. Mark part no. + rev with 3 mm vibro-etch or ink on a non-functional face. Remove all sharp burrs; no tool marks deeper than 0.05.",
       "7. 'FINAL DRILL AT FIT-UP FROM TEMPLATE' holes are NOT made by the shop and are NOT in the shop DXF (see *-REFERENCE-DO-NOT-CUT.dxf)."]
import textwrap as _tw
GEN = [GEN[0]] + [ln for t in GEN[1:] for ln in (_tw.wrap(t, 108, subsequent_indent='    ') or [t])]
def title(ax, W, pn, name, mat, stock, qty, finish, mass, dwg, rev="C", scale="1:1", sheetno="1 of 1", extra=None):
    x, y, w, h = W - 10 - 250, 10, 250, 86
    ax.add_patch(Rectangle((x, y), w, h, fc="white", ec="k", lw=0.8, zorder=15))
    rows = [("PART NO.", pn), ("NAME", name), ("MATERIAL", mat), ("STOCK", stock), ("QTY / GROBIE", qty), ("FINISH", finish), ("MASS (calc.)", mass)]
    yy = y + h - 7
    T(ax, x + 3, yy, "ADMIRAL SIR GROBIE - MACHINE-SHOP DRAWING", fontsize=8.2, fontweight="bold", va="center"); yy -= 9
    for k, v in rows:
        T(ax, x + 3, yy, k, fontsize=5.2, va="center", color="#333"); T(ax, x + 40, yy, v, fontsize=5.6, va="center", fontweight="bold" if k in ("PART NO.", "QTY / GROBIE") else "normal"); yy -= 7.2
    ax.plot([x, x + w], [y + 15, y + 15], color="k", lw=0.4, zorder=16)
    T(ax, x + 3, y + 10, "DWG %s   REV %s   SCALE %s   SHEET %s   DATE Dec 5, 2026 (CST)   UNITS mm" % (dwg, rev, scale, sheetno), fontsize=5.2, va="center")
    T(ax, x + 3, y + 4, STATUS, fontsize=5.0, va="center", fontweight="bold", color="#8a5a00")
    lic_note(ax, x, y + h + 2.5)
    return x
def notes(ax, x, y, lines, fs=5.2, step=None):
    step = step or fs * 1.28
    for i, t in enumerate(lines):
        T(ax, x, y - i * step, t, fontsize=fs + (0.8 if i == 0 else 0), fontweight="bold" if i == 0 else "normal", va="top")
    return y - len(lines) * step
def hole(ax, x, y, d, fit=False, lw=0.4):
    ax.add_patch(Circle((x, y), d / 2, fc="none", ec="#b00000" if fit else "k", lw=lw, ls=(0, (3, 1.5)) if fit else "-", zorder=8))
    for dx, dy in ((1, 0), (0, 1)): ax.plot([x - dx * (d / 2 + 2), x + dx * (d / 2 + 2)], [y - dy * (d / 2 + 2), y + dy * (d / 2 + 2)], color="#555", lw=0.18, ls=(0, (4, 1, 1, 1)), zorder=7)
def leader(ax, x, y, tx, ty, s, fs=5.2, color="k"):
    ax.annotate("", xy=(x, y), xytext=(tx, ty), arrowprops=dict(arrowstyle="-|>", lw=0.3, color=color, mutation_scale=5, shrinkA=0, shrinkB=0), zorder=9)
    T(ax, tx + (1 if tx >= x else -1), ty, s, fontsize=fs, va="center", ha="left" if tx >= x else "right", color=color)
def write_dxf(path, polylines, circles, layers=None, texts=()):
    L = ["999", LIC_ID, "999", LIC_NOTE, "999", "Admiral Sir Grobie Shop Rev 06 shop DXF: every entity is to be cut. Units mm.", "0", "SECTION", "2", "HEADER", "9", "$INSUNITS", "70", "4", "0", "ENDSEC", "0", "SECTION", "2", "ENTITIES"]
    for i, pl in enumerate(polylines):
        lay = layers[i] if layers else "PROFILE"
        L += ["0", "POLYLINE", "8", lay, "66", "1", "70", "1"]
        for x, y in pl: L += ["0", "VERTEX", "8", lay, "10", "%.4f" % x, "20", "%.4f" % y, "30", "0.0"]
        L += ["0", "SEQEND", "8", lay]
    for x, y, d, lay in circles: L += ["0", "CIRCLE", "8", lay, "10", "%.4f" % x, "20", "%.4f" % y, "30", "0.0", "40", "%.4f" % (d / 2)]
    for x, y, h, s in texts: L += ["0", "TEXT", "8", "NOTES", "10", "%.3f" % x, "20", "%.3f" % y, "30", "0.0", "40", "%.2f" % h, "1", s]
    L += ["0", "ENDSEC", "0", "EOF"]; open(path, "w").write("\n".join(L) + "\n")
def rrect(x0, y0, w, h, r, n=8):
    pts = []
    for cx, cy, a0 in ((x0 + w - r, y0 + r, -90), (x0 + w - r, y0 + h - r, 0), (x0 + r, y0 + h - r, 90), (x0 + r, y0 + r, 180)):
        for t in np.linspace(a0, a0 + 90, n): pts.append((cx + r * np.cos(np.radians(t)), cy + r * np.sin(np.radians(t))))
    return pts
