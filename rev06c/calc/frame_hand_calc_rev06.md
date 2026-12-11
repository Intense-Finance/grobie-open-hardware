<!-- SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance) -->
> **SUPERSEDED by `frame_hand_calc_rev06a.md` (Dec 5, 2026, Rev 06a):** the engagement figures in item 6/7 and the unreferenced inputs are corrected there. Text below unchanged.

# Coat-support frame - HAND CALC ONLY (no FEA), Shop Rev 06, Dec 5, 2026 (CST)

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

6. M6 ISO 10642 A2-70 into the H2 boss (1 per side): tension from BPR-A couple 123 N + shear 59 N; A_s 20.1 mm2 -> 6.1 MPa tension (proof 450). Engagement 9.8 mm = 1.6 d.

7. M5 engagement (Audi item 13): rail->plate ISO 10642 M5x25 into rail tapped thru, 11 mm = 2.2 d; ring->rail M5x16 into rail end, 10 mm = 2.0 d; splice/lug->ring through-bolts + ISO 10511 nyloc nut (full nut); rail standoff lug->rail M5x20 (Z1300) / M5x30 (Z1400) through 19.1 / 29.1 lug with 8 deep cbore + washer, 7.9 mm = 1.6 d (rail tapped 10 deep). All >= 1.5 d.

8. Coat lugs (16): 7.4 N each at 2 g; ASA foot 4 mm under an ISO 7089 washer (dia 10): bearing 0.13 MPa.

Result: every machined part SF >= 10 on yield at 2 g. This is a hand calculation only; no FEA has been run.
