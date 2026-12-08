# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0.txt).
# (The older dual-licence note below is kept unchanged; for this repository the code is GPL-3.0-only.)
# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06d - BOM sheet Rev F + register Rev E (paper only).
# BOM: reads ../BOM-rev06d.csv (Dec 6, Amendment C rows; kept unchanged) and writes rev06d/BOM-rev06d-package.csv with the four Rev 06d drawing items updated
# (P1, P6, P7b, P8, S3 status/drawing refs; P6a/P6b added as OPTION rows, qty TBD). Machined rows M1..M8 and hardware rows are copied unchanged.
# Register: same generator as ../make_register_gro_ms_reg.py (Rev D), exec'd from its source with output paths and section C rows replaced. Section A unchanged.
import csv, sys, json, textwrap
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop"); sys.path.insert(0, "/workspace/grobie/cad/rev06-shop/rev06d/scripts")
import ms_common6; from ms_common6 import *; from r6d_common import S6, R
rows = list(csv.reader(open(S6 + "BOM-rev06d.csv", newline=""))); hdr, body = rows[0], rows[1:]
assert hdr == ["item", "part_no", "description", "qty", "material_spec", "process", "drawing", "files", "release_status", "pricing"]
ix = {r[0]: i for i, r in enumerate(body)}
def upd(item, **kw):
    r = body[ix[item]]
    for k, v in kw.items(): r[hdr.index(k)] = v
OPT = "OPTIONS DRAWN (Rev 06d) - PROPRIETOR'S CALL PENDING"
upd("P1", drawing="GRO-MS-102 A (options)", files="rev06d/cad/SHL-003-rev06d-OPTION-*.stl (option study)",
    release_status=OPT + ": 16 panels in tiers P-A or P-B x front seam F1/F2, all fit a 350 bed; armhole not cut (AH-1/AH-2 candidates); glass badge cut-out in panel T4-FL (Q-P1..P6)")
upd("P6", drawing="GRO-MS-103 A (options)", release_status=OPT + ": sleeve split shoulder/elbow, trouser split knee (E2); carried by clamp bands P6a (Q-B3, Q-B4)")
upd("P7b", drawing="GRO-MS-101 A (options)", files="rev06d/cad/SHL-012-rev06d-OPTION-*.stl (option study)",
    release_status=OPT + ": fixed cowl A1 one piece (204 x 201 x 80, fits 350 bed) / A2 L-R / A3 front-back, lower edge butt Z 1560 or lap Z 1540; collar seat and moving shoulder cap B open (Q-C1..C5)")
upd("P8", drawing="GRO-MS-104 A (space claim)", files="rev06d/cad/CORE-001-rev06d-DEFERRED-space-claim-envelope.stl",
    release_status="DEFERRED - not built in build 1 (decision A2a); space claim 114 x 160 x 190 mm drawn, mount options M-a/M-b/M-c listed (Q-K1, Q-K2)")
upd("S3", drawing="GRO-MS-104 A (space claim)")
new = [["P6a", "CB-UA/FA/TH/SH-L/R", "Clamp bands on the H2 links (upper arm, forearm, thigh, shin), L + R; sleeve / trouser shells bolt on with M3 inserts + ISO 7380 M3x8 (standard mount)", "TBD (8)",
        "ASA FDM or MJF PA12, 4.0 wall (proposal, Q-B1)", "print", "GRO-MS-103 A (options)", "rev06d/cad/CB-*-L-rev06d-OPTION-band-liner2.stl", OPT + ": style C1 clamshell 2x M4 + nyloc or C2 hinge (Q-B2); joint sweep not run", "TO BE PRICED BY THE PURSER (no price entered)"],
       ["P6b", "CB-*-TPU", "TPU liner inside each clamp band, 2.0 or 3.0 mm (Q-B1)", "TBD (8)", "TPU", "print", "GRO-MS-103 A (options)", "rev06d/cad/CB-*-L-rev06d-OPTION-TPU-liner2.stl", OPT, "TO BE PRICED BY THE PURSER (no price entered)"]]
