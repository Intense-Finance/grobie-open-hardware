# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0.txt).
# (The older dual-licence note below is kept unchanged; for this repository the code is GPL-3.0-only.)
# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06d - option-study sheets GRO-MS-101 (SHL-012 cowl), 102 (coat panel split),
# 103 (clamp bands), 104 (CORE-001, deferred). Reads the JSON written by the build_* scripts in this folder. Writes rev06d/drawings/*.pdf/.png/.svg. Touches no Rev 06c file.
import sys, os, json, numpy as np
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop/rev06d/scripts"); from r6d_common import *; from r6d_sheet import *
O = R + "drawings/"; W, H = 420.0, 297.0
GREY, NAVY, GOLD, RED = "0.62", "#1b2a6b", "#d4a017", "#c0392b"
TOR = load(INT + "torso_link.stl"); COLM = load(S6 + "print-parts/COL-001-revB-trimmed-Z1640.stl"); EPA = load(FIG + "DET_EPA_epaulette_boards_straps.stl")
ARMS = [load(INT + "%s_%s.stl" % (s, l)) for s in ("left", "right") for l in ("shoulder_pitch_link", "shoulder_roll_link")]
HEADL = [load(INT + "head_pitch_link.stl")]
COAT = load(FIG + "ENV_003_COAT_TORSO.stl")
def clip(m, zmin=None, zmax=None, xmin=None):
    t = m.triangles; k = np.ones(len(t), bool)
    if zmin is not None: k &= t[:, :, 2].min(1) >= zmin
    if zmax is not None: k &= t[:, :, 2].max(1) <= zmax
    if xmin is not None: k &= t[:, :, 0].min(1) >= xmin
    return trimesh.Trimesh(t[k].reshape(-1, 3), np.arange(k.sum() * 3).reshape(-1, 3), process=False)
