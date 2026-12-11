# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06c - drawings GRO-MS-001..007 (001-004,007 Rev D; 005-006 Rev E) (+ shop DXF; fit-up holes only in *-REFERENCE-DO-NOT-CUT.dxf).
import math, json, numpy as np, sys
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop"); from ms_common6 import *
D = "/workspace/grobie/cad/rev06-shop/"; O = D + "drawings/"; X = D + "dxf/"
F = json.load(open(D + "work/frame_rev06.json")); PR = json.load(open(D + "work/profiles_rev06.json")); fr = F["frame"]; PI = F["parts"]
W, H = 420.0, 297.0
AL = "Aluminium 6061-T6 (ASTM B209 plate / B221 bar)"
FIN = "Clear anodize MIL-A-8625 II Cl.1 AFTER fit-up drilling"
def save(fig, stem):
    for e in ("pdf", "png", "svg"): fig.savefig(O + stem + "." + e, dpi=200 if e == "png" else None)
    import matplotlib.pyplot as plt; plt.close(fig)
def pos_note(ax, x, y, s="Hole pattern position tolerance: dia 0.2 to datums A|B|C (mating holes)."): T(ax, x, y, s, fontsize=5.2, color="#003c8f")
# ---------------- GRO-MS-001 Rev C: FIT-BMP-002-L / -R (supersedes FIT-BMP-001) ----------------
def ms001():
    fig, ax = sheet(W, H); ox, oy = 45, 110; HP = 112.0
    T(ax, 15, H - 20, "GRO-MS-001 Rev D  FIT-BMP-002-L / -R  H2 BACK-MOUNT PLATE (pair, opposite hand)   SCALE 1:1", fontsize=10, fontweight="bold")
    T(ax, 15, H - 27, "Rev D (Dec 5, 2026 CST, paper only, RELEASED; geometry unchanged from Rev C): replaces FIT-BMP-001 (Rev A, 178 long, HOLD - DO NOT MAKE). Lower H2 hole only; top edge Z 1546 (>= 3 mm margin to coat wall).", fontsize=5.2, color="#8a5a00")
    pl = rrect(ox, oy, 40, HP, 8); ax.add_patch(Polygon(pl, closed=True, fc="#eef2f7", ec="k", lw=0.7, zorder=5))
    T(ax, ox - 20, oy + HP + 10, "VIEW ON FRONT FACE A (toward the robot). L shown; R = mirror.", fontsize=5.2, fontweight="bold")
    for yy in (12, 32): hole(ax, ox + 20, oy + yy, 5.5); ax.add_patch(Circle((ox + 20, oy + yy), 5.2, fc="none", ec="k", lw=0.3, zorder=8))
    hole(ax, ox + 20, oy + 98, 5.0); hole(ax, ox + 20, oy + 62, 6.6, fit=True)
    dim_h(ax, ox, ox + 40, oy - 9, oy, oy, "40.0", fs=5.2); dim_h(ax, ox, ox + 20, oy - 17, oy, oy, "20.0", fs=5.0)
    dim_v(ax, oy, oy + HP, ox - 6, ox, ox, "112.0", fs=5.2); dim_v(ax, oy, oy + 12, ox + 48, ox + 40, ox + 40, "12.0", fs=4.6); dim_v(ax, oy, oy + 32, ox + 56, ox + 40, ox + 40, "32.0", fs=4.6)
    dim_v(ax, oy, oy + 62, ox + 66, ox + 40, ox + 40, "(62) REF", fs=4.6); dim_v(ax, oy, oy + 98, ox + 76, ox + 40, ox + 40, "98.0", fs=4.6)
    T(ax, ox + 2, oy + HP - 6, "R8 TYP 4x", fontsize=4.8)
    ex = 150; ax.add_patch(Rectangle((ex, oy), 6, HP, fc="#eef2f7", ec="k", lw=0.7, zorder=5)); T(ax, ex - 6, oy + HP + 10, "EDGE VIEW", fontsize=5.2, fontweight="bold")
    dim_h(ax, ex, ex + 6, oy - 9, oy, oy, "6.0 +0/-0.2", fs=5.0); T(ax, ex + 9, oy + 56, "datum A = front face (toward H2)", fontsize=4.8, rotation=90, va="center")
    for yy, t, c in ((32, "a", "k"), (98, "d", "k"), (62, "b", "#b00000")):
        ax.plot([ox + 23, 104], [oy + yy, oy + yy + 8], color=c, lw=0.3, zorder=9); T(ax, 104, oy + yy + 8, t, fontsize=6, color=c, fontweight="bold", va="center")
    notes(ax, 205, 268, ["CALLOUTS", "a  2x dia 5.5 THRU + csk 90 deg x dia 10.4 on FACE A (ISO 10642 M5 flush).", "   Position dia 0.2 to A|B|C. Rail FIT-SPN-001 via FIT-SPC-002 (M5x25, 4.0 N.m).",
        "d  1x M6-6H THRU (tap drill 5.0): bumper BPR-A (M6 pad screw + jam nut).",
        "b  H2 LOWER HOLE - FINAL DRILL AT FIT-UP FROM TEMPLATE. NOT made by the shop,", "   NOT in the shop DXF. At fit-up: dia 6.6 THRU, csk 90 x dia 13.0 on the BACK face", "   for ISO 10642 M6x20 A2-70 (6.0 N.m). Position REFERENCE ONLY (+-5 mm; Unitree figure",
        "   captured Dec 4, 2026 evening, 322 x 285 px: 176 / 150 / 100 mm).", "", "PART NOTES", "Datum A = front face (toward the robot); B = bottom edge; C = left edge (this view).",
        "Machine from 1/4 in (6.35) 6061-T6 plate, blank 42 x 114; face to 6.0. Flatness 0.2.", "Qty: 1x -L and 1x -R (mirror). Etch 'L' / 'R' + part no. on the back face.",
        "Bears on 1 fit-up spacer FIT-SPC-001 (nominal 3.4) at b and on bumper BPR-A at d."], fs=5.0)
    notes(ax, 205, 168, GEN, fs=4.0)
    title(ax, W, "FIT-BMP-002-L / FIT-BMP-002-R", "H2 back-mount plate", AL, "1/4 in plate, blank 42 x 114", "1 L + 1 R", FIN, "%.0f g each" % PI["FIT-BMP-002-L"]["mass_g_6061"], "GRO-MS-001", rev="D")
    save(fig, "GRO-MS-001-revD-FIT-BMP-002-H2-back-mount-plate")
    pl0 = rrect(0, 0, 40, HP, 8)
    for sd in ("L", "R"):
        write_dxf(X + "FIT-BMP-002-%s-revD.dxf" % sd, [pl0], [(20, 12, 5.5, "THRU_5.5_CSK_10.4_FACE_A"), (20, 32, 5.5, "THRU_5.5_CSK_10.4_FACE_A"), (20, 98, 5.0, "TAP_M6")], texts=[(2, -6, 3, "FIT-BMP-002-%s revD - origin = datum B/C corner" % sd)])
        write_dxf(X + "FIT-BMP-002-%s-revD-REFERENCE-DO-NOT-CUT.dxf" % sd, [pl0], [(20, 62, 6.6, "FITUP_REFERENCE_DO_NOT_CUT")], texts=[(2, -6, 3, "REFERENCE - DO NOT CUT. H2 hole drilled at fit-up from template.")])
