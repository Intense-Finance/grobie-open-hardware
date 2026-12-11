# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Exports true 2D profiles (outer polyline + hole circles) of the flat Rev 06 parts for DXF/sheets.
import FreeCAD as App, Part, json
D = "/workspace/grobie/cad/rev06-shop/"; out = {}
for k in ["FIT-TRS-002-F", "FIT-TRS-002-B", "FIT-SPL-001_L-position"]:
    s = Part.read(D + "parts/%s.step" % k); f = max([f for f in s.Faces if abs(f.normalAt(0, 0).z) > 0.99], key=lambda f: (round(f.CenterOfMass.z, 2), f.Area))
    outer = [[round(p.x, 3), round(p.y, 3)] for p in f.OuterWire.discretize(Deflection=0.05)]
    circ = []
    for w in f.Wires:
        if w.isSame(f.OuterWire): continue
        e = w.Edges[0]
        if hasattr(e.Curve, "Radius"): circ.append([round(e.Curve.Center.x, 3), round(e.Curve.Center.y, 3), round(e.Curve.Radius * 2, 3)])
    out[k] = {"z_top": round(f.CenterOfMass.z, 3), "outer": outer, "holes": circ}
    print(k, len(outer), len(circ))
json.dump(out, open(D + "work/profiles_rev06.json", "w"))
