<!-- SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance) -->
# SHL-003-LUG-RAIL (Z 1300 and Z 1400): FIT PART, install order. Shop Rev 06a, Dec 5, 2026 (CST)

**Status: FIT PART. HOLD until the coat panel is cut and the coat inner face can be measured.** Do not treat the 19.1 / 29.1 mm thickness as final.

## Why
The standoff is sized to the coat inner face at the lug centre (rail back face to coat inner = 19.6 mm at Z 1300, 29.6 mm at Z 1400; Rev 06 verify measured the centre only).
Over the 20 x 30 foot the gap varies: `work/lug_gap_rev06a.json` (5 x 7 grid, ENV_003 minus the 3.0 mm wall) gives **-2.6 / +2.7 mm at Z 1300 and -1.6 / +1.4 mm at Z 1400** around the centre value.
Audi's 7:50 AM re-check found -1.9 / +2.3 (Z 1300) and -1.8 / +2.0 (Z 1400). Use the larger of each pair. The envelope is a provisional surface, not the cut coat.
Consequence: at the tight corner the standoff would touch the coat by up to about 2.1 mm (Z 1300) / 1.3 mm (Z 1400), and at the open corner the bond line is up to about 3.2 mm / 2.5 mm (larger of the two measurements).

## Parts and fasteners (per lug)
`SHL-003-LUG-RAIL-Z1300-rev06a.stl/.step` or `-Z1400-rev06a`; 1 x ISO 4762 M5x20 (Z 1300) or M5x30 (Z 1400) A2-70, 1 x ISO 7089 M5 washer. Qty 2 + 2 (L and R rails). Print 2 spare of each.
Hole dia 5.5 through; **counterbore dia 10.6 x 8 deep opens toward the COAT** (the head and washer, dia 10, sit in it with 0.3 mm per side). Rail tap M5-6H x 10 deep in the rail back face. Engagement 7.9 mm = 1.6 d.

## Install order (the counterbore faces the coat, so the screw must go in BEFORE the coat is bonded)
1. Rail already on the robot (assembly steps 1-7, drawing GRO-MS-000 C). Coat panel cut and trial-fitted; **measure the rail-back-to-coat-inner gap at the 4 corners and centre of each lug position with a depth gauge** (or from the cut panel).
2. Compare with the standoff: need `min gap >= standoff + 0.3` and `max gap - standoff <= 3.0` (Plexus MA300 / 3M DP8005 bond line; confirm the datasheet gap-fill limit, Don't know it for the exact product).
   - Min gap too small: sand the coat-side foot face (ASA), 0.5 mm per pass, relieve the tight corner (the face may be a shallow wedge).
   - Max gap too big: bond an ASA shim sheet (1.0 or 2.0 mm, print or cut, with a dia 10.6 clearance hole) to the foot face first.
3. Drive the screw with its washer through the lug from the coat side into the rail tap. Loctite 243, **2.0 N.m** (printed part: do not exceed).
4. Abrade the foot face and the coat inner patch, apply Plexus MA300 (or DP8005) around the counterbore (the dia 10.6 recess stays as a void; about 520 mm2 of face remains to bond), press the coat on, hold until cured.
5. The screw heads are now closed in by the coat. **Serviceability:** to take the coat off, release the 12 ring lugs (bolts from the ring underside), then cut the 4 rail-lug bonds. The rail lugs are sacrificial: use the spares.
