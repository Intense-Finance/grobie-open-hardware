# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie - Shop Rev 06 coat-support frame (machined parts), FreeCAD 1.1 headless.
# Rev 06 (Dec 5, 2026 CST, Audi 6:25 AM check): FIT-BMP-002 replaces FIT-BMP-001 (lower H2 hole only, top Z 1546, >= 3 mm margin to the coat wall);
# anti-rotation by 2 adjustable bumpers (BPR-A on plate, BPR-B on rail); M5 joints >= 1.5 d engagement (csk M5 into tapped rail; ring holes thru + nyloc nut).
# Engineering calls: cad/ENGINEERING-DECISIONS-rev00.md. Coat hangs from a frame bolted to the official Unitree H2 rear installation holes (4x M6, holes FINAL DRILL AT FIT-UP).
import FreeCAD as App, Part, json, math
V = App.Vector; OUT = "/workspace/grobie/cad/rev06-shop/"; R = {}
# ---------------- side plate frame (wearer's LEFT = +Y; R side is the mirror) ----------------
LO = V(-70.8, 88.0, 1496.0)          # nominal lower H2 hole on the torso back surface (C, from torso_link mesh; figure 2xM6x13, 176 span)
UP = V(-66.0, 75.0, 1596.0)          # nominal upper H2 hole (figure 2xM6x18, 150 span, 100 above)
n = V(-0.928, 0.371, 0); n.normalize()   # outward normal of the back surface at LO (slope dX/dY 0.40)
u = V(0.371, 0.928, 0); u.normalize(); w = V(0, 0, 1)
T = 6.0; G = 8.0; RAIL_T = 12.0; RAIL_W = 30.0
C0 = 2.5   # Rev 06: 2.5 (was 2.0; exact check gave 1.91 mm min). Plate front face stands 2.5 mm proud of the highest H2 back point under the plate (mesh map, work/plate_surface_map); bears on 2 fit-up spacers
def P(a, b, c):  # local (u along surface, v = Z up from LO, c along outward normal) -> model
    return LO + u * a + w * b + n * (c + C0)
def box_local(u0, u1, v0, v1, c0, c1):
    pts = [P(u0, v0, c0), P(u1, v0, c0), P(u1, v1, c0), P(u0, v1, c0), P(u0, v0, c0)]
    f = Part.Face(Part.makePolygon(pts)); return f.extrude(n * (c1 - c0))
def cyl_n(a, b, c0, c1, d):
    return Part.makeCylinder(d / 2, c1 - c0, P(a, b, c0), n)
d_up = UP - LO; up_u = d_up.dot(u); up_c = d_up.dot(n)          # upper hole in plate coords; up_c < 0 = surface behind the plate front plane
R["upper_hole_local"] = [round(up_u, 1), round(d_up.z, 1)]
R["spacer_nominal_mm"] = {"lower": round(C0 + 2.2, 1), "upper": round(C0 + 12.4, 1), "note": "surface offsets -2.2 (lower) / -12.4 (upper) from mesh map; final length measured at fit-up"}
PU0, PU1, PV0, PV1 = -20.0, 20.0, -62.0, 50.0
BPR_A = (0.0, 36.0); Z_BPR_B = 1350.0
plate = box_local(PU0, PU1, PV0, PV1, 0, T)
# corner radii R8 are drawn on the sheet; the STEP keeps square corners plus 4 edge fillets
try: plate = plate.makeFillet(8.0, [e for e in plate.Edges if abs(e.Length - T) < 1e-3])
except Exception as ex: print("fillet skipped", ex)
RAILB = [(0.0, -50.0), (0.0, -30.0)]
for a, b in RAILB:  # dia 5.5 thru + 90 deg csk dia 10.4 on the FRONT face (ISO 10642 M5 head flush, toward the robot)
    plate = plate.cut(cyl_n(a, b, -1, T + 1, 5.5)); plate = plate.cut(Part.makeCone(5.2 + 0.1, 0, 5.3, P(a, b, -0.1), n))