def sheet101():
    D = json.load(open(R + "work/shl012_cowl_options_rev06d.json")); cow = load(R + "cad/SHL-012-rev06d-OPTION-A1-butt_Z1560.stl"); lap = load(R + "cad/SHL-012-rev06d-OPTION-A1-lap_Z1540.stl")
    fig, ax = sheet(W, H)
    T(ax, 15, H - 20, "GRO-MS-101 Rev A  SHL-012 YOKE COWL - OPTION STUDY (fixed cowl A1/A2/A3, lower edge butt or lap; moving shoulder cap B shown as outline)   SCALE 1:4", fontsize=9.2, fontweight="bold")
    T(ax, 15, H - 27, "New in Rev 06d (Dec 7, 2026 CST). Closes nothing by itself: decision log open item 1. Built from H2 torso_link + FIT-BMP-002 + coat ENV_003 by script (scripts/build_shl012_cowl_rev06d.py). Not for print until an option is chosen.", fontsize=5.0, color="#8a5a00")
    sc = 0.25
    # FRONT view (from +X): page right = model -Y (wearer's right)
    ox, oy = 95, 205
    for m in [TOR] + ARMS + HEADL: mview(ax, clip(m, 1480, 1700), 1, 2, ox, oy, sc, 0, 1600, GREY, a=0.25, z=2, si=-1)
    mview(ax, COLM, 1, 2, ox, oy, sc, 0, 1600, NAVY, a=0.5, z=4, si=-1); mview(ax, EPA, 1, 2, ox, oy, sc, 0, 1600, GOLD, a=0.6, z=5, si=-1)
    mview(ax, cow, 1, 2, ox, oy, sc, 0, 1600, RED, a=0.35, z=3, si=-1)
    f = mp(ox, oy, sc, 0, 1600, si=-1)
    for z, lab in ((1560, "coat trim Z 1560 (butt edge, option E1)"), (1540, "lap edge Z 1540 (option E2)"), (1640, "collar COL-001 B seat Z 1640")):
        a_, b_ = f([-260, 260], [z, z]); ax.plot(a_, b_, color="#555", lw=0.25, ls=(0, (4, 2))); T(ax, a_[1] + 1, b_[1], lab, fontsize=3.8, va="center", ha="right" if False else "left")
    # option B cap outline (cylinder about the pitch axis, projected)
    for sd in "LR":
        ci = D["option_B_caps"][sd]; c = np.array(ci["axis_centre"]); a = np.array(ci["axis"]); s0, s1 = ci["axial_span_s"]; r0 = ci["cap_outer_r"]
        nrm = np.array([0, -a[2], a[1]]); nrm /= np.linalg.norm(nrm)
        P = [c + s0 * a + r0 * nrm, c + s1 * a + r0 * nrm, c + s1 * a - r0 * nrm, c + s0 * a - r0 * nrm]
        xy = np.array([f(p[1], p[2]) for p in P]); ax.add_patch(Polygon(xy, closed=True, fc="none", ec="#1f6fb2", lw=0.5, ls=(0, (3, 1.5)), zorder=6))
    T(ax, ox - 70, oy + 33, "FRONT (from +X). Page right = wearer's right (-Y).", fontsize=5.0, fontweight="bold")
    T(ax, ox + 30, oy - 22, "blue dashed = option B moving cap outline\n(r %.1f about the shoulder pitch axis)" % D["option_B_caps"]["L"]["cap_outer_r"], fontsize=3.8, color="#1f6fb2")
    p0 = f(-D["options"]["butt_Z1560"]["A1_one_piece"][0]["bounds"][0][1], 1552); p1 = f(-D["options"]["butt_Z1560"]["A1_one_piece"][0]["bounds"][1][1], 1552)
    dim_h(ax, p1[0], p0[0], oy - 14, oy - 12, oy - 12, "%.1f (A1 width, Y)" % D["options"]["butt_Z1560"]["A1_one_piece"][0]["extents"][1], fs=4.4)
    # SIDE view (from +Y): page right = -X (toward the back)
    ox2, oy2 = 200, 205
    for m in [TOR] + ARMS[:2] + HEADL: mview(ax, clip(m, 1480, 1700), 0, 2, ox2, oy2, sc, 0, 1600, GREY, a=0.25, z=2, si=-1)
    mview(ax, COLM, 0, 2, ox2, oy2, sc, 0, 1600, NAVY, a=0.5, z=4, si=-1); mview(ax, EPA, 0, 2, ox2, oy2, sc, 0, 1600, GOLD, a=0.6, z=5, si=-1)
    mview(ax, lap, 0, 2, ox2, oy2, sc, 0, 1600, "#e8a0a0", a=0.25, z=3, si=-1); mview(ax, cow, 0, 2, ox2, oy2, sc, 0, 1600, RED, a=0.35, z=3, si=-1)
    T(ax, ox2 - 40, oy2 + 33, "LEFT SIDE (from +Y). Page right = back (-X).", fontsize=5.0, fontweight="bold")
    T(ax, ox2 - 40, oy2 - 22, "pale red = extra 20 mm lap skirt (E2)", fontsize=3.8, color="#a05050")
    g = mp(ox2, oy2, sc, 0, 1600, si=-1); b = D["options"]["butt_Z1560"]["A1_one_piece"][0]["bounds"]
    q0 = g(b[1][0], 1560); q1 = g(b[0][0], 1560); dim_h(ax, q0[0], q1[0], oy2 - 14, oy2 - 10, oy2 - 10, "%.1f (X)" % (b[1][0] - b[0][0]), fs=4.4)
    q0 = g(b[0][0], 1560); q1 = g(b[0][0], 1640); dim_v(ax, q0[1], q1[1], q0[0] + 8, q0[0], q0[0], "80.0 (Z 1560-1640)", fs=4.0)
    # TOP view (looking down -Z): page up = +X (front), page right = -Y
    ox3, oy3 = 95, 118
    for m in [TOR] + ARMS: mview(ax, clip(m, 1480), 1, 0, ox3, oy3, sc, 0, 0, GREY, a=0.2, z=2, si=-1)
    mview(ax, EPA, 1, 0, ox3, oy3, sc, 0, 0, GOLD, a=0.5, z=5, si=-1); mview(ax, COLM, 1, 0, ox3, oy3, sc, 0, 0, NAVY, a=0.45, z=4, si=-1); mview(ax, cow, 1, 0, ox3, oy3, sc, 0, 0, RED, a=0.3, z=3, si=-1)
    h = mp(ox3, oy3, sc, 0, 0, si=-1); a_, b_ = h([0, 0], [-120, 120]); ax.plot(a_, b_, color="#1f6fb2", lw=0.4, ls=(0, (6, 2, 1, 2))); T(ax, a_[1] + 1, b_[1] - 2, "A2 split plane Y 0", fontsize=3.8, color="#1f6fb2")
    a_, b_ = h([-130, 130], [0, 0]); ax.plot(a_, b_, color="#1f6fb2", lw=0.4, ls=(0, (6, 2, 1, 2))); T(ax, a_[0] + 1, b_[0] + 1.5, "A3 split plane X 0", fontsize=3.8, color="#1f6fb2")
    T(ax, ox3 - 70, oy3 + 36, "TOP (looking down). Page up = front (+X).", fontsize=5.0, fontweight="bold")
    # option table
    rows = []
    for lab, nm in (("butt_Z1560", "E1 butt Z 1560"), ("lap_Z1540", "E2 lap to Z 1540")):
        for opt, on in (("A1_one_piece", "A1 one piece"), ("A2_split_LR_at_Y0", "A2 L/R halves"), ("A3_split_front_back_at_X0", "A3 front/back")):
            for k, pc in enumerate(D["options"][lab][opt]):
                e = pc["extents"]; rows.append((nm if (opt == "A1_one_piece" and k == 0) else "", on if k == 0 else "", "%d" % pc["piece"], "%.0f x %.0f x %.0f" % tuple(e), "yes" if pc["fits_350_bed_axis_aligned"] else "NO", "%d / %d" % (pc["mass_ASA_g"], pc["mass_PA12_g"])))
    y = table(ax, 248, 262, [("LOWER EDGE", 0), ("SPLIT", 30), ("PC", 58), ("EXTENTS X x Y x Z", 66), ("350 BED", 112), ("g ASA / PA12", 132)], rows, fs=4.3)
    ck = D["options"]["butt_Z1560"]["checks_one_piece"]; cs = ck["collar_seat_at_Z1640"]
    y = notes(ax, 248, y - 2, ["CHECKS (scripted, work/shl012_cowl_options_rev06d.json)",
        "Cowl to H2 torso_link: min %.2f mm (3.0 nominal from the 6.0 grow - 3.0 wall; sampled Minkowski" % ck["min_to_H2_torso_mm"], "   hull reads 0.1 under). No surface point inside the torso.",
        "Head (pitch + yaw links): %.1f mm over the FULL H2 limits; %.1f mm inside the soft limits. 0 points inside." % (ck["head_full_H2_limits"]["min_clearance_mm"], ck["head_soft_limits_pitch1_48_yaw55"]["min_clearance_mm"]),
        "Shoulder: pitch + roll links revolved a full turn + 8.0 mm are cut out (r max %.1f). Fixed cowl" % D["shoulder_keepout_L"]["r_max"], "   cannot cover the shoulder: a fixed cap would be hit by the roll link (arm) at every pitch angle.",
        "Collar seat Z 1640: cowl top ring %d mm2 vs collar base %d mm2, overlap only %d mm2 -> needs a" % (cs["cowl_top_ring_area_mm2"], cs["collar_base_area_mm2"], cs["overlap_mm2"]), "   seat (Q-C3). COL-001 B is NOT changed (it waits on the H2 soft limits).",
        "Epaulette vertices inside the cowl wall: %d of %d (butt), %d (lap)." % (ck["epaulette_vertices_inside_cowl_wall"], ck["epaulette_vertices_total"], D["options"]["lap_Z1540"]["checks_one_piece"]["epaulette_vertices_inside_cowl_wall"])], fs=4.3)
    y = notes(ax, 248, y - 2, ["CONSTRUCTION (fixed by the decision log, not chosen here)",
        "ASA FDM 3.0 wall (D2/E1) or MJF PA12. Bolts onto standard mounts (Amend. C2): M3 brass heat-set",
        "inserts + ISO 7380 M3x8 A2 at ~80 pitch (E3, BOM H10). Coat-to-cowl edge %.0f mm -> ~%d inserts." % (json.load(open(R + "work/shl003_coat_split_options_rev06d.json"))["options"]["P-A/F1"]["seam_lengths"]["coat_to_cowl_edge_mm"], json.load(open(R + "work/shl003_coat_split_options_rev06d.json"))["options"]["P-A/F1"]["M3_inserts_coat_to_cowl_at_80"]),
        "STL (option study): cad/SHL-012-rev06d-OPTION-*.stl (10 files, all pass qa/stl_qa)."], fs=4.3)
    boxed(ax, 17, 72, 200, ["QUESTIONS FOR THE PROPRIETOR (no option chosen on this sheet)",
        "Q-C1  Split: A1 one piece (fits a 350 bed), A2 L/R halves, or A3 front/back halves?",
        "Q-C2  Lower edge: E1 butt at Z 1560 on a bonded backing strip, or E2 20 mm lap to Z 1540?",
        "Q-C3  Collar seat: S1 the cowl grows a flat seat flange to the COL-001 B base outline, or S2 a separate",
        "      printed seat ring between cowl and collar? (COL-001 itself stays as it is.)",
        "Q-C4  Shoulder: keep the fixed cowl with side openings (A, epaulette + sleeve cap hide the edge), or add",
        "      B, a cap that rides on the shoulder pitch link (r 97 outline)? B is a MOVING part, so under the",
        "      materials rule it would be faceted polycarbonate + TPU, with a slot for the arm roll range.",
        "Q-C5  Epaulette boards: bolt to the cowl (2x M3 inserts each) or to the sleeve cap?"], fs=4.5)
    title06d(ax, W, "SHL-012 (options A1/A2/A3, B outline)", "Yoke cowl over the H2 torso top", "ASA FDM 3.0 wall or MJF PA12 (D2)", "1 set (option dependent)", "GRO-MS-101", scale="1:4")
    save(fig, O + "GRO-MS-101-revA-SHL-012-yoke-cowl-OPTIONS")

