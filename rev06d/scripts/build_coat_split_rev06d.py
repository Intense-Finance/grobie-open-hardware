# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0.txt).
# (The older dual-licence note below is kept unchanged; for this repository the code is GPL-3.0-only.)
# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06d - SHL-003 coat panel split, OPTION STUDY (not a release).
# Shell = coat envelope ENV_003 (provisional surface, A1 closed front) minus the same surface offset 3.0 mm inward (D2/E1 wall), open at the hem,
# trimmed at Z 1560 (above it = cowl SHL-012, decision log H3). No armhole, no neck cut, no badge cut-out are made in the solid: they are drawn as options.
# Two tier options x two front-seam options. Every panel is checked against a 350 x 350 x 350 bed (E2), axis-aligned (conservative).
#   Tiers P-A (look-led): Z 551.2 | 830 | 1110 (traced front waist seam) | 1345 (top of the traced front seams) | 1560
#   Tiers P-B (frame-led): Z 551.2 | 870 | 1190 (frame ring FIT-TRS-002 top face Z 1195.8 is 5.8 above: lugs land on the seam backing strip) | 1360 (below the badge) | 1560
#   Front seam F1: on the double-breasted front-edge piping, Y = -65 (hidden under the piping + overlap).  F2: centre front, Y = 0.
#   Side seam: plane X = 0 (under the arm; the arm/shoulder axis is at X ~ 0). Back seam: centre back Y = 0 (Bard back seam CBK).
import sys, json, numpy as np, trimesh, manifold3d as mf
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop/rev06d/scripts"); from r6d_common import *
WALL, ZHEM, ZTOP = 3.0, 551.2, 1560.0
E = load(FIG + "ENV_003_COAT_TORSO.stl"); E.merge_vertices(); E.fix_normals()
vn = E.vertex_normals; IV = E.vertices - WALL * vn
IV[IV[:, 2] < ZHEM + 6.0, 2] -= 40.0          # open the hem: drop the inner bottom cap below the outer one
INNER = trimesh.Trimesh(IV, E.faces, process=False)
SH = to_mf(E) - to_mf(INNER); SH = SH ^ box((-400, -400, ZHEM - 1), (400, 400, ZTOP))
full = from_mf(SH)
TIERS = {"P-A": [ZHEM, 830.0, 1110.0, 1345.0, ZTOP], "P-B": [ZHEM, 870.0, 1190.0, 1360.0, ZTOP]}
FRONT = {"F1": -65.0, "F2": 0.0}
BADGE = dict(centre=[149.3, 99.0, 1424.0], rim_dia=95.0, field=[76, 63], note="from DET_LOG_yinyang_ring (CAD), upper-left chest (C3)")
res = {"wall_mm": WALL, "shell_volume_cm3": round(full.volume / 1000, 1), "shell_mass_ASA_kg": round(full.volume / 1e6 * 1.07, 2), "shell_mass_PA12_kg": round(full.volume / 1e6 * 1.01, 2),
       "badge": BADGE, "options": {}}