# ---------------- GRO-MS-002 FIT-SPN-001 spine rail ----------------
def ms002():
    fig, ax = sheet(W, H); L = fr["Z_RAIL_TOP"] - fr["Z_RING_TOP"]; ox, oy = 40, 235
    zb = lambda z: z - fr["Z_RING_TOP"]
    T(ax, 15, H - 20, "GRO-MS-002 Rev D  FIT-SPN-001  SPINE RAIL (qty 2, same part L and R)", fontsize=10, fontweight="bold")
    ax.add_patch(Rectangle((ox, oy), L, 30, fc="#eef2f7", ec="k", lw=0.7, zorder=5)); T(ax, ox, oy + 34, "VIEW ON BACK FACE (toward coat) - bottom end at left", fontsize=5.4, fontweight="bold")
    b1, b2 = [zb(fr["LO"][2] + v) for _, v in fr["rail_bolts_uv"]]; l1, l2 = [zb(z) for z in fr["lug_z"]]
    for x in (b1, b2): hole(ax, ox + x, oy + 15, 4.2)
    bp = zb(fr["Z_BPR_B"]); hole(ax, ox + bp, oy + 15, 6.6); ax.add_patch(Circle((ox + bp, oy + 15), 6.5, fc="none", ec="k", lw=0.3, zorder=8))
    leader(ax, ox + bp, oy + 18, ox + bp + 10, oy + 46, "1x dia 6.6 THRU + csk 90 x dia 13.0 this face: bumper BPR-B screw", fs=5.2)
    for x in (l1, l2): hole(ax, ox + x, oy + 15, 4.2)
    leader(ax, ox + b2, oy + 18, ox + b2 - 30, oy + 40, "2x M5-6H THRU (rail -> plate, 11 engaged)", fs=5.2)
    leader(ax, ox + l2, oy + 18, ox + l2 - 30, oy + 40, "2x M5-6H x 10 deep (coat lugs), back face", fs=5.2)
    dim_h(ax, ox, ox + L, oy - 12, oy, oy, "%.1f" % L, fs=5.4)
    for i, (x, lab) in enumerate(((l1, "%.1f" % l1), (bp, "%.1f" % bp), (l2, "%.1f" % l2), (b1, "%.1f" % b1), (b2, "%.1f" % b2))): dim_h(ax, ox, ox + x, oy - 20 - 7 * i, oy, oy, lab, fs=4.8)
    dim_v(ax, oy, oy + 30, ox - 8, ox, ox, "30.0", fs=5.0); dim_v(ax, oy, oy + 15, ox + L + 8, ox + L, ox + L, "15.0", fs=4.6)
    # edge view
    ey = oy - 62; ax.add_patch(Rectangle((ox, ey), L, 12, fc="#eef2f7", ec="k", lw=0.7, zorder=5)); T(ax, ox, ey + 15, "EDGE VIEW", fontsize=5.4, fontweight="bold")
    dim_v(ax, ey, ey + 12, ox - 8, ox, ox, "12.0", fs=5.0)
    for x, r_ in ((b1, 2.1), (b2, 2.1), (bp, 3.3)): ax.plot([ox + x - r_, ox + x - r_, ox + x + r_, ox + x + r_], [ey, ey + 12, ey + 12, ey], color="k", lw=0.25, ls=(0, (2, 1)), zorder=6)
    # end view
    vx = ox + L + 30; ax.add_patch(Rectangle((vx, oy), 12, 30, fc="#eef2f7", ec="k", lw=0.7, zorder=5)); T(ax, vx - 4, oy + 34, "BOTTOM END", fontsize=5.4, fontweight="bold")
    for yy in (7, 23): hole(ax, vx + 6, oy + yy, 4.2)
    leader(ax, vx + 8, oy + 23, vx + 22, oy + 40, "2x M5-6H x 12 deep", fs=5.0)
    dim_v(ax, oy, oy + 7, vx + 20, vx + 12, vx + 12, "7.0", fs=4.6); dim_v(ax, oy, oy + 23, vx + 28, vx + 12, vx + 12, "23.0", fs=4.6); dim_h(ax, vx, vx + 6, oy - 8, oy, oy, "6.0", fs=4.6)
    notes(ax, 15, 150, ["PART NOTES", "Datum A = front face (toward the robot), B = bottom end face, C = side face. End faces square to A and C within 0.1.",
        "Stock 1-1/4 x 1/2 in (31.75 x 12.7) 6061-T6 flat bar, mill all sides to 30.0 x 12.0. Saw blank 283 long (1.4 per end over 280.2; Rev C: was 282 = 0.9). Straightness 0.3 over length.",
        "Ring holes under the bottom end are drilled at fit-up through FIT-TRS-002-B (transfer punch from this part's M5 holes).", "Fasteners: plate ISO 10642 M5x25 (11 engaged = 2.2 d), ring ISO 4762 M5x16 + ISO 7089 (9 = 1.8 d), rail lugs M5x20 / M5x30 (7.9 = 1.6 d); 4.0 N.m metal, 2.0 N.m on printed lugs."], fs=5.0)
    pos_note(ax, 15, 118); notes(ax, 15, 90, GEN, fs=4.2)
    title(ax, W, "FIT-SPN-001", "Spine rail (coat support)", AL, "1-1/4 x 1/2 in flat bar, blank %.0f long" % math.ceil(L + 2.0), "2", FIN, "%.0f g each" % PI["FIT-SPN-001_L-position"]["mass_g_6061"], "GRO-MS-002", rev="D")
    save(fig, "GRO-MS-002-revD-FIT-SPN-001-spine-rail")
    write_dxf(X + "FIT-SPN-001-revD-back-face.dxf", [[(0, 0), (L, 0), (L, 30), (0, 30)]], [(b1, 15, 4.2, "TAP_M5_THRU"), (b2, 15, 4.2, "TAP_M5_THRU"), (zb(fr["Z_BPR_B"]), 15, 6.6, "THRU_6.6_CSK_13.0_BACK_FACE"), (l1, 15, 4.2, "TAP_M5_10DP"), (l2, 15, 4.2, "TAP_M5_10DP")])
