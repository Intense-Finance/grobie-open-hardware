<!-- SPDX-License-Identifier: CC0-1.0 -->
<!-- Copyright 2026 INTENSE FINANCE, LLC. Dedicated to the public domain under CC0 1.0 (LICENSES/CC0-1.0.txt). The older note below is kept unchanged. -->
<!-- SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance) -->
# CHANGELOG - Admiral Sir Grobie Machine-Shop Package, Rev 06d against Rev 06c

Dec 7, 2026 (CST). Go-ahead from the Proprietor at 8:10 AM CST: 06c is out for review, the drawings are not frozen, carry on refining.
Rev 06d is a paper and CAD **option study**. Everything is in `cad/rev06-shop/rev06d/`. **No Rev 06c file was changed, overwritten or deleted.**
The machine-shop release is still Rev 06c. The seven released machined parts (FIT-BMP-002-L/R, FIT-SPN-001, FIT-SPC-002, FIT-SPC-001, FIT-TRS-002-F/B, FIT-SPL-001) are unchanged.

Package: `rev06d/drawings/Admiral-Sir-Grobie-Machine-Shop-Package-rev06d.pdf`, 13 A3 pages. Rev 06c had 9.

## Sheet-by-sheet changes
| Sheet (06d page) | 06c | 06d | Change |
|---|---|---|---|
| 1 GRO-MS-000 assembly | Rev E | Rev E | none (page copied from the 06c PDF) |
| 2 GRO-MS-001 back-mount plate | Rev D | Rev D | none |
| 3 GRO-MS-002 spine rail | Rev D | Rev D | none |
| 4 GRO-MS-003/004 spacers | Rev D | Rev D | none |
| 5 GRO-MS-005 ring half F | Rev E | Rev E | none |
| 6 GRO-MS-006 ring half B | Rev E | Rev E | none |
| 7 GRO-MS-007 splice plate | Rev D | Rev D | none |
| 8 GRO-MS-BOM | Rev E | **Rev F** | Now prints the Amendment C rows from `../BOM-rev06d.csv` (Dec 6): C2 materials (polycarbonate shells, TPU covers, glass only on rigid parts, silicone skins withdrawn) and C3 glass badge. Rows P1, P6, P7b, P8 and S3 now point to the new option sheets with "OPTIONS DRAWN - PROPRIETOR'S CALL PENDING" (P8 stays DEFERRED). New rows P6a clamp bands and P6b TPU liners (qty TBD, not priced). Machined rows M1-M8 and hardware unchanged. CSV: `rev06d/BOM-rev06d-package.csv`. |
| 9 GRO-MS-REG | Rev D | **Rev E** | Section A (machined, RELEASED) unchanged. Section B unchanged. Section C: SHL-012, SHL-003 panels and SHL-004/005/008/009 + clamp bands go from OPEN to OPTIONS DRAWN - CALL PENDING. CORE-001 stays DEFERRED, now with the space claim drawn. The STR/LOG row is split: stars stay PRINT-READY; the emblem becomes the T5 glass badge, OPEN (Amendment C3). The SKN silicone-skin row is replaced by lens/display/PC shells/TPU covers, OPEN (Amendment C2). The header cites Amendments A, B and C and the verify re-run. |
| 10 GRO-MS-101 | - | **new, Rev A** | SHL-012 yoke cowl options: A1 one piece / A2 L-R / A3 F-B, lower edge butt Z 1560 or lap Z 1540, moving shoulder-cap outline B, collar-seat question. Questions Q-C1..C5. |
| 11 GRO-MS-102 | - | **new, Rev A** | Coat panel split options: tiers P-A / P-B, front seam F1 / F2, 16 panels each (all fit a 350 bed), armhole candidates AH-1 / AH-2 (not cut), badge cut-out in T4-FL, insert counts. Questions Q-P1..P6. |
| 12 GRO-MS-103 | - | **new, Rev A** | Clamp bands at four stations (upper arm, forearm, thigh, shin), measured link sections, band and TPU-liner sizes, styles C1 / C2, no robot holes (B6). Questions Q-B1..B5. |
| 13 GRO-MS-104 | - | **new, Rev A** | CORE-001 deferred space claim: envelope X 39.6-153.8, Y +-80, Z 1250-1440 (1,686 cm3), free depth 74 to 42 mm, mount options M-a/M-b/M-c. Questions Q-K1, Q-K2. |

## New CAD (option study, not for manufacture)
- `rev06d/cad/SHL-012-rev06d-OPTION-*.stl` (10): cowl A1/A2/A3 x butt/lap. Watertight. Measured 2.91 mm (butt) / 2.85 mm (lap) minimum to the H2 torso, 12.28 mm to the head at full H2 limits (13.65 mm inside the soft limits), 0 epaulette conflicts.
- `rev06d/cad/SHL-003-rev06d-OPTION-PA-F1-*` and `-PB-F1-*` (32): coat panels for the two tier options, 3.0 mm ASA wall (D2/E1), trimmed at Z 1560 (H3). Whole coat 3.86 kg ASA / 3.64 kg PA12. The F2 front seam is drawn on sheet 102 only.
- `rev06d/cad/CB-*-L-rev06d-OPTION-*` (8): clamp band + 2.0 mm TPU liner per station, left side (right side = mirror).
- `rev06d/cad/CORE-001-rev06d-DEFERRED-space-claim-envelope.stl` (1).
- All 51 STLs pass the shop STL QA (no degenerate faces, manifold, consistent winding, positive volume) and carry the SPDX header: `rev06d/work/stl_qa_rev06d.json`.
- No STEP files were made in 06d. Any STEP added later needs the SPDX comment for the verify licence check.
- Scripts are in `rev06d/scripts/`. Measured values are in `rev06d/work/*.json`.

## Kept as they were (by instruction)
COL-001 rev B (waits on the H2 soft limits). SHL-003-LUG-RAIL rail lugs (wait on the coat cut). Shoulder sweep re-run (waits on a real armhole; see Q-P4). Formal FEA (not started).

## Verification
`verify_rev06a.py` re-run unchanged except the output path (so 06c's `work/verify_rev06a.json` was not rewritten), via `rev06d/scripts/rerun_verify_rev06d.py` -> `rev06d/work/verify_rev06a-rerun-rev06d.json`: **ALL_PASS = true**, including the licence check across all of `rev06-shop/` (this covers the new .md and .csv files).

## Notes
- Name clash: `../BOM-rev06d.csv` (Dec 6, Amendment C) already existed and is left unchanged. The 06d package BOM is `rev06d/BOM-rev06d-package.csv` (see Q-N2).
- New sheet series GRO-MS-1xx for option sheets (see Q-N1).
- Side effect outside rev06d: importing the shop QA module once created `rev06-shop/qa/__pycache__/stl_qa.cpython-313.pyc` (Python bytecode cache, 08:34 AM CST). No 06c file was touched. It was left in place because nothing may be deleted.
