<!-- SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later -->
# SUPERSEDED - DO NOT PRINT (Dec 5, 2026, CST)

The two SHL-014-BPR-B STLs here (as issued in Shop Rev 06 B) have inconsistent triangle winding (96 same-direction edge conflicts) and a negative signed volume, so slicers can read them as inside-out.
Use `../SHL-014-BPR-B-L-rail-bumper-pad-rev06a.stl` and `...-R-...-rev06a.stl` (BFS re-oriented, signed volume +16,039.9 mm3, 0 winding conflicts). Geometry is unchanged.
Found by Audi (7:50 AM CST re-check). The new QA is `../../qa/stl_qa.py` (weld, manifold, winding, signed volume).

## Rail lug standoffs, Rev 06 B (also here)
`SHL-003-LUG-RAIL-Z1300.*` and `-Z1400.*` (counterbore dia 10.0 = washer OD, no clearance) are replaced by `../SHL-003-LUG-RAIL-Z1300-rev06a.*` and `-Z1400-rev06a.*` (counterbore dia 10.6). They are FIT parts: see `../SHL-003-LUG-RAIL-INSTALL.md`.