# ---------------- GRO-MS-003 FIT-SPC-002 / GRO-MS-004 FIT-SPC-001 ----------------
def ms003():
    fig, ax = sheet(W, H); S = 2.0; ox, oy = 60, 140
    T(ax, 15, H - 20, "GRO-MS-003/004 Rev D  FIT-SPC-002  RAIL SPACER BLOCK (qty 2)  +  FIT-SPC-001  FIT-UP SPACER (qty 2 + 2 spare)", fontsize=9, fontweight="bold")
    ax.add_patch(Rectangle((ox, oy), 30 * S, 60 * S, fc="#eef2f7", ec="k", lw=0.7, zorder=5)); T(ax, ox, oy + 60 * S + 4, "FIT-SPC-002  FACE VIEW  2:1", fontsize=5.6, fontweight="bold")
    for yy in (20, 40): hole(ax, ox + 15 * S, oy + yy * S, 5.5 * S)
    leader(ax, ox + 15 * S + 6, oy + 40 * S, ox + 70, oy + 130, "2x dia 5.5 THRU (H13)", fs=5.2)
    dim_h(ax, ox, ox + 30 * S, oy - 10, oy, oy, "30.0", fs=5.2); dim_v(ax, oy, oy + 60 * S, ox - 10, ox, ox, "60.0", fs=5.2)
    dim_v(ax, oy, oy + 20 * S, ox - 22, ox, ox, "20.0", fs=4.8); dim_v(ax, oy, oy + 40 * S, ox - 32, ox, ox, "40.0", fs=4.8); dim_h(ax, ox, ox + 15 * S, oy - 20, oy, oy, "15.0", fs=4.8)
    ex = ox + 30 * S + 30; ax.add_patch(Rectangle((ex, oy), 8 * S, 60 * S, fc="#eef2f7", ec="k", lw=0.7, zorder=5)); dim_h(ax, ex, ex + 8 * S, oy - 10, oy, oy, "8.0 +-0.05", fs=5.0)
    T(ax, ex, oy + 60 * S + 4, "EDGE", fontsize=5.4, fontweight="bold")
    T(ax, ex + 24, oy + 100, "Faces parallel within 0.05.\nStock 3/8 in (9.53) 6061-T6 plate,\nBLANK 32 x 62 x 9.53; face both sides to 8.0.", fontsize=5.0)
    # FIT-SPC-001
    sx, sy = 250, 230; S2 = 3.0
    ax.add_patch(Circle((sx, sy), 8 * S2, fc="#eef2f7", ec="k", lw=0.7, zorder=5)); ax.add_patch(Circle((sx, sy), 3.3 * S2, fc="white", ec="k", lw=0.6, zorder=6))
    T(ax, sx - 25, sy + 30, "FIT-SPC-001  END VIEW  3:1", fontsize=5.6, fontweight="bold")
    dim_h(ax, sx - 8 * S2, sx + 8 * S2, sy - 32, sy - 8 * S2, sy - 8 * S2, "dia 16.0 h11", fs=5.0); leader(ax, sx + 3.3 * S2 * 0.7, sy + 3.3 * S2 * 0.7, sx + 35, sy + 20, "dia 6.6 THRU (H13)", fs=5.0)
    lx = sx + 40; ax.add_patch(Rectangle((lx, sy - 8 * S2), 20 * S2, 16 * S2, fc="#eef2f7", ec="k", lw=0.7, zorder=5))
    T(ax, lx, sy + 8 * S2 + 4, "SIDE 3:1", fontsize=5.2, fontweight="bold"); dim_h(ax, lx, lx + 20 * S2, sy - 8 * S2 - 8, sy - 8 * S2, sy - 8 * S2, "20.0 SUPPLIED", fs=4.8)
    notes(ax, 225, 185, ["FIT-SPC-001 NOTES", "Shop supplies 4 pcs (2 + 2 spare) at 20.0 long, ends square within 0.05.",
        "LENGTH IS SET AT FIT-UP: face each spacer to the measured gap", "between FIT-BMP-002 face A and the H2 back at the lower hole", "(nominal 3.4 mm, actual +-5). Upper H2 holes are not used.",
        "Stock 3/4 in 6061-T6 round bar, blank 22 long; turn to dia 16.0."], fs=5.0)
    pos_note(ax, 15, 112); notes(ax, 15, 92, GEN, fs=4.2)
    title(ax, W, "FIT-SPC-002  /  FIT-SPC-001", "Rail spacer block / fit-up spacer", AL, "3/8 in plate 32x62; 3/4 in rd x 22", "2 / 2 (+2 spare)", FIN, "%.0f g / %.0f g" % (PI["FIT-SPC-002_L-position"]["mass_g_6061"], PI["FIT-SPC-001_stock"]["mass_g_6061"]), "GRO-MS-003 / -004", rev="D", scale="2:1 / 3:1")
    save(fig, "GRO-MS-003-004-revD-FIT-SPC-002-rail-spacer-and-FIT-SPC-001-fit-up-spacer")
    write_dxf(X + "FIT-SPC-002-revD.dxf", [[(0, 0), (30, 0), (30, 60), (0, 60)]], [(15, 20, 5.5, "THRU_5.5"), (15, 40, 5.5, "THRU_5.5")])
    write_dxf(X + "FIT-SPC-001-revD.dxf", [], [(0, 0, 16, "OD_16"), (0, 0, 6.6, "THRU_6.6")])
