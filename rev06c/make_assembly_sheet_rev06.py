# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). GRO-MS-000 Rev E coat-support frame assembly + fit-up procedure + fastener schedule (Shop Rev 06a).
import json, glob, numpy as np, sys
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop"); sys.path.insert(0, "/workspace/grobie/cad/current-figure/sections")
from ms_common6 import *; from stl_io import read_stl, slice_z
from matplotlib.collections import PolyCollection
D = "/workspace/grobie/cad/rev06-shop/"; W, H = 420.0, 297.0; S = 0.2
PI = json.load(open(D + "work/frame_rev06.json"))["parts"]; FM = sum(PI[k]["mass_g_6061"] * q for k, q in (("FIT-BMP-002-L", 2), ("FIT-SPN-001_L-position", 2), ("FIT-SPC-002_L-position", 2), ("FIT-SPC-001_stock", 2), ("FIT-TRS-002-F", 1), ("FIT-TRS-002-B", 1), ("FIT-SPL-001_L-position", 2))) / 1000
fig, ax = sheet(W, H)
T(ax, 15, H - 20, "GRO-MS-000 Rev E  COAT-SUPPORT FRAME ASSEMBLY ON UNITREE H2 - FIT-UP PROCEDURE + FASTENER SCHEDULE   SCALE 1:5", fontsize=9.5, fontweight="bold")
tor = read_stl("/workspace/grobie/cad/rev00-internals/parts/INT_torso_link.stl"); coat = read_stl("/workspace/grobie/cad/current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-ENV_003_COAT_TORSO.stl")
parts = sorted(glob.glob("/var/tmp/grobie-cad/rev06/*.mesh.json")); parts = [p for p in parts if "SPC-001_stock" not in p]
COL = {"BMP": "#d9822b", "SPN": "#2b6cd9", "SPC": "#7a7a7a", "TRS": "#2b9e4a", "SPL": "#9e2b8f"}
Z0 = 1150.0
views = (("BACK VIEW (from -X; page right = -Y, wearer's right)", 95, lambda p: -p[..., 1], lambda p: p[..., 0]), ("LEFT SIDE VIEW (from +Y; page right = -X, toward the back)", 200, lambda p: -p[..., 0], lambda p: -p[..., 1]))
for title_, cx, fu, depth in views:
    by = 140.0
    tri = tor[(tor[:, :, 2].mean(1) > Z0)]; pol = np.stack([cx + fu(tri) * S, by + (tri[..., 2] - Z0) * S], -1)
    ax.add_collection(PolyCollection(pol, facecolors="#d5d9de", edgecolors="none", zorder=3))
    zs = np.arange(1152, 1586, 6.0); lo, hi = [], []
    for z in zs:
        sg = slice_z(coat, z + 0.01).reshape(-1, 2)
        if not len(sg): continue
        q = fu(np.column_stack([sg, np.zeros(len(sg))])); lo.append((cx + q.min() * S, by + (z - Z0) * S)); hi.append((cx + q.max() * S, by + (z - Z0) * S))
    ax.plot(*np.array(lo).T, color="#1f3a7a", lw=0.5, zorder=4); ax.plot(*np.array(hi).T, color="#1f3a7a", lw=0.5, zorder=4)
    for pth in parts:
        m = json.load(open(pth)); v = np.array(m["v"]); f = np.array(m["f"]); tt = v[f]
        pol = np.stack([cx + fu(tt) * S, by + (tt[..., 2] - Z0) * S], -1); key = [k for k in COL if k in pth][0]
        ax.add_collection(PolyCollection(pol, facecolors=COL[key], edgecolors="none", zorder=6))
    T(ax, cx - 55, by + 110, title_, fontsize=5.2, fontweight="bold")
    for z, lab in ((1549.4, "SHOULDER Z 1549.4 (recorded)"), (1195.8, "ring top Z 1195.8"), (1496, "lower H2 hole Z~1496 (REF)"), (1596, "upper H2 hole Z~1596 - NOT USED")):
        y = by + (z - Z0) * S; ax.plot([cx - 50, cx + 50], [y, y], color="#ff5050", lw=0.25, ls=(0, (5, 2)), zorder=7); T(ax, cx + 51, y, lab, fontsize=3.6, color="#a00000", va="center")
