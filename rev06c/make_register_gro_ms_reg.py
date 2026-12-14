# SPDX-License-Identifier: GPL-3.0-only
# (Intense Finance). GRO-MS-REG Rev D - shop-release register (replaces CNC Draft 09 Rev 09 numbering).
# Dec 5, 2026 (CST). Shop Rev 06. CNC Draft 09 Rev 00-09 are kept unchanged on disk.
import csv, sys, textwrap, json
sys.path.insert(0, "/workspace/grobie/drawings"); from cnc_common import *
# REUSE-IgnoreStart
LIC_ID = "SPDX-License-Identifier: CERN-OHL-W-2.0"; LIC_NOTE = "Licensor: Intense Finance. Admiral Sir Grobie open-source build plans."
# REUSE-IgnoreEnd
D = "/workspace/grobie/cad/rev06-shop/"; STEM = "GRO-MS-REG-revD-shop-release-register"; V = json.load(open(D + "work/verify_rev06a.json"))
CK = "RELEASED"
A = [("FIT-BMP-002-L/R", "H2 back-mount plate pair (supersedes FIT-BMP-001)", "GRO-MS-001 D", "2.41 to H2; coat wall margin 13.8; re-run the shoulder claim once the coat has a real armhole (Amend. B6)", CK),
     ("FIT-SPN-001", "Spine rail, qty 2", "GRO-MS-002 D", "14.2 to H2 (was 15.7, one-way samples; torso peak 14.16, Amend. B8); coat wall margin 6.1", CK),
     ("FIT-SPC-002", "Rail spacer block, qty 2", "GRO-MS-003 D", "8.4 to H2; margin 30.1", CK),
     ("FIT-SPC-001", "Fit-up spacer, qty 2+2", "GRO-MS-004 D", "bearing spacer, intrusion <= 0.2 at nominal 3.4", CK),
     ("FIT-TRS-002-F", "Ring half front", "GRO-MS-005 E", "42.7 to H2; margin 3.3", CK),
     ("FIT-TRS-002-B", "Ring half back", "GRO-MS-006 E", "43.3 to H2; margin 3.4", CK),
     ("FIT-SPL-001", "Ring splice plate, qty 2", "GRO-MS-007 D", "58.6 to H2; margin 3.7", CK),
     ("(assembly)", "Frame assembly + fit-up + fasteners", "GRO-MS-000 E", "no part-to-part overlap; hand calc SF >= 10", CK)]
Bx = [("FIT-BMP-001-L/R", "Old plate Rev A (178 long)", "GRO-MS-001 A", "coat wall -0.6..-18.7 over Z 1564-1586, top Z 1612", "HOLD/SUPERSEDED"),
      ("FIT-PEL/TRS/SHL/HIP-001", "Old adapter blanks", "CNC Draft 06", "no hole data; keep-out clashes", "CANCELLED"),
      ("FIT-HD-001", "Old head/neck yoke", "CNC Draft 06/10", "overlapped H2 torso ~40 %", "CANCELLED"),
      ("SHL-*-bbox.dxf", "Panel bounding boxes", "-", "not real outlines", "WITHDRAWN")]
C = [("SHL-003-LUG B", "Coat lugs on the ring (12)", "print", "slot covers hole-to-coat 13.2-17.7", "PRINT-READY"),
     ("SHL-003-LUG-RAIL", "Rail standoff lugs (4): FIT PART", "print", "gap varies about +-2 mm over the foot; install order written", "FIT PART - HOLD UNTIL COAT CUT"),
     ("SHL-014-BPR-B rev06a", "Rail bumper pads L/R", "print", "winding repaired, volume +16,040 mm3; face 2.0 to H2 torso (edge min 1.07, neoprene takes it up); fit part", "PRINT-READY"),
     ("SHL-010/011", "Ankle boots L/R, Z 0-104", "print", "4 mm gap to hem Z 108", "PRINT-READY"),
     ("COL-001 B", "Collar trimmed Z >= 1640", "print", "12.8 to torso; 4.3+ to head inside soft limits pitch +1..+48, yaw +-55", "PRINT-READY, WITH H2 SOFT LIMITS"),
     ("STR / LOG", "Collar stars 2, cuff stars 2, emblem", "SLA", "manifold STL", "PRINT-READY"),
     ("SHL-012", "Yoke cowl over H2 torso top", "print", "Z 1561-1659 torso above coat", "OPEN"),
     ("SHL-003 panels", "Coat panel split", "print", "-", "OPEN"),
     ("SHL-004/005/008/009", "Sleeves/trousers + clamp bands", "print", "-", "OPEN"),
     ("SKN-001/002/006/007", "Silicone skins (molds)", "cast", "-", "OPEN"),
     ("CORE-001", "Core panel (hidden by closed front)", "-", "-", "DEFERRED")]
Dn = ["NUMBER CLASHES - RESOLUTION",
      "Old CNC Draft 05/06 vs Bard Drawing 05/06, and CNC Draft 09/10/11 vs Bard Drawing 09/10/11: all old sheets stay as they are (no overwrite).",
      "They are always cited with their series prefix ('CNC Draft nn' = mine, 'Bard Drawing nn' = The Bard's). Shop sheets use only GRO-MS-xxx;",
      "this register is GRO-MS-REG (was CNC Draft 09). Nothing in the GRO-MS series reuses an old number."]