# ---------------- GRO-MS-005/006 ring halves ----------------
def ring_sheet(key, dwg, label, back=False):
    fig, ax = sheet(W, H); S = 0.5; p = PR[key]; o = np.array(p["outer"]); xs, ys = o[:, 0], o[:, 1]
    # view: model X up the page? use x_page = Y (wearer left to the RIGHT when seen from above with +X toward the viewer's top), y_page = X
    cx, cy = 118, (170 if not back else 225)
    px = lambda X_, Y_: (cx - Y_ * S, cy + X_ * S) if True else None
    P = np.array([px(a, b) for a, b in zip(xs, ys)])
    ax.add_patch(Polygon(P, closed=True, fc="#eef2f7", ec="k", lw=0.6, zorder=5))
    T(ax, 15, H - 20, "%s Rev E  %s  LOWER-TORSO RING HALF (%s)   SCALE 1:2" % (dwg, key, label), fontsize=10, fontweight="bold")
    T(ax, 15, H - 27, "TOP VIEW (looking down -Z). Page up = model +X (forward), page right = model -Y (wearer's right). Datum B = split face X 0; datum C = symmetry plane Y 0; datum A = bottom face.", fontsize=5.2)
    tab = []; lug = [h for h in p["holes"] if abs(abs(h[1]) - abs(F["splice_mid_y"]["1"][0])) > 0.5 or abs(h[0]) > 30]
    for i, h in enumerate(sorted(p["holes"], key=lambda h: (np.arctan2(h[1], h[0])))):
        x, y = px(h[0], h[1]); hole(ax, x, y, max(h[2] * S, 2.2)); T(ax, x + 2.5, y + 1.5, "H%d" % (i + 1), fontsize=4.6, color="#003c8f")
        kind = "splice" if (abs(h[0]) < 30 and abs(abs(h[1]) - F["splice_mid_y"]["1"][0]) < 1) else "coat lug"
        tab.append(("H%d" % (i + 1), h[0], h[1], "dia 5.5 THRU", kind))
    if back:
        n = np.array(fr["n"]); u = np.array(fr["u"]); LO = np.array(fr["LO"]); cc = fr["C0"] + fr["T"] + fr["G"] + fr["RAIL_T"] / 2
        for sg in (1, -1):
            for a in (-8, 8):
                q = LO[:2] + u[:2] * a + n[:2] * cc; q = q * np.array([1, sg]); x, y = px(q[0], q[1]); hole(ax, x, y, 5.5 * S + 1, fit=True)
                tab.append(("FU", q[0], q[1], "dia 5.5 FIT-UP", "rail (drill at fit-up)"))
        T(ax, 15, 150, "Red dashed = 4x dia 5.5 THRU, FINAL DRILL AT FIT-UP FROM TEMPLATE (drill through this ring using the\nFIT-SPN-001 bottom-end M5 holes as the guide). NOT made by the shop. Positions are REFERENCE.", fontsize=4.8, color="#b00000")
    # extents dims
    x0, x1 = P[:, 0].min(), P[:, 0].max(); y0, y1 = P[:, 1].min(), P[:, 1].max()
    dim_h(ax, x0, x1, y0 - 8, y0, y0, "%.1f (Y %.1f..%.1f)" % ((ys.max() - ys.min()), ys.min(), ys.max()), fs=5.0)
    dim_v(ax, y0, y1, x0 - 8, x0, x0, "%.1f (X %.1f..%.1f)" % ((xs.max() - xs.min()), xs.min(), xs.max()), fs=5.0)
    T(ax, x0, y1 + 4 if not back else y1 + 3, "Profile = DXF (true outline from STEP). Band width 36 u.o.s.; outline +-0.5.", fontsize=4.8)
    # hole table
    tx, ty = 230, 270; T(ax, tx, ty, "HOLE TABLE (model CSYS; origin = B|C)", fontsize=5.6, fontweight="bold"); ty -= 6
    T(ax, tx, ty, "%-4s %9s %9s  %-15s %s" % ("ID", "X", "Y", "SIZE", "USE"), fontsize=4.8, family="DejaVu Sans Mono"); ty -= 4.6
    for r in tab: T(ax, tx, ty, "%-4s %9.1f %9.1f  %-15s %s" % r, fontsize=4.6, family="DejaVu Sans Mono", color="#b00000" if r[0] == "FU" else "k"); ty -= 4.4
    notes(ax, tx, ty - 3, ["PART NOTES", "6.0 +0/-0.2 from 1/4 in 6061-T6 plate; flatness 0.5 free state.",
        "Split face (datum B) square to A within 0.1; mates with the other half", "via 2x FIT-SPL-001 + 8x ISO 4762 M5x20 + nyloc nut.", "Coat lugs: 6x ISO 4762 M5x20 + ISO 7089 + ISO 10511 nyloc on THIS half (12 total on the ring).", "Holes dia 5.5 THRU (H13). Splice holes position dia 0.2 to A|B|C.", "Ring: 6.0 thick, Z 1189.8-1195.8, 36 radial width.", "Saw blank %d x %d from 1/4 in plate (>= 1.0 per side over the %.1f x %.1f profile; Rev C: was %.0f x %.0f)." % (math.ceil(np.ptp(xs) + 2.0), math.ceil(np.ptp(ys) + 2.0), np.ptp(xs), np.ptp(ys), np.ptp(xs) + 2, np.ptp(ys) + 2)], fs=4.8)
    notes(ax, 15, 92, GEN, fs=4.2)
    m = PI[key]["mass_g_6061"]
    title(ax, W, key, "Lower-torso ring half (%s)" % label, AL, "1/4 in plate, blank %d x %d" % (math.ceil(np.ptp(xs) + 2.0), math.ceil(np.ptp(ys) + 2.0)), "1", FIN, "%.0f g" % m, dwg, rev="E", scale="1:2")
    save(fig, "%s-revE-%s-lower-torso-ring-%s" % (dwg, key, "back" if back else "front"))
    circles = [(h[0], h[1], 5.5, "THRU_5.5") for h in p["holes"]]
    write_dxf(X + "%s-revE.dxf" % key, [p["outer"]], circles, texts=[(0, 0, 4, "%s revE origin = datum B|C (model X0 Y0); geometry unchanged from revC/revD" % key)])
    if back: write_dxf(X + "%s-revE-REFERENCE-DO-NOT-CUT.dxf" % key, [p["outer"]], [(r[1], r[2], 5.5, "FITUP_REFERENCE_DO_NOT_CUT") for r in tab if r[0] == "FU"], texts=[(0, 0, 4, "REFERENCE - DO NOT CUT. Rail holes drilled at fit-up.")])