pos = ix["P6"] + 1; body = body[:pos] + new + body[pos:]
open(R + "BOM-rev06d-package.csv.license", "w").write("SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later\nCopyright: Intense Finance. Admiral Sir Grobie open-source build plans (Shop Rev 06d package BOM).\n")
with open(R + "BOM-rev06d-package.csv", "w", newline="") as f: w = csv.writer(f); w.writerow(hdr); [w.writerow(r) for r in body]
# ---- BOM sheet Rev F (same layout as GRO-MS-BOM Rev E) ----
ms_common6.STATUS = "STATUS: machined rows M1-M8 RELEASED and unchanged (Rev 06c). Rows P1, P6, P6a, P6b, P7b, P8, S3: Rev 06d option study, Proprietor's call pending."
fig, ax = sheet(594.0, 420.0); Wd = 594.0
T(ax, 15, 404, "ADMIRAL SIR GROBIE - BILL OF MATERIALS, SHOP REV 06d (GRO-MS-BOM Rev F). Body decisions per ENGINEERING-DECISIONS-rev00 + Amendments A, B and C.", fontsize=9.5, fontweight="bold")
T(ax, 15, 397, "Dec 7, 2026 (CST). Machined frame unchanged (1.36 kg calc., seven part numbers RELEASED in Rev 06c). Rev F prints the Amendment C rows (BOM-rev06d.csv, Dec 6) and the Rev 06d drawing items. CSV: cad/rev06-shop/rev06d/BOM-rev06d-package.csv. No price entered.", fontsize=5.6)
cols = [("ITEM", 15, 4), ("PART NO.", 28, 26), ("DESCRIPTION", 82, 58), ("QTY", 198, 4), ("MATERIAL / SPEC", 208, 40), ("PROCESS", 292, 16), ("DWG", 326, 12), ("RELEASE STATUS", 352, 58)]
y = 388
for nm, x, _ in cols: T(ax, x, y, nm, fontsize=5.4, fontweight="bold")
ax.plot([15, 579], [y - 2.5, y - 2.5], color="k", lw=0.5); y -= 6.5
FS = 3.3; ST = 2.2
for r in body:
    vals = [r[0], r[1], r[2], str(r[3]), r[4], r[5], r[6], r[8]]; wr = [textwrap.wrap(v, max(4, int(c[2] * 1.5))) or [""] for v, c in zip(vals, cols)]; n = max(len(t) for t in wr)
    for (nm, x, _), t in zip(cols, wr):
        j = " ".join(t); col = "#005a00" if "RELEASED" in j or ("PRINT-READY" in j and "NOT" not in j) else ("#a00000" if any(k in j for k in ("OPEN", "HOLD", "CANCELLED", "WITHDRAWN", "NOT ", "OPTIONS DRAWN", "DEFERRED")) else "k")
        T(ax, x, y, "\n".join(t), fontsize=FS, va="top", color=col)
    y -= n * ST + 0.45; ax.plot([15, 579], [y + 0.55, y + 0.55], color="#cccccc", lw=0.2)
title(ax, Wd, "BOM-rev06d-package", "Bill of materials", "see lines", "-", "1 Grobie", "-", "1.36 kg frame (unchanged)", "GRO-MS-BOM", rev="F", scale="n/a")
for t_ in ax.texts:
    if "DATE Dec 5, 2026 (CST)" in t_.get_text(): t_.set_text(t_.get_text().replace("DATE Dec 5, 2026 (CST)", "DATE Dec 7, 2026 (CST)"))
for e in ("pdf", "png", "svg"): fig.savefig(R + "drawings/GRO-MS-BOM-revF-bill-of-materials." + e, dpi=160 if e == "png" else None)
import matplotlib.pyplot as plt; plt.close(fig); print("bom F ok, last y", round(y, 1), "(title block top is y 96)")
# ---- Register Rev E ----
src = open(S6 + "make_register_gro_ms_reg.py").read()
Cnew = '''C = [("SHL-003-LUG B", "Coat lugs on the ring (12)", "print", "slot covers hole-to-coat 13.2-17.7", "PRINT-READY"),
     ("SHL-003-LUG-RAIL", "Rail standoff lugs (4): FIT PART", "print", "gap varies about +-2 mm over the foot; install order written", "FIT PART - HOLD UNTIL COAT CUT"),
     ("SHL-014-BPR-B rev06a", "Rail bumper pads L/R", "print", "winding repaired, volume +16,040 mm3; face 2.0 to H2 torso (edge min 1.07, neoprene takes it up); fit part", "PRINT-READY"),
     ("SHL-010/011", "Ankle boots L/R, Z 0-104", "print", "4 mm gap to hem Z 108", "PRINT-READY"),
     ("COL-001 B", "Collar trimmed Z >= 1640", "print", "12.8 to torso; 4.3+ to head inside soft limits pitch +1..+48, yaw +-55", "PRINT-READY, WITH H2 SOFT LIMITS"),
     ("STR", "Collar stars 2, cuff stars 2", "SLA", "manifold STL", "PRINT-READY"),
     ("T5 badge (was LOG)", "Yin-yang as gold-rimmed glass badge, upper-left chest (Amend. C3)", "GRO-MS-102 A", "cut-out rim dia 95 in panel T4-FL; >= 16.5 to the nearest seam", "OPEN (badge + mount design)"),
     ("SHL-012", "Yoke cowl over H2 torso top", "GRO-MS-101 A", "options A1/A2/A3 x butt/lap; 2.9 to torso, 12.3 to head (full H2 limits); collar seat + shoulder cap open", "OPTIONS DRAWN - CALL PENDING"),
     ("SHL-003 panels", "Coat panel split (16 panels)", "GRO-MS-102 A", "P-A / P-B x F1 / F2, all panels fit a 350 bed; armhole not cut (AH-1 / AH-2 candidates)", "OPTIONS DRAWN - CALL PENDING"),
     ("SHL-004/005/008/009 + CB-*", "Sleeves/trousers + clamp bands", "GRO-MS-103 A", "4 stations, link sections measured; zero-pose clearance only, joint sweep not run", "OPTIONS DRAWN - CALL PENDING"),
     ("LNS/DSP/MNT, HND/FNG/ARM/JNT", "Lens + display, PC shells, TPU covers (Amend. C2; silicone skins withdrawn)", "-", "-", "OPEN"),
     ("CORE-001", "Core panel (hidden by closed front)", "GRO-MS-104 A", "space claim 114 x 160 x 190; free depth 43-74", "DEFERRED (A2a)")]'''
