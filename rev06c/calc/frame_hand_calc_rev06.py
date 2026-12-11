# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Admiral Sir Grobie Shop Rev 06 - coat-support frame HAND CALCULATION ONLY (no FEA).
# Writes frame_hand_calc_rev06.md. Conservative assumptions stated inline; all stresses at 2 g dynamic.
import json
F = json.load(open("/workspace/grobie/cad/rev06-shop/work/frame_rev06.json")); fr = F["frame"]
m_coat = 6.0; g = 9.81; DYN = 2.0; Wt = m_coat * g * DYN              # N, coat + trim, 2 g
e = 75.0                                                              # mm, coat CG forward of the lower H2 bolt line (bolts X -70.8; CG taken at X +4, conservative)
Sy, E = 240.0, 69000.0                                                # 6061-T6 yield MPa, modulus MPa
L = []; A = lambda s: L.append(s)
A("# Coat-support frame - HAND CALC ONLY (no FEA), Shop Rev 06, Dec 5, 2026 (CST)\n")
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
As6 = 20.1; T6 = (FA + Wt / 2 * 0); A("6. M6 ISO 10642 A2-70 into the H2 boss (1 per side): tension from BPR-A couple %.0f N + shear %.0f N; A_s %.1f mm2 -> %.1f MPa tension (proof 450). Engagement 9.8 mm = 1.6 d.\n" % (FA, Wt / 2, As6, FA / As6))
A("7. M5 engagement (Audi item 13): rail->plate ISO 10642 M5x25 into rail tapped thru, 11 mm = 2.2 d; ring->rail M5x16 into rail end, 10 mm = 2.0 d; splice/lug->ring through-bolts + ISO 10511 nyloc nut (full nut); rail standoff lug->rail M5x20 (Z1300) / M5x30 (Z1400) through 19.1 / 29.1 lug with 8 deep cbore + washer, 7.9 mm = 1.6 d (rail tapped 10 deep). All >= 1.5 d.\n")
A("8. Coat lugs (16): %.1f N each at 2 g; ASA foot 4 mm under an ISO 7089 washer (dia 10): bearing %.2f MPa.\n" % (Wt / 16, Wt / 16 / (3.1416 * (5.0 ** 2 - 2.75 ** 2))))
A("Result: every machined part SF >= 10 on yield at 2 g. This is a hand calculation only; no FEA has been run.")
open("/workspace/grobie/cad/rev06-shop/calc/frame_hand_calc_rev06.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
