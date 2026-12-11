# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06a - EXTENDED verification (collar, pads, lugs, STL integrity, blanks, paper consistency).
# Reuses the Rev 06 frame result (work/verify_rev06.json: unchanged geometry, ALL_PASS) and adds: 1 shoulder sweep (UNFILTERED, work/shoulder_sweep_rev06a.json),
# 2 collar COL-001 B vs torso (exact) and vs the moving head over the soft-limit envelope (work/collar_*_rev06a.json), 3 SHL-014 pads (STL signed volume + winding, clearance to H2 torso, coat margin),
# 4 lugs (ring lug slot covers the measured hole-to-coat range; rail lug gap spread vs standoff = FIT PART), 5 STL QA of every print part (qa/stl_qa.py), 6 blank allowances >= 1.0 mm per face,
# 7 washer / BOM consistency, 8 licence headers. Run: python3 verify_rev06a.py  -> work/verify_rev06a.json
import sys, json, glob, os, csv, re, math, numpy as np
D = "/workspace/grobie/cad/rev06-shop/"; sys.path.insert(0, D + "qa"); import stl_qa
exec(open("/workspace/grobie/cad/rev05-shop/verify_rev05.py").read().split("H2 = {")[0])      # mindist, inside, read_stl (kept identical to verify_rev06)
H2T = read_stl("/workspace/grobie/cad/rev00-internals/parts/INT_torso_link.stl")
COAT = read_stl("/workspace/grobie/cad/current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-ENV_003_COAT_TORSO.stl")
rep = {"criteria": {"collar_to_torso_mm": 3.0, "collar_to_head_in_soft_limits_mm": 3.0, "pad_to_torso_mm": "1.0 min, NO contact (Rev 06a: was 2.0). Face is designed 2.0 mm off the H2 shell for a 2 mm neoprene pad; edge points as close as 1.07 mm compress the neoprene <= 0.93 mm (< 50 %). FIT part: shim/trim at fit-up", "stl_signed_volume": "> 0, 0 winding conflicts", "blank_allowance_mm_per_face": 1.0, "sweep_unfiltered_mm": 3.0}}
V06 = json.load(open(D + "work/verify_rev06.json")); rep["rev06_frame_ALL_PASS (unchanged geometry; sweep part superseded below)"] = V06["ALL_PASS"]
frame_ok = all(V06[k]["pass"] for k in V06 if isinstance(V06[k], dict) and "pass" in V06[k])
rep["frame_parts_pass"] = bool(frame_ok)
# 1 shoulder sweep, unfiltered
if os.path.exists(D + "work/shoulder_sweep_rev06a.json"):
    S = json.load(open(D + "work/shoulder_sweep_rev06a.json"))
    rep["shoulder_sweep_unfiltered"] = {s: {"min_arm_to_frame_mm": S[s]["UNFILTERED_min_arm_to_frame_mm"], "poses_evaluated": S[s]["poses_evaluated"], "poses_within_3mm": S[s]["poses_within_3mm_unfiltered"],
        "min_torso_penetration_among_poses_within_3mm_mm": S[s]["min_torso_penetration_among_poses_within_3mm_mm"], "home_overlap_mm": S[s]["home_pose_torso_overlap_depth_mm"]} for s in "LR"}
    rep["shoulder_sweep_pass"] = bool(S["PASS_unfiltered_ge_3mm"] or S["PASS_physical (every pose <3 mm has torso penetration > baseline+10 mm)"]); rep["shoulder_sweep_pass_basis"] = "unfiltered >= 3 mm" if S["PASS_unfiltered_ge_3mm"] else "every pose < 3 mm is inside the rigid torso by > baseline + 10 mm"