def sheet102():
    D = json.load(open(R + "work/shl003_coat_split_options_rev06d.json")); fig, ax = sheet(W, H); sc = 1 / 8.0
    T(ax, 15, H - 20, "GRO-MS-102 Rev A  SHL-003 COAT PANEL SPLIT - OPTION STUDY (tiers P-A / P-B, front seam F1 / F2, badge cut-out, armhole candidates)   SCALE 1:8", fontsize=9.2, fontweight="bold")
    T(ax, 15, H - 27, "New in Rev 06d (Dec 7, 2026 CST). Decision log open item 2 (E2 split to a 350 x 350 bed; E3 joins; C3 glass badge). Shell = ENV_003 minus 3.0 wall, trimmed at Z 1560 (cowl above). Script: scripts/build_coat_split_rev06d.py.", fontsize=5.0, color="#8a5a00")
    PP = np.load(R + "work/scratch/piping_pts.npz") if os.path.exists(R + "work/scratch/piping_pts.npz") else None
    views = [("FRONT P-A (from +X)", 1, 2, 55, 1, "P-A", False), ("FRONT P-B (from +X)", 1, 2, 130, 1, "P-B", False), ("BACK (from -X), both", 1, 2, 205, -1, None, True), ("LEFT SIDE (from +Y)", 0, 2, 270, -1, None, False)]
    zt = {"P-A": D["options"]["P-A/F1"], "P-B": D["options"]["P-B/F1"]}
    TIERS = {"P-A": [551.2, 830.0, 1110.0, 1345.0, 1560.0], "P-B": [551.2, 870.0, 1190.0, 1360.0, 1560.0]}
    cm = clip(COAT, 551.2, 1560.0)
    for title_, i, j, ox, si, tn, back in views:
        oy = 85; f = mp(ox, oy, sc, 0, 551.2, si=(-si if i == 1 else si))
        if i == 1 and not back: mview(ax, cm, 1, 2, ox, oy, sc, 0, 551.2, "0.85", a=0.6, z=2, si=-1)
        elif i == 1 and back: mview(ax, cm, 1, 2, ox, oy, sc, 0, 551.2, "0.85", a=0.6, z=2, si=1); f = mp(ox, oy, sc, 0, 551.2, si=1)
        else: mview(ax, cm, 0, 2, ox, oy, sc, 0, 551.2, "0.85", a=0.6, z=2, si=-1); f = mp(ox, oy, sc, 0, 551.2, si=-1)
        if PP is not None:
            for k, col in (("front", GOLD), ("common", GOLD), ("side", GOLD), ("back", GOLD), ("seam", "#1fa0b0"), ("bseam", "#b01fa0")):
                v = PP[k]; v = v[(v[:, 2] <= 1560) & (v[:, 2] >= 551)]
                sel = (v[:, 0] > 0) if (i == 1 and not back) else ((v[:, 0] < 0) if back else (v[:, 1] > 0))
                a_, b_ = f(v[sel, i], v[sel, 2]); ax.scatter(a_, b_, s=0.05, c=col, zorder=4, linewidths=0)
        T(ax, ox - 33, oy + 140, title_, fontsize=4.8, fontweight="bold")
        tiers = [TIERS[tn]] if tn else [TIERS["P-A"], TIERS["P-B"]]
        for k, Z in enumerate(tiers):
            col = "#c0392b" if (tn == "P-A" or (tn is None and k == 0)) else "#1f6fb2"
            for z in Z[1:-1]:
                sec = COAT.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1]); v = sec.vertices
                u = v[:, i]; lo, hi = (u.min(), u.max()) if i == 1 else ((v[:, 0][v[:, 1] > -1].min(), v[:, 0].max()))
                a_, b_ = f([lo, hi], [z, z]); ax.plot(a_, b_, color=col, lw=0.6, zorder=6)
                if i == 0 or back: T(ax, a_[1] + (1.5 if a_[1] >= a_[0] else -1.5), b_[1], "%.0f" % z, fontsize=3.6, color=col, va="center", ha="left" if a_[1] >= a_[0] else "right")
            a_, b_ = f([-300, 300] if i == 1 else [-200, 200], [1560, 1560]); ax.plot(a_, b_, color="#555", lw=0.3, ls=(0, (4, 2)), zorder=6)
        if i == 1 and not back:
            for yf, col, lab in ((-65.0, "#c0392b", "F1 Y-65"), (0.0, "#1f6fb2", "F2 Y0")):
                a_, b_ = f([yf, yf], [551.2, 1560]); ax.plot(a_, b_, color=col, lw=0.5, ls="-" if yf < 0 else (0, (3, 1.5)), zorder=6); T(ax, a_[0], b_[1] + 2, lab, fontsize=3.6, color=col, ha="center")
            c = D["badge"]["centre"]; a_, b_ = f(c[1], c[2]); ax.add_patch(Circle((a_, b_), D["badge"]["rim_dia"] / 2 * sc, fc="none", ec="purple", lw=0.6, zorder=7)); T(ax, a_ - 7, b_ + 7, "badge", fontsize=3.6, color="purple")
        if back:
            a_, b_ = f([0, 0], [551.2, 1560]); ax.plot(a_, b_, color="k", lw=0.5, zorder=6); T(ax, a_[0], b_[1] + 2, "centre back Y0", fontsize=3.6, ha="center")
        if i == 0:
            a_, b_ = f([0, 0], [551.2, 1560]); ax.plot(a_, b_, color="k", lw=0.5, zorder=6); T(ax, a_[0], b_[1] + 2, "side seam X0", fontsize=3.6, ha="center")
            # armhole candidates: the upper-arm envelope ENV_004 (points with Z > 1380, inboard half Y < 250) projected on the side plane, hull, offset +8 (AH-1) / +20 (AH-2)
            import shapely.geometry as sgm
            AV = load(FIG + "ENV_004_ARM_L.stl").vertices; AV = AV[(AV[:, 2] > 1380) & (AV[:, 1] < 250)]
            hull = sgm.MultiPoint(AV[:, [0, 2]].tolist()).convex_hull
            for off, col, lab in ((8.0, "#2e8b57", "AH-1 = arm env. + 8"), (20.0, "#8b5a2b", "AH-2 = arm env. + 20")):
                pg = hull.buffer(off); xy = np.array(pg.exterior.coords); a_, b_ = f(xy[:, 0], xy[:, 1])
                ax.plot(a_, b_, color=col, lw=0.5, zorder=7, ls="-" if off < 10 else (0, (3, 1.5))); T(ax, a_.min() - 1, b_.min() - (3 if off > 10 else 0), lab, fontsize=3.4, color=col, ha="right")
            # rail lugs and ring (frame interface) for reference
            for z, lab in ((1192.8, "ring Z 1189.8-1195.8"), (1300, "rail lug Z 1300"), (1400, "rail lug Z 1400")):
                a_, b_ = f(-150, z); ax.plot([a_ - 2, a_ + 2], [b_, b_], color="k", lw=0.6, zorder=8); T(ax, a_ + 3, b_, lab, fontsize=3.2, va="center")
    # panel table (P-A / F1) and option summary
    rows = [(p["panel"], "%.0f-%.0f" % tuple(p["z"]), "%.0f x %.0f x %.0f" % tuple(p["extents"]), "yes" if p["fits_350"] else "NO", p["mass_ASA_g"], ("badge %.1f" % p["badge_rim_to_nearest_seam_mm"]) if p["badge_cutout"] else "") for p in D["options"]["P-A/F1"]["panels"]]
    y = table(ax, 300, 262, [("PANEL (P-A / F1)", 0), ("Z", 30), ("EXTENTS X x Y x Z", 48), ("350", 80), ("g ASA", 88), ("NOTE", 99)], rows, fs=3.6)
    sm = []
    for k in ("P-A/F1", "P-A/F2", "P-B/F1", "P-B/F2"):
        o = D["options"][k]; bd = [p for p in o["panels"] if p["badge_cutout"]]
        sm.append((k, o["n_panels"], "yes" if o["all_fit_350"] else "NO", o["total_panel_seam_mm"], o["M3_inserts_if_every_seam_removable_at_80"], "%.1f" % bd[0]["badge_rim_to_nearest_seam_mm"] if bd else "-"))
    y = table(ax, 300, y - 3, [("OPTION", 0), ("PANELS", 20), ("ALL FIT", 34), ("SEAM mm", 48), ("M3 @80*", 66), ("BADGE-SEAM", 82)], sm, fs=3.6)
    y = notes(ax, 300, y - 1, ["NOTES",
        "Shell mass %.2f kg ASA / %.2f kg PA12 (3.0 wall, Z 551.2-1560, no armhole or badge cut)." % (D["shell_mass_ASA_kg"], D["shell_mass_PA12_kg"]),
        "* if every seam is removable (E3: inserts + ISO 7380 M3x8 at ~80); bonded seams need none.",
        "Joins per E3: bonded backing strips (Plexus MA300 / 3M DP8005) + M3 inserts on removable seams.",
        "P-B puts a tier seam at Z 1190, at the frame ring (Z 1189.8-1195.8) where the 12 ring lugs",
        "   SHL-003-LUG B bond: lugs would land on the seam backing strip (Q-P1). P-A seams clear",
        "   the ring and the rail lugs (Z 1285-1315, 1385-1415).",
        "BADGE-SEAM = badge rim to nearest seam, mm. Badge cut-out (glass badge T5, C3): rim dia 95 from CAD, centre",
        "   X 149 Y +99 Z 1424 (wearer's left chest). It sits in panel T4-FL in every option; no seam crosses it.",
        "Armhole: NOT cut. AH-1 / AH-2 are candidates only; the shoulder sweep re-run waits on the",
        "   chosen armhole (left alone in Rev 06d). Rail lugs SHL-003 stay on HOLD.",
        "STL: cad/SHL-003-rev06d-OPTION-PA-F1-*.stl and -PB-F1-*.stl (32 files, all pass stl_qa)."], fs=3.6)
    boxed(ax, 17, 62, 228, ["QUESTIONS FOR THE PROPRIETOR (no option chosen on this sheet)",
        "Q-P1  Tiers: P-A (look-led: traced waist seam Z 1110, Z 830, Z 1345) or P-B (frame-led: Z 870, 1190, 1360)?",
        "Q-P2  Front seam: F1 on the double-breasted edge piping Y -65 (hidden), or F2 centre front Y 0?",
        "Q-P3  Which seams are removable (screwed) and which are bonded? (Service access to the frame.)",
        "Q-P4  Armhole: AH-1 (arm envelope + 8) or AH-2 (+ 20), or another outline? Needed before the shoulder re-run.",
        "Q-P5  Badge mount: from the front with the gold rim clamping the shell, or from behind on a printed ring?",
        "Q-P6  Bed: stay with 350 x 350 x 350 (E2) or use a larger MJF PA12 bed (fewer, bigger panels)?"], fs=4.3)
    title06d(ax, W, "SHL-003 panels (options P-A/P-B x F1/F2)", "Coat panel split, closed front (A1)", "ASA FDM 3.0 wall or MJF PA12 (D2)", "16 panels + cowl + collar", "GRO-MS-102", scale="1:8")
    save(fig, O + "GRO-MS-102-revA-SHL-003-coat-panel-split-OPTIONS")

