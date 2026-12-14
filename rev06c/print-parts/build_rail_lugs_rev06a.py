# SPDX-License-Identifier: GPL-3.0-only
# (Intense Finance). Shop Rev 06a: rail coat-lug standoffs, FIT PART until the coat is cut.
# Change vs Rev 06 B: counterbore dia 10.6 (was 10.0 = the ISO 7089 M5 washer OD, no clearance). Block 20 x 30, thickness = centre gap - 0.5 (19.1 @ Z1300, 29.1 @ Z1400);
# dia 5.5 thru + cbore dia 10.6 x 8 deep on the COAT face (screw is driven from the coat side into the rail's M5 tap). The measured gap varies -1.9..+2.3 mm (Z1300) /
# -1.8..+2.0 mm (Z1400) over the 20 x 30 foot (work/lug_gap_rev06a.json), so thickness is trimmed/shimmed at fit-up: see SHL-003-LUG-RAIL-INSTALL.md.
import FreeCAD as App, Part, json, Mesh, sys, numpy as np
sys.path.insert(0, "/workspace/grobie/cad/rev06-shop/qa"); import stl_qa
V = App.Vector; O = "/workspace/grobie/cad/rev06-shop/print-parts/"; R = json.load(open(O + "print_parts_rev06.json"))
# REUSE-IgnoreStart
HDR = b"SPDX-License-Identifier: CERN-OHL-W-2.0\nLicensor: Intense Finance (Sir Grobie)"[:80].ljust(80, b" ")   # id on its own line
# REUSE-IgnoreEnd
for z, gap, scr in ((1300, 19.6, "ISO 4762 M5x20 (7.9 engaged under washer = 1.6 d)"), (1400, 29.6, "ISO 4762 M5x30 (7.9 engaged under washer = 1.6 d)")):
    t = round(gap - 0.5, 1); b = Part.makeBox(20, 30, t).cut(Part.makeCylinder(2.75, t + 2, V(10, 15, -1))).cut(Part.makeCylinder(5.3, 9, V(10, 15, t - 8)))
    nm = "SHL-003-LUG-RAIL-Z%d-rev06a" % z; b.exportStep(O + nm + ".step")
    v, f = b.tessellate(0.05); tri = np.array([[[v[i].x, v[i].y, v[i].z] for i in tt] for tt in f]); tri = stl_qa.repair(tri); stl_qa.write(O + nm + ".stl", HDR, tri)
    R[nm] = {"stl": nm + ".stl", "step": nm + ".step", "qty": 2, "thickness_mm": t, "screw": scr + " A2-70 + ISO 7089, 2.0 N.m", "material": "ASA", "valid": b.isValid(), "signed_volume_mm3": round(stl_qa.signed_volume(tri), 1),
             "status": "FIT PART - HOLD UNTIL COAT IS CUT (gap varies about +-2 mm over the foot); install order in SHL-003-LUG-RAIL-INSTALL.md"}
json.dump(R, open(O + "print_parts_rev06.json", "w"), indent=1); print("RAIL LUGS 06a OK")