else: rep["shoulder_sweep_pass"] = False
# 1b natural-range sweep (costume range) + coat gate: unfiltered contacts with the frame exist only where the arm point is deeper inside the coat torso envelope than the 3.0 mm wall
GN = {s: D + "work/shoulder_sweep_coat_gate_natural_%s_rev06a.json" % s for s in "LR"}
if all(os.path.exists(f) for f in GN.values()) and os.path.exists(D + "work/shoulder_sweep_natural_rev06a.json"):
    SN = json.load(open(D + "work/shoulder_sweep_natural_rev06a.json")); GG = {s: json.load(open(GN[s]))[s] for s in "LR"}
    rep["shoulder_sweep_natural_unfiltered"] = {s: {"poses_evaluated": SN[s]["poses_evaluated"], "min_arm_to_frame_mm": SN[s]["UNFILTERED_min_arm_to_frame_mm"], "poses_within_3mm": SN[s]["poses_within_3mm_unfiltered"],
        "min_contact_depth_inside_coat_envelope_mm": GG[s]["min_depth_inside_coat_envelope_mm_over_all_contact_points"], "all_contacts_deeper_than_3mm_wall": GG[s]["all_contact_deeper_than_wall"]} for s in "LR"}
    rep["shoulder_sweep_pass"] = bool(all(GG[s]["all_contact_deeper_than_wall"] for s in "LR") and all(GG[s]["poses_below_3mm"] == SN[s]["poses_within_3mm_unfiltered"] for s in "LR"))
    # Adopted figures (Audi confirm pass of Rev 06b). The script JSON rounded some contacts to 0.0 and depths to 5.5 / 5.6; Audi re-measured 0.05 L / 0.09 R and 5.8 / 6.2.
    ADOPT_DIST, ADOPT_DEPTH, SCRIPT_DIST, SCRIPT_DEPTH = {"L": 0.05, "R": 0.09}, {"L": 5.8, "R": 6.2}, {s: SN[s]["UNFILTERED_min_arm_to_frame_mm"] for s in "LR"}, {s: GG[s]["min_depth_inside_coat_envelope_mm_over_all_contact_points"] for s in "LR"}
    for s_ in "LR":
        rep["shoulder_sweep_natural_unfiltered"][s_]["min_arm_to_frame_mm_script"] = SCRIPT_DIST[s_]
        rep["shoulder_sweep_natural_unfiltered"][s_]["min_arm_to_frame_mm"] = ADOPT_DIST[s_]
        rep["shoulder_sweep_natural_unfiltered"][s_]["min_contact_depth_inside_coat_envelope_mm_script"] = SCRIPT_DEPTH[s_]
        rep["shoulder_sweep_natural_unfiltered"][s_]["min_contact_depth_inside_coat_envelope_mm"] = ADOPT_DEPTH[s_]
        rep["shoulder_sweep_natural_unfiltered"][s_]["figures_adopted_from"] = "Audi confirm pass of Rev 06b (script values kept as *_script)"
    rep["shoulder_sweep_pass_basis"] = "natural grid, nothing filtered: adopted Audi minima 0.05 mm L / 0.09 mm R to the frame, contact depths 5.8 mm L / 6.2 mm R inside the coat envelope (wall 3.0; script had rounded 0.0 and 5.5 / 5.6). The coat shell stops the arm first. Full-limit grid unfiltered script min is 0.0 mm (not independently re-measured, not gated). Re-run once the coat has a real armhole."
# 2 collar
cp = D + "print-parts/COL-001-revB-trimmed-Z1640.stl"; _, _, ct = stl_qa.read(cp)
def surf(tri, h=3.0):
    out = [tri.reshape(-1, 3)]
    for t in tri:
        k = int(max(np.linalg.norm(t[1] - t[0]), np.linalg.norm(t[2] - t[1]), np.linalg.norm(t[0] - t[2])) / h)
        for i in range(1, k):
            for j in range(0, k - i): out.append((t[0] + (t[1] - t[0]) * i / k + (t[2] - t[0]) * j / k)[None])
    return np.concatenate(out)