for tn, Z in TIERS.items():
    for fn, yf in FRONT.items():
        key = "%s/%s" % (tn, fn); panels = []
        for t in range(len(Z) - 1):
            z0, z1 = Z[t], Z[t + 1]; tier = "T%d" % (t + 1)
            regions = {"FL": ((0, yf, z0), (400, 400, z1)), "FR": ((0, -400, z0), (400, yf, z1)), "BL": ((-400, 0, z0), (0, 400, z1)), "BR": ((-400, -400, z0), (0, 0, z1))}
            for rn, (lo, hi) in regions.items():
                P = SH ^ box(lo, hi); m = from_mf(P)
                if len(m.faces) == 0: continue
                ext = (m.bounds[1] - m.bounds[0]).round(1).tolist(); pid = "SHL-003-%s-%s" % (tier, rn)
                c = np.array(BADGE["centre"]); has_badge = bool(rn == "FL" and z0 < c[2] < z1 and lo[1] < c[1] < hi[1])
                badge_clear = None
                if has_badge: badge_clear = round(float(min(c[2] - BADGE["rim_dia"] / 2 - z0, z1 - c[2] - BADGE["rim_dia"] / 2, c[1] - BADGE["rim_dia"] / 2 - yf)), 1)
                panels.append(dict(panel=pid, z=[z0, z1], bounds=m.bounds.round(1).tolist(), extents=ext, fits_350=fits_bed(ext), mass_ASA_g=round(m.volume / 1000 * 1.07), badge_cutout=has_badge,
                                   badge_rim_to_nearest_seam_mm=badge_clear))
                if tn == "P-A" and fn == "F1": save_stl(m, R + "cad/SHL-003-rev06d-OPTION-PA-F1-%s-%s.stl" % (tier, rn), "SHL-003 %s %s P-A F1" % (tier, rn))
                if tn == "P-B" and fn == "F1": save_stl(m, R + "cad/SHL-003-rev06d-OPTION-PB-F1-%s-%s.stl" % (tier, rn), "SHL-003 %s %s P-B F1" % (tier, rn))
        # seam lengths (for the insert estimate on removable seams at ~80 mm pitch, E3)
        def sec_len(z):
            s = E.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1]); return float(s.length) if s is not None else 0.0
        hor = sum(sec_len(z) for z in Z[1:-1]); top = sec_len(ZTOP - 0.5)
        zz = np.linspace(ZHEM + 1, ZTOP - 1, 60); vert = 0.0
        for plane in ((np.array([0, 0, 0.0]), np.array([1, 0, 0.0])), (np.array([0, yf, 0.0]), np.array([0, 1, 0.0])), (np.array([0, 0, 0.0]), np.array([0, 1, 0.0]))):
            s = E.section(plane_origin=plane[0], plane_normal=plane[1])
            if s is not None:
                v = s.vertices; vert += 0.0 if plane[1][0] else 0.0
        # vertical seam length ~ the coat silhouette height along each vertical seam (2 side + front + back) on the profile
        def vlen(axis_origin, axis_n, keep):
            s = E.section(plane_origin=axis_origin, plane_normal=axis_n)
            if s is None: return 0.0
            L = 0.0
            for e in s.discrete:
                d = np.linalg.norm(np.diff(e, axis=0), axis=1); mid = (e[1:] + e[:-1]) / 2; ok = keep(mid) & (mid[:, 2] < ZTOP) & (mid[:, 2] > ZHEM + 1); L += float(d[ok].sum())
            return L
        side = vlen([0, 0, 0], [1, 0, 0], lambda p: np.abs(p[:, 1]) > 50)      # both side seams
        front = vlen([0, yf, 0], [0, 1, 0], lambda p: p[:, 0] > 0); back = vlen([0, 0, 0], [0, 1, 0], lambda p: p[:, 0] < 0)
        L = dict(horizontal_tier_seams_mm=round(hor), side_seams_mm=round(side), front_seam_mm=round(front), back_seam_mm=round(back), coat_to_cowl_edge_mm=round(top))
        tot = sum(v for k, v in L.items() if k != "coat_to_cowl_edge_mm")
        res["options"][key] = dict(panels=panels, n_panels=len(panels), all_fit_350=all(p["fits_350"] for p in panels), seam_lengths=L, total_panel_seam_mm=round(tot),
                                   M3_inserts_if_every_seam_removable_at_80=int(np.ceil(tot / 80.0)) * 1, M3_inserts_coat_to_cowl_at_80=int(np.ceil(top / 80.0)))
json.dump(res, open(R + "work/shl003_coat_split_options_rev06d.json", "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "options"}))
for k, o in res["options"].items():
    print(k, o["n_panels"], "all fit:", o["all_fit_350"], o["seam_lengths"], o["M3_inserts_if_every_seam_removable_at_80"], [(p["panel"], p["extents"]) for p in o["panels"] if not p["fits_350"]], [(p["panel"], p["badge_rim_to_nearest_seam_mm"]) for p in o["panels"] if p["badge_cutout"]])
