# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0.txt).
# (The older dual-licence note below is kept unchanged; for this repository the code is GPL-3.0-only.)
# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06d - sleeve / trouser CLAMP BANDS (B6), OPTION STUDY (not a release).
# For each band station: section of the H2 link mesh (URDF zero pose x1.0260, Internals Rev 00) perpendicular to the link axis, its convex hull,
# then the TPU liner (t_liner) and the printed band (t_band) as outward offsets of that hull. Band width w. Nothing is drilled in the robot (B6: no robot holes).
# Options drawn on sheet GRO-MS-103: liner 2.0 or 3.0 mm TPU; band style C1 two-half clamshell (2x ISO 4762 M4 + ISO 10511 nyloc, ears outboard) or C2 hinge + 1 screw (MJF PA12 only).
import sys, json, numpy as np, trimesh, shapely.geometry as sg
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop/rev06d/scripts"); from r6d_common import *
T_BAND, W_BAND = 4.0, 30.0
def jc(n): return np.array(J[n]["centre_mm"])
ST = {  # name: (link, axis point A (joint above / proximal), axis point B (joint below / distal), fraction along A->B, what it carries)
    "CB-UA upper arm":  ("left_shoulder_yaw_link", jc("left_shoulder_yaw_joint"), jc("left_elbow_joint"), 0.45, "upper sleeve SHL-004 (shoulder->elbow)"),
    "CB-FA forearm":    ("left_elbow_link", jc("left_elbow_joint"), jc("left_wrist_roll_joint"), 0.55, "lower sleeve SHL-004 (elbow->cuff) - see question Q-CB2"),
    "CB-TH thigh":      ("left_hip_yaw_link", jc("left_hip_yaw_joint"), jc("left_knee_joint"), 0.80, "upper trouser SHL-008 (coat hem -> knee)"),
    "CB-SH shin":       ("left_knee_link", jc("left_knee_joint"), jc("left_ankle_pitch_joint"), 0.45, "lower trouser SHL-008 (knee -> Z 108)")}
res = {"band_wall_mm": T_BAND, "band_width_mm": W_BAND, "stations": {}, "note": "left side computed; right = mirror about Y 0 (A4a rule)"}
for nm, (link, A, B, f, carries) in ST.items():
    m = load(INT + link + ".stl"); ax = (B - A) / np.linalg.norm(B - A); P0 = A + f * (B - A)
    s = m.section(plane_origin=P0, plane_normal=ax)
    pts3 = s.vertices; e1 = np.cross(ax, [0, 0, 1.0]) if abs(ax[2]) < 0.9 else np.cross(ax, [1.0, 0, 0]); e1 /= np.linalg.norm(e1); e2 = np.cross(ax, e1)
    uv = np.c_[(pts3 - P0) @ e1, (pts3 - P0) @ e2]; hull = sg.MultiPoint(uv.tolist()).convex_hull
    # band must stay clear of the joints: distance from the band edges (+-w/2) to the two joint centres along the axis
    L = float(np.linalg.norm(B - A)); d_prox = f * L - W_BAND / 2; d_dist = (1 - f) * L - W_BAND / 2
    o = {"link": link, "station_point_mm": P0.round(1).tolist(), "axis": ax.round(3).tolist(), "carries": carries,
         "link_section_hull_extent_mm": [round(hull.bounds[2] - hull.bounds[0], 1), round(hull.bounds[3] - hull.bounds[1], 1)], "link_section_perimeter_mm": round(hull.length, 1),
         "band_edge_to_proximal_joint_mm": round(d_prox, 1), "band_edge_to_distal_joint_mm": round(d_dist, 1), "liner_options": {}}
    for tl in (2.0, 3.0):
        li = hull.buffer(tl, join_style=1); bo = li.buffer(T_BAND, join_style=1)
        o["liner_options"]["%.1f" % tl] = {"band_ID_extent_mm": [round(li.bounds[2] - li.bounds[0], 1), round(li.bounds[3] - li.bounds[1], 1)], "band_OD_extent_mm": [round(bo.bounds[2] - bo.bounds[0], 1), round(bo.bounds[3] - bo.bounds[1], 1)],
                                           "band_mass_ASA_g": round((bo.area - li.area) * W_BAND / 1000 * 1.07, 1), "liner_mass_TPU_g": round((li.area - hull.area) * W_BAND / 1000 * 1.21, 1)}
        # 3D band body for the CAD file (2.0 liner shown; 3.0 is a uniform 1 mm larger)
        if tl == 2.0:
            def ring3d(poly_out, poly_in):
                ring = sg.Polygon(poly_out.exterior.coords, [poly_in.exterior.coords]); ext = trimesh.creation.extrude_polygon(ring, W_BAND)
                Mx = np.eye(4); Mx[:3, 0] = e1; Mx[:3, 1] = e2; Mx[:3, 2] = ax; Mx[:3, 3] = P0 - ax * W_BAND / 2; ext.apply_transform(Mx); return ext
            band = ring3d(bo, li); liner = ring3d(li, hull.buffer(0.01))
            tag = nm.split()[0]
            save_stl(band, R + "cad/%s-L-rev06d-OPTION-band-liner2.stl" % tag, "%s band (liner 2.0)" % tag)
            save_stl(liner, R + "cad/%s-L-rev06d-OPTION-TPU-liner2.stl" % tag, "%s TPU liner 2.0" % tag)
            o["section_hull_uv"] = [list(map(lambda x: round(x, 2), c)) for c in hull.exterior.coords]
            # zero-pose clearance of the band to every OTHER link (not a sweep; see sheet note)
            others = [n for n in ("torso_link", "pelvis") ] + [l for l in ("left_shoulder_roll_link", "left_shoulder_pitch_link", "left_elbow_link", "left_wrist_roll_link", "left_shoulder_yaw_link", "left_hip_roll_link", "left_hip_pitch_link", "left_knee_link", "left_hip_yaw_link", "left_ankle_pitch_link") if l != link]
            from scipy.spatial import cKDTree
            bp = np.concatenate([band.sample(4000), band.vertices]); mins = {}
            for on in others:
                om = load(INT + on + ".stl"); op = np.concatenate([om.sample(40000), om.vertices]); d, _ = cKDTree(op).query(bp)
                inside = om.is_watertight and bool(om.contains(bp[::10]).any())
                mins[on] = 0.0 if inside else round(float(d.min()), 1)   # sampled surface distance, ~0.5 mm resolution
            o["zero_pose_min_to_other_links_mm"] = dict(sorted(mins.items(), key=lambda kv: kv[1])[:3])
    res["stations"][nm] = o
json.dump(res, open(R + "work/clamp_bands_rev06d.json", "w"), indent=1)
for k, o in res["stations"].items(): print(k, o["link_section_hull_extent_mm"], o["band_edge_to_proximal_joint_mm"], o["band_edge_to_distal_joint_mm"], o["liner_options"]["2.0"], o["zero_pose_min_to_other_links_mm"])