open(D + "drawings/" + STEM + ".csv.license", "w").write("SPDX-FileCopyrightText: 2026 INTENSE FINANCE, LLC. Admiral Sir Grobie open-source build plans (Shop Rev 06a).\nSPDX-License-Identifier: CC0-1.0\n")
with open(D + "drawings/" + STEM + ".csv", "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["section", "part", "description", "drawing_or_route", "check", "status"])
    for s, rr in (("A machine shop", A), ("B hold/cancelled", Bx), ("C print/cast/buy", C)):
        for r in rr: w.writerow([s] + list(r))
W, Hs = 841.0, 594.0; fig, ax = sheet(W, Hs)
T(ax, 20, 570, "GRO-MS-REG Rev D - SHOP-RELEASE REGISTER - ADMIRAL SIR GROBIE (Shop Rev 06c)", fontsize=13, fontweight="bold")
T(ax, 20, 562, "Dec 5, 2026 (CST). Decisions: cad/ENGINEERING-DECISIONS-rev00.md (+ Amendments A and B). Checks: cad/rev06-shop/work/verify_rev06a.json (ALL_PASS = %s): frame (banded coat), UNFILTERED shoulder sweep, collar x head, pads, lugs, STL integrity, blanks. Height 1,879.6 mm unchanged." % V["ALL_PASS"], fontsize=6)
cols = [("PART", 20, 110), ("DESCRIPTION", 135, 170), ("DRAWING / ROUTE", 310, 90), ("CHECK (mm)", 405, 230), ("STATUS", 640, 120)]
y = 548
for nm, x, _ in cols: T(ax, x, y, nm, fontsize=6, fontweight="bold")
y -= 9
def section(y, name, rows, colr):
    T(ax, 20, y, name, fontsize=7, fontweight="bold", color=colr); y -= 4; ax.plot([18, 818], [y, y], color="k", lw=0.5); y -= 4
    for r in rows:
        wr = [textwrap.wrap(v, max(6, int(wd / 2.2))) or [""] for (nm, x, wd), v in zip(cols, r)]; n = max(len(t) for t in wr)
        for (nm, x, wd), t in zip(cols, wr): T(ax, x, y, "\n".join(t), fontsize=5.2, va="top", color=(colr if nm == "STATUS" else "k"), fontweight=("bold" if nm in ("PART", "STATUS") else "normal"))
        y -= n * 6.3 + 2.2; ax.plot([18, 818], [y + 1.8, y + 1.8], color="#bbbbbb", lw=0.25)
    return y - 5
y = section(y, "A. MACHINE SHOP - 7 machined part numbers + the assembly sheet = 8 items", A, "#006000")
y = section(y, "B. HOLD / CANCELLED / WITHDRAWN - do not make", Bx, "#a00000")
y = section(y, "C. NOT MACHINED - print / cast / buy", C, "#a05000")
for i, t in enumerate(Dn): T(ax, 20, y - i * 6.5, t, fontsize=(6.5 if i == 0 else 5.4), fontweight=("bold" if i == 0 else "normal"))
yb = y - len(Dn) * 6.5 - 4
ax.add_patch(Rectangle((18, yb - 24), 560, 22, fc="#fff8e6", ec="#8a5a00", lw=0.8, zorder=14))
T(ax, 24, yb - 9, "RELEASED. Audi pass, Dec 5, 2026, CST: Rev 06a at 10:21 AM (no FAILs; seven machined part numbers can go); Rev 06b confirm pass (all six paper fixes PASS; seven parts unchanged).", fontsize=8, fontweight="bold", color="#8a5a00", va="center")
T(ax, 24, yb - 18, "H2 holes: FINAL DRILL AT FIT-UP FROM TEMPLATE. Section C: 5 of 11 print-ready, 1 FIT PART on hold, 4 OPEN, 1 DEFERRED.", fontsize=5.6, va="center")
title_block(ax, W - 10 - 220, 10, 220, "ADMIRAL SIR GROBIE - SHOP-RELEASE REGISTER", "GRO-MS-REG (formerly CNC Draft 09). Dec 5, 2026 CST.",
# REUSE-IgnoreStart
            "GRO-MS-REG", "D", "n/a", "1 of 1", ["SECTION A: 7 PARTS + ASSY RELEASED.", "Audi Rev 06a 10:21 AM + Rev 06b confirm.", "SPDX-License-Identifier: CERN-OHL-W-2.0"])
# REUSE-IgnoreEnd
for t_ in ax.texts:
    if "Dec 4, 2026" in t_.get_text(): t_.set_text(t_.get_text().replace("Dec 4, 2026", "Dec 5, 2026"))
    if t_.get_text().startswith("SPDX:") and "Licensor" in t_.get_text():   # the shared cnc_common.title_block note: print the SPDX id on its own line
        _x, _y = t_.get_position(); t_.set_text(LIC_NOTE); T(ax, _x, _y + 2.0, LIC_ID, fontsize=4.4, color="#444444")
for e in ("png", "svg", "pdf"): fig.savefig(D + "drawings/" + STEM + "." + e, dpi=200 if e == "png" else None)
print("reg ok", y, yb)
