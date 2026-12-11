# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06c BOM (CSV + A3 sheet GRO-MS-BOM Rev E).
# Body decisions: cad/ENGINEERING-DECISIONS-rev00.md incl. Amendment A (Dec 5, 2026 ~7:00 AM CST, freeze lifted 6:52 AM).
import csv, json, sys, textwrap
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop"); from ms_common6 import *
D = "/workspace/grobie/cad/rev06-shop/"; PI = json.load(open(D + "work/frame_rev06.json"))["parts"]; VR = json.load(open(D + "work/verify_rev06.json"))
m = lambda k: PI[k]["mass_g_6061"]; AL = "6061-T6 aluminium"; CK = "RELEASED (Audi: Rev 06a 10:21 AM CST Dec 5, 2026, no FAILs; Rev 06b confirm pass)"
B = [
 ("M1", "FIT-BMP-002-L", "H2 back-mount plate L, 40x112x6 (lower H2 hole only)", 1, AL + ", 1/4 in plate, blank 42x114", "CNC mill", "GRO-MS-001 D", "parts/FIT-BMP-002-L.step; dxf/FIT-BMP-002-L-revD.dxf", CK + "; H2 hole drilled at fit-up"),
 ("M2", "FIT-BMP-002-R", "H2 back-mount plate R (mirror)", 1, AL + ", 1/4 in plate, blank 42x114", "CNC mill", "GRO-MS-001 D", "parts/FIT-BMP-002-R.step; dxf/FIT-BMP-002-R-revD.dxf", CK + "; H2 hole drilled at fit-up"),
 ("M3", "FIT-SPN-001", "Spine rail 30x12x280.2 (Rev B holes)", 2, AL + ", 1-1/4x1/2 in bar, blank 283 (1.4 per end)", "CNC mill", "GRO-MS-002 D", "parts/FIT-SPN-001_L-position.step; dxf/FIT-SPN-001-revD-back-face.dxf", CK),
 ("M4", "FIT-SPC-002", "Rail spacer block 30x60x8", 2, AL + ", 3/8 in plate, blank 32x62", "CNC mill", "GRO-MS-003 D", "parts/FIT-SPC-002_L-position.step; dxf/FIT-SPC-002-revD.dxf", CK),
 ("M5", "FIT-SPC-001", "Fit-up spacer dia 16 x 20 supplied, faced at fit-up (nominal 3.4)", 4, AL + ", 3/4 in round, blank 22", "lathe", "GRO-MS-004 D", "parts/FIT-SPC-001_stock.step; dxf/FIT-SPC-001-revD.dxf", CK + " (2 + 2 spare)"),
 ("M6", "FIT-TRS-002-F", "Lower-torso ring half, front (6 thick, Z 1189.8-1195.8, 36 radial)", 1, AL + ", 1/4 in plate, blank 153 x 404 (>= 1.0 per side)", "CNC mill / router", "GRO-MS-005 E", "parts/FIT-TRS-002-F.step; dxf/FIT-TRS-002-F-revE.dxf", CK),
 ("M7", "FIT-TRS-002-B", "Lower-torso ring half, back", 1, AL + ", 1/4 in plate, blank 119 x 401 (>= 1.0 per side)", "CNC mill / router", "GRO-MS-006 E", "parts/FIT-TRS-002-B.step; dxf/FIT-TRS-002-B-revE.dxf", CK + "; 4 rail holes drilled at fit-up"),
 ("M8", "FIT-SPL-001", "Ring splice plate 62x22x6", 2, AL + ", 1/4 in plate, blank 64x24", "CNC mill", "GRO-MS-007 D", "parts/FIT-SPL-001_L-position.step; dxf/FIT-SPL-001-revD.dxf", CK),
 ("X1", "FIT-BMP-001-L/R", "Old back-mount plate (Rev A, 178 long)", 0, "-", "-", "GRO-MS-001 A", "cad/rev05-shop (tagged SUPERSEDED)", "HOLD - SUPERSEDED BY FIT-BMP-002. DO NOT MAKE (coat wall margin -0.6 to -18.7 mm over Z 1564-1586; top Z 1612)"),
 ("X2", "FIT-PEL-001, FIT-TRS-001", "Old pelvis / lower-torso adapter blanks", 0, "-", "-", "CNC Draft 06", "cad/rev02-shop (tagged SUPERSEDED)", "CANCELLED - DO NOT MAKE"),
 ("X3", "FIT-SHL-L/R-001, FIT-HIP-L/R-001", "Old shoulder / hip adapter blanks", 0, "-", "-", "CNC Draft 06", "cad/rev02-shop (tagged SUPERSEDED)", "CANCELLED - DO NOT MAKE"),
 ("X4", "FIT-HD-001 (+ Rev 03 ALT pads)", "Old head/neck yoke blank", 0, "-", "-", "CNC Draft 06/10", "cad/rev02-shop, rev03-shop (tagged SUPERSEDED)", "CANCELLED - DO NOT MAKE"),
 ("X5", "SHL-*-bbox.dxf", "Old panel bounding-box DXFs", 0, "-", "-", "-", "cad/rev02-shop/sheets (tagged SUPERSEDED)", "WITHDRAWN - never cut from them"),
 ("H1", "ISO 10642 M6x20 A2-70", "plate -> H2 lower hole (20-6-3.4 spacer = 10.6 engaged = 1.8 d; use M6x25 if spacer > 5.0), 6.0 N.m", 4, "stainless A2-70", "purchase", "GRO-MS-000 E", "-", "buy (2 + 2 spare)"),
 ("H2", "ISO 10642 M5x25 A2-70", "plate -> tapped rail (11 = 2.2 d), 4.0 N.m", 4, "stainless A2-70", "purchase", "GRO-MS-000 E", "-", "buy"),
 ("H3", "ISO 4762 M5x16 A2-70", "ring -> rail end, with 1 washer (16-6-1 = 9 engaged = 1.8 d), 4.0 N.m", 4, "stainless A2-70", "purchase", "GRO-MS-000 E", "-", "buy"),
 ("H4", "ISO 4762 M5x20 A2-70", "splice -> ring (8) + lug -> ring (12), through-bolted", 20, "stainless A2-70", "purchase", "GRO-MS-000 E", "-", "buy; 4.0 N.m metal, 2.0 N.m lugs"),
 ("H5", "ISO 10511 M5 nyloc nut A2", "for H4", 20, "stainless A2", "purchase", "GRO-MS-000 E", "-", "buy"),
 ("H6", "ISO 4762 M5x20 / M5x30 A2-70", "rail lug standoff Z1300 (2x M5x20) / Z1400 (2x M5x30)", 4, "stainless A2-70", "purchase", "GRO-MS-000 E", "-", "buy; 2.0 N.m"),
 ("H7", "ISO 7089 M5 A2", "flat washer, ONE per M5 bolt: H3 4 + H4 20 + H6 4 = 28 (sheet GRO-MS-000 E); none on countersunk screws", 28, "stainless A2", "purchase", "GRO-MS-000 E", "-", "buy"),
 ("H8", "BPR-A M6x16 pad screw", "bumper A: dia 20 NBR swivel pad, A2 screw + M6 jam nut", 2, "A2 / NBR", "purchase", "GRO-MS-000 E", "-", "buy"),
 ("H9", "ISO 10642 M6x20 A2-70 + M6 brass heat-set insert", "bumper B screw into printed pad SHL-014", 2, "A2 / brass", "purchase", "GRO-MS-000 E", "-", "buy"),
 ("H10", "M3 heat-set insert + ISO 7380 M3x8 A2", "printed panel joints at ~80 pitch", 200, "brass / A2", "purchase", "ENG-DECISIONS", "-", "buy"),
 ("H11", "M6 transfer screws", "fit-up tool", 2, "steel", "purchase (tool)", "GRO-MS-000 E", "-", "buy"),
 ("C1", "Loctite 243, 10 ml", "all metal threads", 1, "-", "purchase", "-", "-", "buy"),
 ("C2", "Plexus MA300 (or 3M DP8005)", "lug / panel bonds", 2, "methacrylate", "purchase", "-", "-", "buy"),
 ("C3", "3M neoprene pad 2 mm, adhesive-backed", "bumper B contact face + fit-up shims", 1, "neoprene", "purchase", "-", "-", "buy"),
 ("P1", "SHL-003", "Coat/torso shell, CLOSED double-breasted", 1, "ASA FDM 3.0 (or PA12 MJF)", "print in panels", "-", "cad/current-figure", "OPEN: panel split not cut; H2 torso top still protrudes above coat Z 1561-1659 (Rev 04 finding)"),
 ("P2", "SHL-003-LUG rev B", "Coat lug on ring, radial slot (gap 13.2-17.7 fit)", 12, "ASA", "print", "-", "print-parts/SHL-003-LUG-revB.stl", "PRINT-READY (fit part)"),
 ("P3", "SHL-003-LUG-RAIL", "Rail lug standoffs Z1300 (19.1 thk) / Z1400 (29.1 thk), 2 each", 4, "ASA", "print", "-", "print-parts/SHL-003-LUG-RAIL-Z1300/1400.stl (+ .step)", "FIT PART - HOLD UNTIL COAT IS CUT: standoff varies -1.9..+2.3 mm (Z1300) / -1.8..+2.0 (Z1400) over the 20x30 foot; print oversize + trim at fit-up; install order in print-parts/SHL-003-LUG-RAIL-INSTALL.md"),
 ("P4", "SHL-014-BPR-B-L/R", "Bumper B pad shaped to the H2 back (18.5-36.7 tall)", 2, "ASA + C3 pad", "print", "-", "print-parts/SHL-014-BPR-B-L/R-rail-bumper-pad-rev06a.stl", "PRINT-READY (fit part); winding repaired, signed volume +16,040 mm3; H2 torso clearance face 2.0 mm, edge 1.07 mm (2 mm neoprene, BOM C3, takes up the edge)"),
 ("P5", "SHL-010/011", "ANKLE boots L/R (decided A3a: shaft hidden by trousers), trimmed Z 104", 2, "ASA 3.0, gloss black", "print", "-", "print-parts/SHL_01x_BOOT_*-rev02-trimmed-Z104.stl", "PRINT-READY"),
 ("P6", "SHL-004/005, SHL-008/009", "Sleeves, trousers", 4, "ASA 3.0", "print", "-", "cad/work/parts_rev01", "OPEN: clamp bands + splits not modelled"),
 ("P7", "COL-001 rev B", "Standing collar trimmed to Z >= 1640 (clears torso 12.8 mm); cowl SHL-012 below", 1, "ASA, navy + gold piping", "print", "-", "print-parts/COL-001-revB-trimmed-Z1640.stl", "PRINT-READY on condition: H2 head soft limits pitch +1..+48 deg, yaw +-55 deg (min clearance 4.3 mm, verify_rev06a; contact beyond them). Decision A9 amended (Amendment B)"),
 ("P7b", "SHL-012", "Yoke cowl over the H2 torso top Z 1561-1659", 1, "ASA 3.0", "print", "-", "none", "OPEN: design not done"),
 ("P8", "CORE-001", "Core panel behind the closed front (A2): not visible, DEFERRED to an open-front variant", 0, "-", "-", "-", "not modelled", "DEFERRED - not built in build 1 (decision A2a)"),
 ("S1", "SKN-001", "Head skin, smooth glass, 4 mm, gold circuits; R side = mirror of L (A4a)", 1, "Sorta-Clear 37 + gold-pigmented traces", "cast", "-", "cad/current-figure ALT smooth", "OPEN: mold design"),
 ("S2", "SKN-002 / SKN-006/007", "Neck skin; hand skins L/R", 3, "Sorta-Clear 37 / Dragon Skin 20", "cast", "-", "rev01 / rev05-figure", "OPEN: mold design"),
 ("T1", "GLD-*", "Gold cord piping 4 mm", 25, "metres", "purchase + bond", "-", "cad/current-figure DET_GLD_*", "buy"),
 ("T2", "VARA buttons", "Gold naval buttons 20 mm: 10 (= model; 2x4 double-breasted + 2 upper) (A1a)", 10, "brass, gold", "purchase", "-", "cad/current-figure DET_VARA_buttons", "buy 10 + 2 spare"),
 ("T3", "STR collar stars", "Collar stars (2)", 2, "SLA, gilded", "SLA print", "-", "print-parts/STR-collar-stars-x2.stl", "PRINT-READY"),
 ("T4", "STR cuff stars", "Cuff stars L/R, clean 5-point star dia 36 x 1.5 at the DET6 positions (A5a)", 2, "SLA flexible 80A + flexible gold paint", "SLA print", "-", "print-parts/STR-cuff-star.stl", "PRINT-READY"),
 ("T5", "LOG", "Yin-yang emblem (ring + 2 halves)", 1, "SLA tough, painted", "SLA print", "-", "print-parts/LOG-*.stl", "PRINT-READY"),
 ("T6", "EPA", "Epaulette boards + bullion fringe", 2, "ASA + purchased fringe", "print + buy", "-", "cad/current-figure DET_EPA_*", "boards print-ready; fringe buy"),
 ("F1", "Fabric gussets", "Armscye, elbow, knee, waist", 1, "navy 4-way stretch", "sew", "-", "-", "pattern at fit-up"),
]
open(D + "BOM-rev06c.csv.license", "w").write("SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later\nCopyright: Intense Finance. Admiral Sir Grobie open-source build plans (Shop Rev 06c).\n")   # REUSE sidecar: a comment line inside the CSV would break parsers
with open(D + "BOM-rev06c.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["item", "part_no", "description", "qty", "material_spec", "process", "drawing", "files", "release_status"]); [w.writerow(r) for r in B]
fm = sum(m(k) * q for k, q in (("FIT-BMP-002-L", 2), ("FIT-SPN-001_L-position", 2), ("FIT-SPC-002_L-position", 2), ("FIT-SPC-001_stock", 2), ("FIT-TRS-002-F", 1), ("FIT-TRS-002-B", 1), ("FIT-SPL-001_L-position", 2)))
fig, ax = sheet(594.0, 420.0); Wd = 594.0
T(ax, 15, 404, "ADMIRAL SIR GROBIE - BILL OF MATERIALS, SHOP REV 06c (GRO-MS-BOM Rev E). Body decisions per ENGINEERING-DECISIONS-rev00 + Amendments A and B.", fontsize=9.5, fontweight="bold")
T(ax, 15, 397, "Machined frame mass (calc.): %.2f kg. Seven machined part numbers RELEASED (Audi Rev 06a 10:21 AM CST Dec 5, 2026; Rev 06b confirm pass). CSV: cad/rev06-shop/BOM-rev06c.csv" % (fm / 1000), fontsize=6)
cols = [("ITEM", 15, 4), ("PART NO.", 28, 26), ("DESCRIPTION", 82, 58), ("QTY", 198, 4), ("MATERIAL / SPEC", 208, 40), ("PROCESS", 292, 16), ("DWG", 326, 12), ("RELEASE STATUS", 352, 58)]
y = 388
for nm, x, _ in cols: T(ax, x, y, nm, fontsize=5.4, fontweight="bold")
ax.plot([15, 579], [y - 2.5, y - 2.5], color="k", lw=0.5); y -= 6.5
for r in B:
    vals = [r[0], r[1], r[2], str(r[3]), r[4], r[5], r[6], r[8]]; wr = [textwrap.wrap(v, max(4, int(c[2] * 1.2))) or [""] for v, c in zip(vals, cols)]; n = max(len(t) for t in wr)
    for (nm, x, _), t in zip(cols, wr):
        j = " ".join(t); col = "#005a00" if "RELEASED" in j or "CHECKS PASS" in j or ("PRINT-READY" in j and "NOT" not in j) else ("#a00000" if any(k in j for k in ("OPEN", "HOLD", "CANCELLED", "WITHDRAWN", "NOT ")) else "k")
        T(ax, x, y, "\n".join(t), fontsize=3.35, va="top", color=col)
    y -= n * 3.45 + 0.5; ax.plot([15, 579], [y + 0.6, y + 0.6], color="#cccccc", lw=0.2)
title(ax, Wd, "BOM-rev06c", "Bill of materials", "see lines", "-", "1 Grobie", "-", "%.2f kg frame" % (fm / 1000), "GRO-MS-BOM", rev="E", scale="n/a")
for e in ("pdf", "png", "svg"): fig.savefig(D + "drawings/GRO-MS-BOM-revE-bill-of-materials." + e, dpi=160 if e == "png" else None)
print("bom ok", round(fm), y)
