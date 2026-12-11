# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06a - coat-support frame HAND CALCULATION ONLY (no FEA). Supersedes frame_hand_calc_rev06.py.
# Writes frame_hand_calc_rev06a.md. Conservative assumptions stated inline; all stresses at 2 g dynamic.
import json, sys, numpy as np
sys.path.insert(0, "/workspace/grobie/cad/current-figure/sections"); from stl_io import read_stl
F = json.load(open("/workspace/grobie/cad/rev06-shop/work/frame_rev06.json")); fr = F["frame"]
m_coat = 6.0; g = 9.81; DYN = 2.0; Wt = m_coat * g * DYN              # N, coat + trim, 2 g
e = 75.0                                                              # mm, coat CG forward of the lower H2 bolt line (bolts X -70.8; CG taken at X +4, conservative)
Sy, E = 240.0, 69000.0                                                # 6061-T6 yield MPa, modulus MPa
L = []; A = lambda s: L.append(s)
A("<!-- SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance) -->")
A("# Coat-support frame - HAND CALC ONLY (no FEA), Shop Rev 06a, Dec 5, 2026 (CST)\n")
A("Supersedes `frame_hand_calc_rev06.md` (kept). Changes in 06a: input basis (section 0), engagement figures (6, 7), BPR-A strip check (9), load sensitivity (10).\n")
env = read_stl("/workspace/grobie/cad/current-figure/stl/Admiral-Sir-Grobie-Current-Figure-rev00-ENV_003_COAT_TORSO.stl"); aa = np.linalg.norm(np.cross(env[:, 1] - env[:, 0], env[:, 2] - env[:, 0]), axis=1) / 2
Aenv = aa.sum(); Xc = float((aa[:, None] * env.mean(1)).sum(0)[0] / Aenv); col_a = 97799.0; epa_a = 92049.0; rho = 1.07e-3   # g/mm3 ASA (solid)
m_shell = Aenv * 3.0 * rho / 1000; m_trim = (col_a + epa_a) * 3.0 * rho / 1000; m_misc = 0.30; m_est = m_shell + m_trim + m_misc
A("## 0. Inputs are ASSUMPTIONS, with their basis (none is a measurement)\n")
A("| Input | Value used | Basis | How to confirm |\n|---|---|---|---|")
A("| Coat + trim mass m | **6.0 kg** | CAD estimate: coat envelope ENV_003 surface %.2f m2 x 3.0 mm ASA wall (rho 1.07 g/cm3, 100%% solid, no infill) = %.2f kg; collar + epaulettes (STL areas 0.098 + 0.092 m2 x 3 mm) = %.2f kg; buttons, piping, inserts, adhesive, lugs allowance %.2f kg. Sum **%.1f kg**; rounded UP to 6.0 kg (+%.0f%% margin). | Weigh the printed coat at fit-up; update this file. |" % (Aenv / 1e6, m_shell, m_trim, m_misc, m_est, (6.0 / m_est - 1) * 100))
A("| Dynamic factor | **2 g** vertical (loads x 2.0) | Engineering-judgement design factor for walking / handling bumps on a humanoid trunk. NOT from a Unitree figure and not measured: Don't know the H2 trunk acceleration. Section 10 shows how the result scales. | Log the H2 IMU while walking with the coat mass on; compare the peak vertical acceleration. |" )
A("| CG offset e | **75 mm** forward of the lower H2 bolt line (X -70.8) | Area-weighted centroid of ENV_003 is X = %+.1f mm, i.e. %.1f mm forward of the bolt line; rounded up to 75. Mass placed at a surface centroid, so it is a first estimate. | Balance the printed coat on a knife edge at fit-up, or compute CG from the final panel split. |\n" % (Xc, Xc + 70.8))

