# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Shop Rev 06 FIT FIX: rail coat-lug standoffs (rail back face -> coat inner gap 19.6 / 29.6 mm,
# verify_rev06.json). Printed ASA block 20 x 30, thickness = gap - 0.5 (shim at fit-up); dia 5.5 thru + cbore dia 10 x 8 from the coat face; bonded to the coat inner.
import FreeCAD as App, Part, json
V = App.Vector; O = "/workspace/grobie/cad/rev06-shop/print-parts/"; R = json.load(open(O + "print_parts_rev06.json"))
for z, gap, scr in ((1300, 19.6, "ISO 4762 M5x20 (7.9 engaged under washer = 1.6 d)"), (1400, 29.6, "ISO 4762 M5x30 (7.9 engaged under washer = 1.6 d)")):
    t = round(gap - 0.5, 1); b = Part.makeBox(20, 30, t).cut(Part.makeCylinder(2.75, t + 2, V(10, 15, -1))).cut(Part.makeCylinder(5.0, 9, V(10, 15, t - 8)))
    nm = "SHL-003-LUG-RAIL-Z%d" % z; b.exportStep(O + nm + ".step"); Mesh = __import__("Mesh"); m = Mesh.Mesh(); m.addFacets(b.tessellate(0.05)[0] and [[b.tessellate(0.05)[0][i] for i in f] for f in b.tessellate(0.05)[1]]); m.write(O + nm + ".stl")
    R[nm] = {"stl": nm + ".stl", "qty": 2, "thickness_mm": t, "screw": scr + " A2-70 + ISO 7089, 2.0 N.m", "material": "ASA", "valid": b.isValid(), "status": "PRINT-READY (fit part)"}
json.dump(R, open(O + "print_parts_rev06.json", "w"), indent=1); print("RAIL LUGS OK")