plate = plate.cut(cyl_n(BPR_A[0], BPR_A[1], -1, T + 1, 5.0))   # M6-6H thru (tap drill 5.0) for bumper BPR-A
rail_c0 = T + G; rail_c1 = rail_c0 + RAIL_T; Z_RING_TOP = 1195.8; Z_RAIL_TOP = 1476.0
rail = box_local(-RAIL_W / 2, RAIL_W / 2, Z_RING_TOP - LO.z, Z_RAIL_TOP - LO.z, rail_c0, rail_c1)
for a, b in RAILB: rail = rail.cut(cyl_n(a, b, rail_c0 - 1, rail_c1 + 1, 4.2))   # M5-6H thru (tap drill 4.2): 12 mm engagement
rail = rail.cut(cyl_n(0, Z_BPR_B - LO.z, rail_c0 - 1, rail_c1 + 1, 6.6))   # dia 6.6 thru + csk 90 x dia 13.0 on the BACK face: ISO 10642 M6x20 into printed bumper BPR-B
rail = rail.cut(Part.makeCone(0, 6.6, 6.6, P(0, Z_BPR_B - LO.z, rail_c1 - 6.5), n))
LUGZ = [1300.0, 1400.0]
for z in LUGZ: rail = rail.cut(cyl_n(0, z - LO.z, rail_c1 - 10, rail_c1 + 1, 4.2))   # M5 x 10 deep (lug)
for a in (-8.0, 8.0):  # M5 x 12 deep in the bottom end
    rail = rail.cut(Part.makeCylinder(2.1, 12, P(a, Z_RING_TOP - LO.z, (rail_c0 + rail_c1) / 2), V(0, 0, 1)))
spc2 = box_local(-RAIL_W / 2, RAIL_W / 2, -70, -10, T, T + G)
for a, b in RAILB: spc2 = spc2.cut(cyl_n(a, b, T - 1, T + G + 1, 5.5))
spc1 = Part.makeCylinder(8, 20, V(0, 0, 0)).cut(Part.makeCylinder(3.3, 22, V(0, 0, -1)))   # FIT-SPC-001 stock, faced at fit-up
def mirror(s): return s.mirror(V(0, 0, 0), V(0, 1, 0))
parts = {"FIT-BMP-002-L": plate, "FIT-BMP-002-R": mirror(plate), "FIT-SPN-001_L-position": rail, "FIT-SPN-001_R-position": mirror(rail),
         "FIT-SPC-002_L-position": spc2, "FIT-SPC-002_R-position": mirror(spc2)}
# ---------------- lower-torso ring FIT-TRS-002 (from Rev 04 FIT-TRS-ALT-RING verified annulus) ----------------
src = Part.read("/workspace/grobie/cad/rev04-shop/fittings/FIT-TRS-ALT-RING.step")
top = max(src.Faces, key=lambda f: (f.Surface.__class__.__name__ == "Plane") * f.CenterOfMass.z * (abs(f.normalAt(0, 0).z) > 0.99))
ZT = top.CenterOfMass.z; ow = max(top.Wires, key=lambda wr: wr.BoundBox.DiagonalLength)
fo = Part.Face(ow); BAND = 36.0
band = fo.cut(fo.makeOffset2D(-BAND)).common(top)
band = band.translate(V(0, 0, Z_RING_TOP - ZT))
ring = band.extrude(V(0, 0, -6.0))
R["ring_top_src_Z"] = round(ZT, 2); R["ring_area_mm2"] = round(band.Area, 0)
# splice positions (sides, X = 0)
spl = {}
for sgn in (1, -1):
    cut = band.common(Part.makeBox(2, 600, 50, V(-1, -300, Z_RING_TOP - 10)))
    ys = [v.Point.y for v in cut.Vertexes if v.Point.y * sgn > 0]; ymid = (max(ys) + min(ys)) / 2 - 4.0 * sgn; spl[sgn] = (ymid, max(ys) - min(ys))
R["splice_mid_y"] = {str(k): [round(v[0], 1), round(v[1], 1)] for k, v in spl.items()}
SPLX = (-23.0, -9.0, 9.0, 23.0)
for sgn in (1, -1):
    for x in SPLX: ring = ring.cut(Part.makeCylinder(2.75, 10, V(x, spl[sgn][0], Z_RING_TOP - 8)))   # dia 5.5 thru (bolt + nyloc nut)
# coat lug holes: 12 x M5 tapped through, 10 mm in from the outer edge, spaced by arc length, away from splices and rails
oi = fo.makeOffset2D(-10.0).OuterWire.translate(V(0, 0, Z_RING_TOP - ZT)); pts = oi.discretize(2400); L = oi.Length
def ok(p): return abs(p.x) > 45 and not (p.x < 0 and abs(abs(p.y) - 95) < 32)
lug = []; k0 = 0
for i in range(12):
    j = int((i + 0.5) / 12 * len(pts)); jj = j
    for d in range(0, 200):
        for c in (j + d, j - d):
            if ok(pts[c % len(pts)]): jj = c % len(pts); break
        else: continue
        break
    lug.append(pts[jj])