# ---------------- GRO-MS-007 splice ----------------
def ms007():
    fig, ax = sheet(W, H); S = 3.0; ox, oy = 50, 190
    T(ax, 15, H - 20, "GRO-MS-007 Rev D  FIT-SPL-001  RING SPLICE PLATE (qty 2)   SCALE 3:1", fontsize=10, fontweight="bold")
    ax.add_patch(Rectangle((ox, oy), 62 * S, 22 * S, fc="#eef2f7", ec="k", lw=0.7, zorder=5))
    xs = [x + 31 for x in fr["SPLX"]]
    for x in xs: hole(ax, ox + x * S, oy + 11 * S, 5.5 * S)
    leader(ax, ox + xs[-1] * S + 6, oy + 11 * S + 6, ox + 62 * S + 40, oy + 85, "4x dia 5.5 THRU (H13)", fs=5.4)
    dim_h(ax, ox, ox + 62 * S, oy - 12, oy, oy, "62.0", fs=5.4); dim_v(ax, oy, oy + 22 * S, ox - 10, ox, ox, "22.0", fs=5.4); dim_v(ax, oy, oy + 11 * S, ox - 22, ox, ox, "11.0", fs=5.0)
    for i, x in enumerate(xs): dim_h(ax, ox, ox + x * S, oy - 22 - 8 * i, oy, oy, "%.1f" % x, fs=5.0)
    ax.add_patch(Rectangle((ox + 62 * S + 20, oy), 6 * S, 22 * S, fc="#eef2f7", ec="k", lw=0.7, zorder=5)); dim_h(ax, ox + 62 * S + 20, ox + 62 * S + 20 + 6 * S, oy + 22 * S + 6, oy + 22 * S, oy + 22 * S, "6.0 +0/-0.2", fs=5.0)
    notes(ax, 15, 140, ["PART NOTES", "1/4 in 6061-T6 plate, face to 6.0. Hole pattern position dia 0.2 (mates with ring splice holes, 2 per half).",
        "Joins FIT-TRS-002-F to FIT-TRS-002-B at the two sides; sits on the ring top face.", "Fasteners: 4x ISO 4762 M5x20 A2-70 + ISO 7089 + ISO 10511 nyloc (through-bolted), 4.0 N.m. Rev C: notes only, geometry = Rev A."], fs=5.0)
    notes(ax, 15, 92, GEN, fs=4.2)
    title(ax, W, "FIT-SPL-001", "Ring splice plate", AL, "1/4 in plate, blank 64 x 24", "2", FIN, "%.0f g each" % PI["FIT-SPL-001_L-position"]["mass_g_6061"], "GRO-MS-007", rev="D", scale="3:1")
    save(fig, "GRO-MS-007-revD-FIT-SPL-001-ring-splice-plate")
    write_dxf(X + "FIT-SPL-001-revD.dxf", [[(0, 0), (62, 0), (62, 22), (0, 22)]], [(x, 11, 5.5, "THRU_5.5") for x in xs])
if __name__ == "__main__":
    import os
    only = os.environ.get("ONLY_SHEETS", "all")
    if only in ("all", "001"): ms001()
    if only in ("all", "002"): ms002()
    if only in ("all", "003"): ms003()
    if only in ("all", "rings"):
        ring_sheet("FIT-TRS-002-F", "GRO-MS-005", "FRONT"); ring_sheet("FIT-TRS-002-B", "GRO-MS-006", "BACK", back=True)
    if only in ("all", "007"): ms007()
    print("sheets ok", only)