a = src.index("C = [(\"SHL-003-LUG B\""); b = src.index("Dn = [")
src = src[:a] + Cnew + "\n" + src[b:]
rep = [('STEM = "GRO-MS-REG-revD-shop-release-register"', 'STEM = "GRO-MS-REG-revE-shop-release-register"'),
       ('V = json.load(open(D + "work/verify_rev06a.json"))', 'V = json.load(open("/workspace/grobie/cad/rev06-shop/rev06d/work/verify_rev06a-rerun-rev06d.json"))'),
       ('open(D + "drawings/" + STEM + ".csv.license", "w")', 'open("/workspace/grobie/cad/rev06-shop/rev06d/drawings/" + STEM + ".csv.license", "w")'),
       ('with open(D + "drawings/" + STEM + ".csv", "w", newline="")', 'with open("/workspace/grobie/cad/rev06-shop/rev06d/drawings/" + STEM + ".csv", "w", newline="")'),
       ('fig.savefig(D + "drawings/" + STEM + "." + e', 'fig.savefig("/workspace/grobie/cad/rev06-shop/rev06d/drawings/" + STEM + "." + e'),
       ("(Shop Rev 06a).", "(Shop Rev 06d)."),
       ("GRO-MS-REG Rev D - SHOP-RELEASE REGISTER - ADMIRAL SIR GROBIE (Shop Rev 06c)", "GRO-MS-REG Rev E - SHOP-RELEASE REGISTER - ADMIRAL SIR GROBIE (Shop Rev 06d)"),
       ('"Dec 5, 2026 (CST). Decisions: cad/ENGINEERING-DECISIONS-rev00.md (+ Amendments A and B). Checks: cad/rev06-shop/work/verify_rev06a.json (ALL_PASS = %s)',
        '"Dec 7, 2026 (CST). Decisions: cad/ENGINEERING-DECISIONS-rev00.md (+ Amendments A, B and C). Checks: verify_rev06a.py re-run -> rev06d/work/verify_rev06a-rerun-rev06d.json (ALL_PASS = %s)'),
       ('"H2 holes: FINAL DRILL AT FIT-UP FROM TEMPLATE. Section C: 5 of 11 print-ready, 1 FIT PART on hold, 4 OPEN, 1 DEFERRED."',
        '"H2 holes: FINAL DRILL AT FIT-UP FROM TEMPLATE. Section A unchanged from Rev D. Section C: 5 of 12 print-ready, 1 FIT PART on hold, 3 OPTIONS DRAWN (Rev 06d, call pending), 2 OPEN, 1 DEFERRED."'),
       ('"GRO-MS-REG (formerly CNC Draft 09). Dec 5, 2026 CST.",\n            "GRO-MS-REG", "D"', '"GRO-MS-REG (formerly CNC Draft 09). Dec 7, 2026 CST.",\n            "GRO-MS-REG", "E"'),
       ('replace("Dec 4, 2026", "Dec 5, 2026")', 'replace("Dec 4, 2026", "Dec 7, 2026")')]
for o, n in rep:
    assert o in src, o[:60]; src = src.replace(o, n)
exec(compile(src, "make_register_rev06d", "exec"), {"__name__": "__main__"})
