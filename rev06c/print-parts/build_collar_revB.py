# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). COL-001 Rev B: standing collar trimmed to Z >= 1640 so it clears the H2 torso_link
# (Rev A intersected it: 1285 sample points inside). Below Z 1640 the yoke cowl SHL-012 covers the torso top. FreeCAD 1.1 headless.
import FreeCAD as App, Part, Mesh, json
V = App.Vector; O = "/workspace/grobie/cad/rev06-shop/print-parts/"; ZC = 1640.0
m = Mesh.Mesh("/workspace/grobie/cad/current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-DET_COL_001_standing_collar.stl")
sh = Part.Shape(); sh.makeShapeFromMesh(m.Topology, 0.05); so = Part.makeSolid(Part.makeShell(sh.Faces)).removeSplitter()
cut = so.common(Part.makeBox(600, 600, 200, V(-300, -300, ZC)))
cut.exportStep(O + "COL-001-revB-trimmed-Z1640.step"); mm = Mesh.Mesh(); v, f = cut.tessellate(0.05); mm.addFacets([[v[i] for i in t] for t in f]); mm.write(O + "COL-001-revB-trimmed-Z1640.stl")
json.dump({"valid": cut.isValid(), "solids": len(cut.Solids), "volume_mm3": round(cut.Volume), "bbox": [round(x, 1) for x in (cut.BoundBox.XMin, cut.BoundBox.YMin, cut.BoundBox.ZMin, cut.BoundBox.XMax, cut.BoundBox.YMax, cut.BoundBox.ZMax)]}, open("/var/tmp/grobie-cad/rev06/collar_b.json", "w"))
print("COLLAR OK", cut.isValid(), len(cut.Solids), round(cut.Volume))