def sheet103():
    D = json.load(open(R + "work/clamp_bands_rev06d.json")); fig, ax = sheet(W, H)
    T(ax, 15, H - 20, "GRO-MS-103 Rev A  CLAMP BANDS CB-UA / CB-FA / CB-TH / CB-SH (sleeves + trousers, B6) - OPTION STUDY   SECTIONS 1:2, KEY 1:12", fontsize=9.2, fontweight="bold")
    T(ax, 15, H - 27, "New in Rev 06d (Dec 7, 2026 CST). Decision log open item 3. Bands clamp the H2 links (no robot holes, B6); the printed sleeve / trouser shells bolt to the bands. Script: scripts/build_clamp_bands_rev06d.py. Left side shown; right = mirror (A4a).", fontsize=5.0, color="#8a5a00")
    # key figure: H2 left-side links, front view 1:12
    sk = 1 / 12.0; ox, oy = 40, 70; f = mp(ox, oy, sk, 0, 0, si=-1)
    for n in ("torso_link", "pelvis", "left_shoulder_pitch_link", "left_shoulder_roll_link", "left_shoulder_yaw_link", "left_elbow_link", "left_wrist_roll_link", "left_wrist_pitch_link", "left_wrist_yaw_link",
              "left_hip_pitch_link", "left_hip_roll_link", "left_hip_yaw_link", "left_knee_link", "left_ankle_pitch_link", "head_pitch_link", "head_yaw_link"):
        mview(ax, load(INT + n + ".stl"), 1, 2, ox, oy, sk, 0, 0, GREY, a=0.35, z=2, si=-1)
    T(ax, ox - 25, oy + 165, "KEY: H2 zero pose, front, 1:12", fontsize=4.8, fontweight="bold")
    for nm, o in D["stations"].items():
        p = o["station_point_mm"]; a_, b_ = f(p[1], p[2]); ax.plot(a_, b_, "o", ms=3, mfc="none", mec="#c0392b", zorder=8); T(ax, a_ - 4, b_, nm.split()[0], fontsize=4.2, color="#c0392b", ha="right", va="center")
    # sections at 1:1.5
    ss = 1 / 2.0; xs = [128, 200, 272, 348]
    for (nm, o), x0 in zip(D["stations"].items(), xs):
        y0 = 205; uv = np.array(o["section_hull_uv"]); import shapely.geometry as sgm
        hull = sgm.Polygon(uv)
        for poly, fc, ec, lab in ((hull.buffer(2.0 + 4.0, join_style=1), "#f3d9a6", "k", "band"), (hull.buffer(2.0, join_style=1), "#9ad19a", "#2e8b57", "TPU"), (hull, "0.7", "k", "link")):
            xy = np.array(poly.exterior.coords) * ss + [x0, y0]; ax.add_patch(Polygon(xy, closed=True, fc=fc, ec=ec, lw=0.4, zorder=4 if lab == "band" else (5 if lab == "TPU" else 6)))
        l3 = hull.buffer(3.0 + 4.0, join_style=1); xy = np.array(l3.exterior.coords) * ss + [x0, y0]; ax.plot(xy[:, 0], xy[:, 1], color="#1f6fb2", lw=0.4, ls=(0, (3, 1.5)), zorder=7)
        bo = hull.buffer(6.0, join_style=1).bounds
        # C1 split plane + ears (2x M4), shown on the u axis
        ax.plot([x0 + bo[0] * ss - 9, x0 + bo[2] * ss + 9], [y0, y0], color="#c0392b", lw=0.4, ls=(0, (6, 2, 1, 2)), zorder=8)
        for sx in (bo[0], bo[2]):
            ex = x0 + (sx + (-6 if sx < 0 else 6)) * ss; ax.add_patch(Rectangle((ex - 5 * ss, y0 - 5 * ss), 10 * ss, 10 * ss, fc="#f3d9a6", ec="k", lw=0.3, zorder=4)); ax.add_patch(Circle((ex, y0), 2.25 * ss, fc="white", ec="k", lw=0.3, zorder=9))
        # sleeve mount bosses (3x M3 insert at 120 deg) on the band OD
        for ang in (90, 210, 330):
            r_ = max(bo[2] - bo[0], bo[3] - bo[1]) / 2; cx, cy = x0 + np.cos(np.radians(ang)) * r_ * ss, y0 + np.sin(np.radians(ang)) * r_ * ss
            ax.add_patch(Circle((cx, cy), 3.0 * ss, fc="white", ec="#8a5a00", lw=0.4, zorder=9))
        L2 = o["liner_options"]["2.0"]; L3 = o["liner_options"]["3.0"]
        T(ax, x0 - 30, y0 + 40, nm, fontsize=5.2, fontweight="bold"); T(ax, x0 - 30, y0 + 35, "on %s" % o["link"], fontsize=3.8)
        nn = list(o["zero_pose_min_to_other_links_mm"].items())[0]
        notes(ax, x0 - 30, y0 - 34, ["%s" % nm.split()[0], "link hull %.0f x %.0f, perim. %.0f" % (o["link_section_hull_extent_mm"][0], o["link_section_hull_extent_mm"][1], o["link_section_perimeter_mm"]),
            "ID/OD liner 2.0: %.0fx%.0f / %.0fx%.0f" % tuple(L2["band_ID_extent_mm"] + L2["band_OD_extent_mm"]), "ID/OD liner 3.0: %.0fx%.0f / %.0fx%.0f" % tuple(L3["band_ID_extent_mm"] + L3["band_OD_extent_mm"]),
            "%.0f g ASA band, %.0f g TPU (2.0)" % (L2["band_mass_ASA_g"], L2["liner_mass_TPU_g"]), "edge to joints %.0f / %.0f" % (o["band_edge_to_proximal_joint_mm"], o["band_edge_to_distal_joint_mm"]),
            "nearest link (0 pose): %.1f" % nn[1], "  (%s)" % nn[0].replace("left_", ""), "carries: " + o["carries"].split(" (")[0]], fs=3.6)
    T(ax, 110, 258, "Legend: grey = H2 link section (convex hull); green = TPU liner 2.0 (blue dashed = band OD with 3.0 liner); tan = printed band 4.0 wall, width %.0f; red dash-dot = C1 split plane with 2 ears (M4); brown circles = sleeve mount bosses (M3 insert, 3 at 120 deg)." % D["band_width_mm"], fontsize=4.2)
    notes(ax, 110, 128, ["CONSTRUCTION (fixed by the decision log)",
        "B6: sleeves and trousers clamp to the H2 links with printed, TPU-lined bands; no robot holes. Sleeves split at shoulder + elbow,",
        "   trousers at the knee (E2); fabric gussets at armscye, elbow, knee, waist (BOM F1).",
        "Band: printed ASA (D2) or MJF PA12, 4.0 wall (E1 collar / skin value used as the proposal - see Q-B1). Liner: TPU.",
        "Sleeve / trouser shell bolts to the band bosses: M3 brass heat-set insert + ISO 7380 M3x8 A2 (E3, standard mount, Amend. C2).",
        "C1 clamp screws (proposal): ISO 4762 M4 A2-70 + ISO 10511 nyloc, 2 per band (D5 metric A2-70).",
        "Clearance figures are ZERO POSE only (nearest other link). A joint sweep per band is needed once a station is chosen;",
        "   the elbow and knee flex move the adjacent link toward CB-UA (13 mm) and CB-TH (17 mm). Not run in Rev 06d.",
        "STL (option study): cad/CB-*-L-rev06d-OPTION-band-liner2.stl + -TPU-liner2.stl (8 files, all pass stl_qa)."], fs=4.0)
    boxed(ax, 17, 62, 228, ["QUESTIONS FOR THE PROPRIETOR (no option chosen on this sheet)",
        "Q-B1  Liner: TPU 2.0 or 3.0 mm? Band wall 4.0 (as the collar, E1) or 3.0 (as the shells)?",
        "Q-B2  Band style: C1 two-half clamshell (2x M4 + nyloc), or C2 hinge + 1 screw (MJF PA12 only)?",
        "Q-B3  Forearm: the coat sleeve covers the forearm to the cuff (Z 909-1029, A5), but Amendment C2 makes forearm",
        "      shells faceted polycarbonate. Is the lower sleeve ASA (coat), or is the forearm a PC shell with the sleeve",
        "      ending at the elbow? CB-FA is drawn for either; what it carries depends on this answer.",
        "Q-B4  Sleeves move with the arm. Do they count as 'coat' (printed ASA / PA12) or as 'moving parts' (PC + TPU)?",
        "Q-B5  Stations: keep CB-UA / FA / TH / SH where drawn (mid-link), or move them after the joint sweep?"], fs=4.3)
    title06d(ax, W, "CB-UA / CB-FA / CB-TH / CB-SH (-L, -R)", "Clamp bands, TPU lined", "ASA or MJF PA12 band + TPU liner", "8 bands + 8 liners (option)", "GRO-MS-103", scale="1:2 / 1:12")
    save(fig, O + "GRO-MS-103-revA-clamp-bands-sleeves-trousers-OPTIONS")