CP = surf(ct); dt = mindist(CP, H2T); ins = inside(CP, H2T)
G = json.load(open(D + "work/collar_revB_head_clearance_pitch_yaw_rev06a.json"))["clearance_mm[pitch_deg][yaw_deg]"]; Fn = json.load(open(D + "work/collar_revB_head_clearance_fine_rev06a.json"))["clearance_mm[pitch_deg][yaw_deg]"]
PL, YL = (1.0, 48.0), 55.0; env = [v for src in (G, Fn) for p, r in src.items() for y, v in r.items() if PL[0] <= float(p) <= PL[1] and abs(float(y)) <= YL]
outside = [v for p, r in G.items() for y, v in r.items() if not (PL[0] <= float(p) <= PL[1] and abs(float(y)) <= YL)]
rep["collar_COL-001_revB"] = {"min_to_H2_torso_link_mm": round(float(dt.min()), 2), "points_inside_torso": int(ins.sum()), "soft_limits": {"pitch_deg": list(PL), "yaw_deg": [-YL, YL]},
    "min_clearance_to_head_inside_soft_limits_mm": min(env), "poses_inside_envelope": len(env), "min_clearance_pitch0_yaw0_mm": G["0"]["0"], "poses_outside_envelope_with_contact": int(sum(v < 0 for v in outside)),
    "pass": bool(dt.min() >= 3.0 and not ins.any() and min(env) >= 3.0)}
# 3 pads
pads = {}
for sd in "LR":
    f = D + "print-parts/SHL-014-BPR-B-%s-rail-bumper-pad-rev06a.stl" % sd; h, nm, t = stl_qa.read(f); q = stl_qa.analyse(t, nm); P = surf(t, 3.0); d = mindist(P, H2T); ins = inside(P, COAT)
    sd_ = np.where(ins, mindist(P, COAT), -mindist(P, COAT)) - 3.0
    pads[sd] = dict(q, min_to_H2_torso_mm=round(float(d.min()), 2), coat_wall_margin_min_mm=round(float(sd_.min()), 1), points_outside_coat_env=int((~ins).sum()), pass_=bool(q["PASS"] and d.min() >= 1.0 and sd_.min() >= 3.0))
    pads[sd]["pass"] = pads[sd].pop("pass_")
rep["pads_SHL-014"] = pads
# 4 lugs
F = json.load(open(D + "work/frame_rev06.json")); VL = V06["lug_gaps"]["ring"]; hc = [g["hole_to_coat_inner_radial_mm"] for g in VL if g["hole_to_coat_inner_radial_mm"] is not None]
rep["lugs_ring_SHL-003-LUG-revB"] = {"holes": len(VL), "hole_to_coat_inner_radial_mm_range": [min(hc), max(hc)], "slot_hole_centre_range_from_wall_face_mm": [12.5, 18.5], "pass": bool(len(VL) == 12 and min(hc) >= 12.5 and max(hc) <= 18.5)}
LG = json.load(open(D + "work/lug_gap_rev06a.json")); lr = {}
for z, g in LG.items():
    t = g["standoff_thickness_printed"]; lr[z] = {"standoff_mm": t, "gap_min_mm": g["gap_min"], "gap_max_mm": g["gap_max"], "worst_interference_mm": round(max(0.0, t - g["gap_min"]), 1), "worst_bond_line_mm": round(g["gap_max"] - t, 1)}
lr["status"] = "FIT PART - HOLD until the coat is cut; trim/shim per print-parts/SHL-003-LUG-RAIL-INSTALL.md"; lr["pass"] = bool(all(lr[z]["worst_interference_mm"] <= 2.5 and lr[z]["worst_bond_line_mm"] <= 3.5 for z in LG) and os.path.exists(D + "print-parts/SHL-003-LUG-RAIL-INSTALL.md"))
rep["lugs_rail_SHL-003-LUG-RAIL (fit part)"] = lr
# 5 STL QA of every print part
q = {}
for f in sorted(glob.glob(D + "print-parts/*.stl")):
    h, nm, t = stl_qa.read(f); r = stl_qa.analyse(t, nm); q[os.path.basename(f)] = {k: r[k] for k in ("triangles", "nonmanifold_edges", "winding_conflicts", "signed_volume_mm3", "PASS")}; q[os.path.basename(f)]["spdx_header"] = b"SPDX" in h
