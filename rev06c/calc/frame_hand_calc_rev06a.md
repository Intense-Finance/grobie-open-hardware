<!-- SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance) -->
# Coat-support frame - HAND CALC ONLY (no FEA), Shop Rev 06a, Dec 5, 2026 (CST)

Supersedes `frame_hand_calc_rev06.md` (kept). Changes in 06a: input basis (section 0), engagement figures (6, 7), BPR-A strip check (9), load sensitivity (10).

## 0. Inputs are ASSUMPTIONS, with their basis (none is a measurement)

| Input | Value used | Basis | How to confirm |
|---|---|---|---|
| Coat + trim mass m | **6.0 kg** | CAD estimate: coat envelope ENV_003 surface 1.42 m2 x 3.0 mm ASA wall (rho 1.07 g/cm3, 100% solid, no infill) = 4.56 kg; collar + epaulettes (STL areas 0.098 + 0.092 m2 x 3 mm) = 0.61 kg; buttons, piping, inserts, adhesive, lugs allowance 0.30 kg. Sum **5.5 kg**; rounded UP to 6.0 kg (+10% margin). | Weigh the printed coat at fit-up; update this file. |
| Dynamic factor | **2 g** vertical (loads x 2.0) | Engineering-judgement design factor for walking / handling bumps on a humanoid trunk. NOT from a Unitree figure and not measured: Don't know the H2 trunk acceleration. Section 10 shows how the result scales. | Log the H2 IMU while walking with the coat mass on; compare the peak vertical acceleration. |
| CG offset e | **75 mm** forward of the lower H2 bolt line (X -70.8) | Area-weighted centroid of ENV_003 is X = +1.8 mm, i.e. 72.6 mm forward of the bolt line; rounded up to 75. Mass placed at a surface centroid, so it is a first estimate. | Balance the printed coat on a knife edge at fit-up, or compute CG from the final panel split. |

Load case: coat + trim 6.0 kg x 2 g = 118 N vertical, carried by the frame; CG 75 mm forward of the bolt line. 6061-T6: Sy 240 MPa, E 69000 MPa.

1. Overturning moment about the lower H2 bolt line: M = W e = 118 x 0.075 = **8.83 N m**.

2. Bumper BPR-A (on each plate, 36 mm above the bolt) reacts it in compression: F_A = M / 36 mm / 2 sides = **123 N per side**.
   Pad dia 12: contact pressure 1.08 MPa on the H2 back shell.
   Pad dia 20: contact pressure 0.39 MPa on the H2 back shell.
   Chosen: dia 20 NBR pad -> 0.39 MPa. Reverse (backward-acceleration) moment is taken by BPR-B on each rail in compression.

3. Plate FIT-BMP-002 bending at the M6 hole (net width 40 - 6.6 = 33.4, t 6): Z = 200 mm3, M = 123 N x 36 mm -> sigma = **22.0 MPa**, SF 10.9 on yield.

4. Rail FIT-SPN-001 (30 x 12): bending from the eccentric ring load, M = 59 N x 75 mm = 4414 N mm -> sigma_b = **6.1 MPa**; axial tension (net) 0.23 MPa; combined SF 38.

5. Ring FIT-TRS-002 (36 radial x 6 thick, Z 1189.8-1195.8) carried only at the 2 rail ends: front half cantilevers ~250 mm. Per side 29 N at an effective lever 0.6 L:
   M = 4414 N mm, Z (weak axis) = 216 mm3 -> sigma = **20.4 MPa**, SF 11.7. Tip deflection (point load at L, conservative) 3.4 mm at 2 g, 1.7 mm at 1 g. Torsion ignored (closed ring + coat shell share it).

6. M6 ISO 10642 A2-70 into the H2 boss (1 per side): tension from BPR-A couple 123 N + shear 59 N; A_s 20.1 mm2 -> 6.1 MPa tension (proof 450). Engagement 20 - 6 plate - 3.4 nominal spacer = **10.6 mm = 1.8 d** (9.8 mm applied to the old 4.2 mm spacer). Fit-up rule: if the measured plate-to-H2 gap needs a spacer > 5.0 mm, use ISO 10642 M6x25 (engagement 9.0 mm = 1.5 d is the floor). The lower H2 hole is M6x13 deep, so 10.6 mm cannot bottom.

7. M5 engagement (Audi re-check, 7:50 AM): rail->plate ISO 10642 M5x25 into rail tapped thru, 11 mm = 2.2 d; ring->rail ISO 4762 M5x16 + ISO 7089 washer into the rail end: 16 - 6 ring - 1 washer = **9 mm = 1.8 d** (rail end tapped 12 deep); splice/lug->ring through-bolts + ISO 10511 nyloc nut (full nut); rail standoff lug->rail M5x20 (Z1300) / M5x30 (Z1400) through 19.1 / 29.1 lug with 8 deep cbore + washer, 7.9 mm = 1.6 d (rail tapped 10 deep). All >= 1.5 d.

8. Coat lugs (16): 7.4 N each at 2 g; ASA foot 4 mm under an ISO 7089 washer (dia 10): bearing 0.13 MPa.

9. BPR-A pad screw (M6x1 in the 6.0 mm plate = 1.0 d) - EXEMPT from the 1.5 d rule: it is an adjustable bumper in compression, not a clamped joint. Thread strip check: internal thread in 6061-T6, shear area ~ 0.5 pi d Le = 57 mm2, ultimate shear 207 MPa (6061-T6 datasheet) -> strip load 11.7 kN against the working load 123 N = factor **95**. Screw compression 6.1 MPa. The jam nut adds 5 mm of thread. No design change needed.

10. Sensitivity: peak bending stress 22.0 MPa at 6 kg x 2 g x 75 mm. Stress scales linearly with the product m x g-factor x e. SF 2 on yield is reached when that product is **5.4x** the baseline. Example: a 9 kg coat at 4 g with the CG 100 mm forward is 4.0x -> SF 2.7. Re-run if the weighed coat, the logged acceleration or the balanced CG push the product beyond 4x.

Result: every machined part SF >= 10 on yield at 2 g. This is a hand calculation only; no FEA has been run.