A("Load case: coat + trim %.1f kg x %.0f g = %.0f N vertical, carried by the frame; CG %.0f mm forward of the bolt line. 6061-T6: Sy %.0f MPa, E %.0f MPa.\n" % (m_coat, DYN, Wt, e, Sy, E))
M = Wt * e / 1000.0; A("1. Overturning moment about the lower H2 bolt line: M = W e = %.0f x %.3f = **%.2f N m**.\n" % (Wt, e / 1000, M))
la = fr["BPR_A"][1]; FA = M / (la / 1000.0) / 2; A("2. Bumper BPR-A (on each plate, %.0f mm above the bolt) reacts it in compression: F_A = M / %.0f mm / 2 sides = **%.0f N per side**." % (la, la, FA))
for d in (12.0, 20.0): A("   Pad dia %.0f: contact pressure %.2f MPa on the H2 back shell." % (d, FA / (3.1416 * d * d / 4)))
A("   Chosen: dia 20 NBR pad -> %.2f MPa. Reverse (backward-acceleration) moment is taken by BPR-B on each rail in compression.\n" % (FA / (3.1416 * 100)))
Zp = 33.4 * 6.0 ** 2 / 6; sp = FA * la / Zp; A("3. Plate FIT-BMP-002 bending at the M6 hole (net width 40 - 6.6 = 33.4, t 6): Z = %.0f mm3, M = %.0f N x %.0f mm -> sigma = **%.1f MPa**, SF %.1f on yield.\n" % (Zp, FA, la, sp, Sy / sp))
Zr = 30 * 12.0 ** 2 / 6; Mr = Wt / 2 * e; sr = Mr / Zr; st = (Wt / 2) / (30 * 12 - 2 * 4.2 * 12)
A("4. Rail FIT-SPN-001 (30 x 12): bending from the eccentric ring load, M = %.0f N x %.0f mm = %.0f N mm -> sigma_b = **%.1f MPa**; axial tension (net) %.2f MPa; combined SF %.0f.\n" % (Wt / 2, e, Mr, sr, st, Sy / (sr + st)))
Iw = 36 * 6.0 ** 3 / 12; Zw = 36 * 6.0 ** 2 / 6; Ff = Wt / 2 / 2; Lc = 250.0; Mc = Ff * Lc * 0.6; sc = Mc / Zw; dc = Ff * Lc ** 3 / (3 * E * Iw)
A("5. Ring FIT-TRS-002 (36 radial x 6 thick, Z 1189.8-1195.8) carried only at the 2 rail ends: front half cantilevers ~%.0f mm. Per side %.0f N at an effective lever 0.6 L:" % (Lc, Ff))
A("   M = %.0f N mm, Z (weak axis) = %.0f mm3 -> sigma = **%.1f MPa**, SF %.1f. Tip deflection (point load at L, conservative) %.1f mm at 2 g, %.1f mm at 1 g. Torsion ignored (closed ring + coat shell share it).\n" % (Mc, Zw, sc, Sy / sc, dc, dc / DYN))
As6 = 20.1; T6 = (FA + Wt / 2 * 0); A("6. M6 ISO 10642 A2-70 into the H2 boss (1 per side): tension from BPR-A couple %.0f N + shear %.0f N; A_s %.1f mm2 -> %.1f MPa tension (proof 450). Engagement 20 - 6 plate - 3.4 nominal spacer = **10.6 mm = 1.8 d** (9.8 mm applied to the old 4.2 mm spacer). Fit-up rule: if the measured plate-to-H2 gap needs a spacer > 5.0 mm, use ISO 10642 M6x25 (engagement 9.0 mm = 1.5 d is the floor). The lower H2 hole is M6x13 deep, so 10.6 mm cannot bottom.\n" % (FA, Wt / 2, As6, FA / As6))
A("7. M5 engagement (Audi re-check, 7:50 AM): rail->plate ISO 10642 M5x25 into rail tapped thru, 11 mm = 2.2 d; ring->rail ISO 4762 M5x16 + ISO 7089 washer into the rail end: 16 - 6 ring - 1 washer = **9 mm = 1.8 d** (rail end tapped 12 deep); splice/lug->ring through-bolts + ISO 10511 nyloc nut (full nut); rail standoff lug->rail M5x20 (Z1300) / M5x30 (Z1400) through 19.1 / 29.1 lug with 8 deep cbore + washer, 7.9 mm = 1.6 d (rail tapped 10 deep). All >= 1.5 d.\n")
A("8. Coat lugs (16): %.1f N each at 2 g; ASA foot 4 mm under an ISO 7089 washer (dia 10): bearing %.2f MPa.\n" % (Wt / 16, Wt / 16 / (3.1416 * (5.0 ** 2 - 2.75 ** 2))))
A("9. BPR-A pad screw (M6x1 in the 6.0 mm plate = 1.0 d) - EXEMPT from the 1.5 d rule: it is an adjustable bumper in compression, not a clamped joint. Thread strip check: internal thread in 6061-T6, shear area ~ 0.5 pi d Le = %.0f mm2, ultimate shear 207 MPa (6061-T6 datasheet) -> strip load %.1f kN against the working load %.0f N = factor **%.0f**. Screw compression %.1f MPa. The jam nut adds 5 mm of thread. No design change needed.\n" % (0.5 * 3.1416 * 6 * 6, 0.5 * 3.1416 * 6 * 6 * 207 / 1000, FA, 0.5 * 3.1416 * 6 * 6 * 207 / FA, FA / As6))
smax = max(sp, sr + st, sc); k2 = (Sy / 2.0) / smax
A("10. Sensitivity: peak bending stress %.1f MPa at 6 kg x 2 g x 75 mm. Stress scales linearly with the product m x g-factor x e. SF 2 on yield is reached when that product is **%.1fx** the baseline. Example: a 9 kg coat at 4 g with the CG 100 mm forward is 4.0x -> SF %.1f. Re-run if the weighed coat, the logged acceleration or the balanced CG push the product beyond 4x.\n" % (smax, k2, Sy / (4.0 * smax)))
A("Result: every machined part SF >= 10 on yield at 2 g. This is a hand calculation only; no FEA has been run.")
open("/workspace/grobie/cad/rev06-shop/calc/frame_hand_calc_rev06a.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