for p in lug: ring = ring.cut(Part.makeCylinder(2.75, 10, V(p.x, p.y, Z_RING_TOP - 8)))   # dia 5.5 thru (bolt + nyloc nut)
R["lug_holes_xy"] = [[round(p.x, 1), round(p.y, 1)] for p in lug]
front = ring.common(Part.makeBox(800, 800, 50, V(0, -400, Z_RING_TOP - 20))); back = ring.common(Part.makeBox(800, 800, 50, V(-800, -400, Z_RING_TOP - 20)))
parts["FIT-TRS-002-F"] = front; parts["FIT-TRS-002-B"] = back
for sgn, nm in ((1, "FIT-SPL-001_L-position"), (-1, "FIT-SPL-001_R-position")):
    s = Part.makeBox(62, 22, 6, V(-31, spl[sgn][0] - 11, Z_RING_TOP))
    for x in SPLX: s = s.cut(Part.makeCylinder(2.75, 8, V(x, spl[sgn][0], Z_RING_TOP - 1)))
    parts[nm] = s
parts["FIT-SPC-001_stock"] = spc1
# fit-up spacers placed at the 2 used H2 holes (nominal lower length 4.2 = C0 + 2.2), for the assembly only
SPL0 = C0 + 0.9   # nominal fit-up spacer length 3.4 (verify_rev06: torso boss 1.3 mm proud of LO); faced to the measured gap at fit-up
sp_at = Part.makeCylinder(8, SPL0, P(0, 0, -SPL0), n).cut(Part.makeCylinder(3.3, SPL0 + 2, P(0, 0, -SPL0 - 1), n))
asm_extra = {"FIT-SPC-001_at-LOWER-L": sp_at, "FIT-SPC-001_at-LOWER-R": mirror(sp_at)}
info = {}
for k, s in parts.items():
    s.exportStep(OUT + "parts/%s.step" % k)
    bb = s.optimalBoundingBox(True, False) if hasattr(s, "optimalBoundingBox") else s.BoundBox
    info[k] = {"volume_mm3": round(s.Volume, 1), "mass_g_6061": round(s.Volume * 2.70e-3, 1), "valid": s.isValid(), "solids": len(s.Solids),
               "bbox": [round(bb.XMin, 2), round(bb.YMin, 2), round(bb.ZMin, 2), round(bb.XMax, 2), round(bb.YMax, 2), round(bb.ZMax, 2)]}
    m = s.tessellate(0.2); json.dump({"v": [[p.x, p.y, p.z] for p in m[0]], "f": [list(t) for t in m[1]]}, open("/var/tmp/grobie-cad/rev06/%s.mesh.json" % k, "w"))
asm = Part.makeCompound([s for k, s in parts.items() if k != "FIT-SPC-001_stock"] + list(asm_extra.values())); asm.exportStep(OUT + "Admiral-Sir-Grobie-Shop-rev06-coat-support-frame-ASSEMBLY.step")
for k, s in asm_extra.items():
    m = s.tessellate(0.2); json.dump({"v": [[p.x, p.y, p.z] for p in m[0]], "f": [list(t) for t in m[1]]}, open("/var/tmp/grobie-cad/rev06/%s.mesh.json" % k, "w"))
kk = [k for k in parts if k != "FIT-SPC-001_stock"] + list(asm_extra); allp = dict(parts, **asm_extra); ov = {}
for i in range(len(kk)):
    for j in range(i + 1, len(kk)):
        a, b = allp[kk[i]], allp[kk[j]]
        if a.BoundBox.intersect(b.BoundBox): vv = a.common(b).Volume; ov["%s | %s" % (kk[i], kk[j])] = round(vv, 3)
R["part_to_part_overlap_mm3"] = ov
# 2D profiles for the plate-type parts (flat pattern in the part's own frame) -> json for DXF/sheets
R["frame"] = {"LO": [LO.x, LO.y, LO.z], "UP": [UP.x, UP.y, UP.z], "n": [n.x, n.y, n.z], "u": [u.x, u.y, u.z], "T": T, "G": G, "RAIL_T": RAIL_T, "RAIL_W": RAIL_W,
              "C0": C0, "SPC001_nominal": C0 + 0.9, "BPR_A": BPR_A, "Z_BPR_B": Z_BPR_B, "plate_uv": [PU0, PU1, PV0, PV1], "rail_bolts_uv": RAILB, "lug_z": LUGZ, "Z_RING_TOP": Z_RING_TOP, "Z_RAIL_TOP": Z_RAIL_TOP, "BAND": BAND, "SPLX": SPLX}
R["ring_face_count"] = len(band.Faces); bf = max(band.Faces, key=lambda f: f.Area)
ob = bf.OuterWire.discretize(Distance=2.0); ib = [wr for wr in bf.Wires if not wr.isSame(bf.OuterWire)]
R["ring_outer_xy"] = [[round(p.x, 2), round(p.y, 2)] for p in ob]
R["ring_inner_xy"] = [[[round(p.x, 2), round(p.y, 2)] for p in wr.discretize(Distance=2.0)] for wr in ib]
R["parts"] = info
json.dump(R, open(OUT + "work/frame_rev06.json", "w"), indent=1)
print("FRAME OK", {k: (v["valid"], v["solids"], v["mass_g_6061"]) for k, v in info.items()})