T(ax, 15, 134, "Grey = Unitree H2 torso_link (URDF visual mesh, zero pose x1.0260, Drawing 02). Blue lines = coat envelope ENV_003 (coat shell 3.0 mm inside it). Plate top Z 1546. Orange BMP-002, blue SPN, grey SPC (SPC-001 at its 2 holes), green TRS ring, purple SPL.", fontsize=4.6)
notes(ax, 15, 127, ["FIT-UP PROCEDURE (do in this order)",
 "1. Robot powered OFF, zero pose, on a stand. Clean the 2 LOWER rear M6 holes (Unitree figure: lower 2x M6x13 at 176). Upper holes are NOT used.",
 "2. Bolt each rail FIT-SPN-001 to its plate FIT-BMP-002 through FIT-SPC-002: 2x ISO 10642 M5x25 from face A into the tapped rail, Loctite 243, 4.0 N.m.",
 "3. Thread an M6 transfer screw into each lower H2 hole. Hold the plate/rail at the drawn position, press to mark: FINAL DRILL AT FIT-UP FROM TEMPLATE.",
 "   Drill dia 6.6 thru, csk 90 x dia 13.0 on the back face. Face FIT-SPC-001 to the measured gap (nominal 3.4). Min plate-to-shell gap 1.0.",
 "4. Bolt plates: ISO 10642 M6x20 A2-70 (engagement 20-6-3.4 = 10.6 = 1.8 d in the 13 deep hole; if the spacer must exceed 5.0 use M6x25), Loctite 243, 6.0 N.m. Never bottom out.",
 "5. Bumpers: BPR-A pad screw (plate) to touch + 1/4 turn, lock jam nut. BPR-B printed pad (rail): shim to touch. Together they stop rotation.",
 "6. Fit ring halves FIT-TRS-002-F/-B, join with 2x FIT-SPL-001 + 8x ISO 4762 M5x20 + ISO 10511 nyloc, 4.0 N.m. Ring clears H2 >= 40 mm.",
 "7. Raise the ring to the rail ends (top Z 1195.8 +-10). Transfer-punch and drill 4x dia 5.5 in the ring; bolt 4x ISO 4762 M5x16 into the rail ends, 4.0 N.m.",
 "8. Strip, deburr, ANODIZE all machined parts (GEN note 4), re-assemble.", "    Coat: 12 lugs on the ring (M5x20 + nyloc), 4 standoff lugs on the rails (M5x20 Z1300, M5x30 Z1400), 2.0 N.m.", "9. COLLAR / HEAD: before any powered head motion with COL-001 fitted, set H2 head soft limits pitch +1 to +48 deg and yaw +-55 deg (Amend. B2). Contact or crush without them."], fs=4.5, step=5.6)
tx = 300; ty = 262
T(ax, tx, ty, "FASTENER SCHEDULE (per Grobie)", fontsize=5.8, fontweight="bold"); ty -= 6
rows = [("2", "ISO 10642 M6x20 A2-70 (+2 spare), 6.0 N.m", "plate -> H2 lower hole"), ("4", "ISO 10642 M5x25 A2-70, 4.0 N.m (11 = 2.2 d)", "plate -> rail (tapped)"),
        ("4", "ISO 4762 M5x16 A2-70 + ISO 7089, 4.0 N.m (9 = 1.8 d)", "ring -> rail end"), ("8", "ISO 4762 M5x20 A2-70 + 7089 + 10511 nyloc, 4.0", "splice -> ring (thru)"),
        ("12", "ISO 4762 M5x20 A2-70 + 7089 + 10511 nyloc, 2.0", "coat lug -> ring (thru)"), ("2+2", "ISO 4762 M5x20 / M5x30 A2-70 + ISO 7089, 2.0 (7.9 = 1.6 d)", "rail standoff lug -> rail"),
        ("2+2", "BPR-A: M6x16 A2 pad screw dia 20 NBR + jam nut; BPR-B: ISO 10642 M6x20", "bumper A (plate) / B (rail, printed)"), ("2", "M6 transfer screws (centre-punch), tool", "fit-up only"), ("28", "ISO 7089 M5 A2 washers: ONE per M5 bolt in rows 3-6 (4+8+12+4), none on csk screws", "total washer count (BOM H7)")]
for q, d, u in rows: T(ax, tx, ty, "%3s  %s" % (q, d), fontsize=4.5, family="DejaVu Sans Mono"); T(ax, tx + 6, ty - 3.6, "     " + u, fontsize=4.0, color="#444"); ty -= 8.2
notes(ax, tx, ty - 2, ["DESIGN BASIS - HAND CALC ONLY (no FEA)", "calc/frame_hand_calc_rev06a.md (inputs 6 kg, 2 g, 75 mm = ASSUMPTIONS, basis in calc s.0). 6 kg x 2 g = 118 N.", "Overturning 8.8 N.m -> BPR-A 123 N/side.", "Bending: plate 22, rail 6, ring 20 MPa;", "SF >= 10 on 6061-T6 yield (240 MPa).", "BPR-A M6 in 6 mm plate (1.0 d): exempt, thread strip x95 (calc s.9).", "Checks: work/verify_rev06a.json (banded)."], fs=4.4)
title(ax, W, "GRO-MS-000 (assembly)", "Coat-support frame assembly", "see part drawings GRO-MS-001..007", "-", "1 set", "-", "%.2f kg (frame, calc.)" % FM, "GRO-MS-000", rev="E", scale="1:5")
for e in ("pdf", "png", "svg"): fig.savefig(D + "drawings/GRO-MS-000-revE-coat-support-frame-assembly-and-fit-up." + e, dpi=200 if e == "png" else None)
print("asm ok")