def sheet104():
    D = json.load(open(R + "work/core001_envelope_rev06d.json")); env = load(R + "cad/CORE-001-rev06d-DEFERRED-space-claim-envelope.stl"); fig, ax = sheet(W, H); sc = 0.25
    T(ax, 15, H - 20, "GRO-MS-104 Rev A  CORE-001 CORE PANEL - DEFERRED (A2a): SPACE CLAIM AND MOUNT OPTIONS ONLY   SCALE 1:4", fontsize=9.2, fontweight="bold")
    T(ax, 15, H - 27, "New in Rev 06d (Dec 7, 2026 CST). Not built in build 1 (BOM qty 0). Recorded so an open-front variant can pick it up. Script: scripts/build_core001_rev06d.py.", fontsize=5.0, color="#8a5a00")
    ox, oy = 85, 125; f = mp(ox, oy, sc, 0, 1250, si=-1)
    mview(ax, clip(TOR, 1200, 1500), 1, 2, ox, oy, sc, 0, 1250, GREY, a=0.3, z=2, si=-1); mview(ax, clip(COAT, 1200, 1500, xmin=0), 1, 2, ox, oy, sc, 0, 1250, "0.9", a=0.35, z=1, si=-1)
    mview(ax, env, 1, 2, ox, oy, sc, 0, 1250, RED, a=0.35, z=3, si=-1); T(ax, ox - 60, oy + 72, "FRONT (from +X), coat ghosted. Page right = wearer's right.", fontsize=5.0, fontweight="bold")
    b = D["envelope_bounds"]; p0 = f(b[1][1], 1250); p1 = f(b[0][1], 1250); dim_h(ax, p0[0], p1[0], oy - 8, oy, oy, "160 (Y -80..+80)", fs=4.6)
    q0 = f(80, 1250); q1 = f(80, 1440); dim_v(ax, q0[1], q1[1], q0[0] - 8, q0[0], q0[0], "190 (Z 1250-1440)", fs=4.6)
    # side section at Y 0
    ox2, oy2 = 190, 125; g = mp(ox2, oy2, sc, 200, 1250, si=-1)
    for m, col, a in ((TOR, GREY, 0.45), (COAT, "0.85", 0.5), (env, RED, 0.45)):
        sec = m.section(plane_origin=[0, 0.01, 0], plane_normal=[0, 1, 0])
        if sec is None: continue
        for e in sec.discrete:
            if m is not env:
                k = (e[:, 2] > 1180) & (e[:, 2] < 1500); e = np.where(k[:, None], e, np.nan)
            if len(e) < 2: continue
            a_, b_ = g(e[:, 0], e[:, 2]); ax.plot(a_, b_, color=col if m is not COAT else "0.4", lw=0.6 if m is env else 0.4, zorder=4)
    T(ax, ox2 - 5, oy2 + 72, "SECTION Y 0 (from +Y). Page right = back (-X).", fontsize=5.0, fontweight="bold"); T(ax, ox2 - 5, oy2 + 67, "grey = H2 torso_link; dark = coat envelope; red = space claim", fontsize=3.8)
    dep = D["free_depth_X_mm_by_Z_then_Y"]; rows = [(z,) + tuple(("%.1f" % v) if v is not None else "-" for v in r.values()) for z, r in dep.items()]
    y = table(ax, 20, 262 - 2, [("Z", 0), ("Y -60", 14), ("Y -30", 28), ("Y 0", 42), ("Y +30", 56), ("Y +60", 70)], rows, fs=4.3); T(ax, 20, y - 1, "Free depth in X (mm) inside the space claim (3.0 clearance to H2 and to the coat inner wall built in).", fontsize=4.0)
    notes(ax, 268, 200, ["WHAT IS FIXED (decision log)",
        "A2 / A2a: core panel hidden behind the closed front; DEFERRED, not built in build 1 (BOM P8 qty 0).",
        "Amend. C2: the chest-core window WIN-001 is real glass (rigid, non-moving) and goes with CORE-001 (BOM S3, qty 0).",
        "Amend. C3: the crystal-body yin-yang (centre chest) stays under the coat and is not visible.",
        "Panel carrier, if ever made: printed ASA / MJF PA12, bolted on standard mounts (M3 inserts + ISO 7380 M3x8).",
        "Envelope %.0f x %.0f x %.0f mm (X x Y x Z), %.0f cm3. No mount, size or window cut is chosen here." % (b[1][0] - b[0][0], b[1][1] - b[0][1], b[1][2] - b[0][2], D["envelope_volume_cm3"])], fs=4.2)
    notes(ax, 268, 150, ["MOUNT OPTIONS (drawn as text; none chosen)",
        "M-a  On the coat front inner face: printed bosses + M3 inserts. Only works with an open-front coat variant.",
        "M-b  Bracket from the frame ring front half FIT-TRS-002-F using its EXISTING coat-lug holes (dia 5.5): no new holes",
        "     and no change to the released part. Shares a bolt with a ring lug, so the stack length changes (needs a check).",
        "M-c  Strap / clamp to the H2 torso (no robot holes, B6 style)."], fs=4.2)
    boxed(ax, 17, 62, 228, ["QUESTIONS FOR THE PROPRIETOR",
        "Q-K1  Keep CORE-001 deferred (A2a) with this space claim recorded? (No action needed for build 1.)",
        "Q-K2  If an open-front variant is ever wanted: mount M-a, M-b or M-c, and the window WIN-001 size?"], fs=4.5)
    T(ax, 20, 85, "STL: cad/CORE-001-rev06d-DEFERRED-space-claim-envelope.stl (space claim, not a part; passes stl_qa).", fontsize=4.2)
    title06d(ax, W, "CORE-001 (DEFERRED) + WIN-001 (DEFERRED)", "Core panel space claim", "ASA / PA12 carrier; glass window (C2)", "0 (deferred, A2a)", "GRO-MS-104", scale="1:4")
    save(fig, O + "GRO-MS-104-revA-CORE-001-core-panel-DEFERRED-space-claim")
if __name__ == "__main__":
    which = sys.argv[1:] or ["101", "102", "103", "104"]
    for w in which: globals()["sheet" + w]()
    print("sheets", which)
