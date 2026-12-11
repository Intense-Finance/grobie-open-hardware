# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie - coat gate for the shoulder sweep (Shop Rev 06a).
# WHY: shoulder_sweep_rev06a.py (unfiltered) finds poses where the H2 arm reaches the coat-support frame (elbow flexed 60-120 deg, forearm swinging in front of / behind the waist ring and rails).
# The earlier "torso penetration" excuse is not usable (the shoulder housing overlaps the H2 torso mesh by 2.7 mm at home). Better gate: the frame sits INSIDE the coat shell (wall margin >= 3 mm
# beyond the 3.0 mm wall), so an arm point touching the frame must itself be deeper inside the coat torso envelope ENV_003 than the wall. This script re-poses every < 3 mm pose from the sweep json,
# finds the arm points within 3 mm of the frame, and reports their depth inside ENV_003 (exact point-to-triangle). If that depth is > wall (3.0) for every such pose, the frame never limits the arm:
# the coat shell (a rigid closed shell, decision A1) and the sleeves stop the arm first. NOT claimed: arm exits through sleeve/armscye openings (not modelled in ENV_003).
# run: python3 shoulder_sweep_coat_gate_rev06a.py [natural|full] [L|R|LR]  -> work/shoulder_sweep_coat_gate_<mode>_<sides>_rev06a.json (run L and R as two processes, about 10 min each)
import sys, os, json
MODE = sys.argv[1] if len(sys.argv) > 1 else "natural"; SIDES = sys.argv[2] if len(sys.argv) > 2 else "LR"; os.environ.pop("SWEEP_MODE", None)
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(HERE + "/shoulder_sweep_rev06a.py").read().split("TOLS = (")[0]; exec(src)          # helpers, H2 links, frame meshes, KD tree (same as the sweep)
COATP = "/workspace/grobie/cad/current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-ENV_003_COAT_TORSO.stl"; COAT = read_stl(COATP)
data = json.load(open(HERE + ("/shoulder_sweep_natural_rev06a.json" if MODE == "natural" else "/shoulder_sweep_rev06a.json"))); out = {"mode": MODE, "wall_mm": 3.0}
for sd_, sg in [x for x in (("L", "left"), ("R", "right")) if x[0] in SIDES]:
    JJ = {n: J["%s_%s_joint" % (sg, n)] for n in ("shoulder_pitch", "shoulder_roll", "shoulder_yaw", "elbow")}; c = {n: np.array(j["centre_mm"]) for n, j in JJ.items()}
    link = {"pitch": vox(sg + "_shoulder_pitch_link", 3.0), "roll": vox(sg + "_shoulder_roll_link", 3.0), "yaw": vox(sg + "_shoulder_yaw_link", 3.0), "elbow": vox(sg + "_elbow_link", 3.0),
            "wrist": np.concatenate([vox(sg + "_wrist_roll_link", 3.0), vox(sg + "_wrist_pitch_link", 3.0), vox(sg + "_wrist_yaw_link", 3.0), vox(sg + "_hand_link", 3.0)])}
    def pose(pa, ra, ya, ea):
        Ap = rot(JJ["shoulder_pitch"]["axis"], pa, c["shoulder_pitch"]); Ar = rot(JJ["shoulder_roll"]["axis"], ra, c["shoulder_roll"]); Ay = rot(JJ["shoulder_yaw"]["axis"], ya, c["shoulder_yaw"]); Ae = rot(JJ["elbow"]["axis"], ea, c["elbow"])
        return np.concatenate([Ap(link["pitch"]), Ap(Ar(link["roll"])), Ap(Ar(Ay(link["yaw"]))), Ap(Ar(Ay(Ae(link["elbow"])))), Ap(Ar(Ay(Ae(link["wrist"]))))])
    rows = [r for r in data[sd_]["rows_within_15mm"] if r[4] < 3.0]; res = []
    for r in rows:
        X = pose(*np.radians(r[:4])); m = np.all((X > LO_ - 25) & (X < HI_ + 25), 1); Xm = X[m]; dd, _ = TREE.query(Xm); P = Xm[dd < 1.0]      # arm points AT the contact (the coarse KD value is within ~2.6 mm of exact; the pose rows were < 3 mm exact, most are 0.0)
        if not len(P): P = Xm[[int(np.argmin(dd))]]
        ins = inside(P, COAT); dep = np.where(ins, mindist(P, COAT), -mindist(P, COAT))      # + = depth inside the outer envelope, - = outside
        res.append(r[:6] + [round(float(dep.min()), 1), round(float(dep.max()), 1), int(len(P))])
    mn = min([x[6] for x in res], default=None)
    out[sd_] = {"poses_below_3mm": len(res), "min_depth_inside_coat_envelope_mm_over_all_contact_points": mn, "all_contact_deeper_than_wall": bool(mn is not None and mn > 3.0),
                "rows [pitch,roll,yaw,elbow deg, dist mm, part, min depth, max depth, n pts]": sorted(res, key=lambda x: x[6])[:40]}
    print(sd_, "poses < 3 mm:", len(res), "min contact depth inside coat envelope:", mn, flush=True)
out["PASS_frame_never_limits_arm_before_coat"] = bool(all(out[s]["all_contact_deeper_than_wall"] for s in SIDES))
json.dump(out, open(HERE + "/shoulder_sweep_coat_gate_%s_%s_rev06a.json" % (MODE, SIDES), "w"), indent=1); print("PASS", out["PASS_frame_never_limits_arm_before_coat"])