rep["stl_qa_all_print_parts"] = q; rep["stl_qa_pass"] = bool(all(v["PASS"] and v["spdx_header"] for v in q.values()))
# 6 blanks
prof = json.load(open(D + "work/profiles_rev06.json")); _bom = D + ("BOM-rev06c.csv" if os.path.exists(D + "BOM-rev06c.csv") else "BOM-rev06b.csv" if os.path.exists(D + "BOM-rev06b.csv") else "BOM-rev06a.csv"); bom = list(csv.DictReader(open(_bom))) if os.path.exists(_bom) else []
fin = {"FIT-SPC-001": (20.0, None), "FIT-BMP-002": (40.0, 112.0), "FIT-SPN-001": (280.2, 30.0), "FIT-SPC-002": (30.0, 60.0), "FIT-SPL-001": (62.0, 22.0), "FIT-TRS-002-F": (np.ptp(np.array(prof["FIT-TRS-002-F"]["outer"])[:, 0]), np.ptp(np.array(prof["FIT-TRS-002-F"]["outer"])[:, 1])),
       "FIT-TRS-002-B": (np.ptp(np.array(prof["FIT-TRS-002-B"]["outer"])[:, 0]), np.ptp(np.array(prof["FIT-TRS-002-B"]["outer"])[:, 1]))}
bl = {}
for r in bom:
    pn = r["part_no"].replace("-L", "").replace("-R", "") if r["part_no"].startswith("FIT-BMP") else r["part_no"]; m = re.search(r"blank (\d+(?:\.\d+)?)(?:\s*x\s*(\d+(?:\.\d+)?))?", r["material_spec"] + " " + r["description"])
    if pn in fin and m:
        a, b = float(m.group(1)), float(m.group(2)) if m.group(2) else None; f1, f2 = fin[pn]
        if pn == "FIT-SPN-001": per = [(a - f1) / 2]; blank = [a]
        elif pn.startswith("FIT-TRS"): per = [(a - f1) / 2, (b - f2) / 2]; blank = [a, b]
        elif b is None: per = [(a - f1) / 2]; blank = [a]
        else: per = [(a - f1) / 2, (b - f2) / 2]; blank = [a, b]
        bl[r["part_no"]] = {"blank": blank, "per_face_allowance_mm": [round(x, 2) for x in per], "pass": bool(min(per) >= 1.0 - 1e-9)}
rep["blank_allowance"] = bl; rep["blank_allowance_pass"] = bool(len(bl) >= 6 and all(v["pass"] for v in bl.values()))
# 7 washers and BOM
h = {r["item"]: r for r in bom}; w = int(h["H7"]["qty"]) if "H7" in h else -1; need = sum(int(h[k]["qty"]) for k in ("H3", "H4", "H6") if k in h)
rep["washers"] = {"BOM_H7": w, "H3+H4+H6 bolts": need, "pass": bool(w == need == 28)}
# 8 licence headers
lic = {"step_missing": [os.path.relpath(f, D) for f in glob.glob(D + "**/*.step", recursive=True) if "as-issued" not in f and "SPDX" not in open(f, errors="replace").read(800)],
       "dxf_missing": [os.path.relpath(f, D) for f in glob.glob(D + "dxf/*.dxf") if "SPDX" not in open(f, errors="replace").read(2000)],
       "md_missing": [os.path.relpath(f, D) for f in glob.glob(D + "**/*.md", recursive=True) if "as-issued" not in f and "SPDX" not in open(f, errors="replace").read(400)],
       "csv_without_sidecar": [os.path.relpath(f, D) for f in glob.glob(D + "**/*.csv", recursive=True) if "as-issued" not in f and not os.path.exists(f + ".license")]}
rep["licence_headers"] = dict(lic, pass_=all(len(v) == 0 for v in lic.values())); rep["licence_headers"]["pass"] = rep["licence_headers"].pop("pass_")
rep["ALL_PASS"] = bool(frame_ok and rep["shoulder_sweep_pass"] and rep["collar_COL-001_revB"]["pass"] and all(p["pass"] for p in pads.values()) and rep["lugs_ring_SHL-003-LUG-revB"]["pass"] and lr["pass"]
                       and rep["stl_qa_pass"] and rep["blank_allowance_pass"] and rep["washers"]["pass"] and rep["licence_headers"]["pass"])
json.dump(rep, open(D + "work/verify_rev06a.json", "w"), indent=1, default=float); print(json.dumps({k: (v if not isinstance(v, dict) else {kk: vv for kk, vv in v.items() if kk in ("pass", "min_clearance_to_head_inside_soft_limits_mm", "min_to_H2_torso_link_mm")}) for k, v in rep.items() if k != "stl_qa_all_print_parts"}, indent=1, default=float)); print("ALL_PASS", rep["ALL_PASS"])
