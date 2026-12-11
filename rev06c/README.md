<!-- SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later -->
# Admiral Sir Grobie: Machine-Shop Package Rev 06c (sheets Rev D and Rev E), Dec 5, 2026, CST

**Status (Rev 06c, Dec 5, 2026, CST):** RELEASED. Audi passed Rev 06a at 10:21 AM CST (no FAILs; seven machined part numbers can go) and confirmed Rev 06b (all six paper fixes PASS; seven parts unchanged). Collar soft limits remain a software setting; re-run the shoulder claim once the coat has a real armhole. Geometry of every machined part is unchanged. Checks: `work/verify_rev06a.json`.

**`PASS_physical = False` on the raw sweep files** (`work/shoulder_sweep_rev06a.json` and `work/shoulder_sweep_natural_rev06a.json`) is expected and is not a fail of the package. That flag means "every pose under 3 mm to the frame also has arm-into-torso penetration greater than the 2.7 mm home overlap plus 10 mm." It is false because many close poses have only the home overlap (the shoulder housing sits 2.7 mm inside torso_link at rest). The package pass uses the coat gate instead (`work/shoulder_sweep_coat_gate_natural_{L,R}_rev06a.json`): every close pose on the costume-range grid has its contact at least 5.8 mm (L) / 6.2 mm (R) inside the coat envelope (Audi; script 5.5 / 5.6). Adopted arm-to-frame minima are 0.05 mm L / 0.09 mm R (Audi; the JSON rounded some contacts to 0.0). Re-run both scripts once SHL-012 and a coat with a real armhole exist.

- Supersedes: Rev 06 B sheets (kept unchanged; see `drawings/SUPERSEDED-revB-by-revC.md` and `drawings/SUPERSEDED-revC-by-revD.md`), `../rev05-shop`, `../rev04-shop`, `../rev03-shop`, `../rev02-shop`, and rev01 fittings. Each of those carries `SUPERSEDED-DO-NOT-MAKE.md`.
- Decisions: `../ENGINEERING-DECISIONS-rev00.md`: Amendment A, its erratum, and Amendment B (including B8, Rev 06b).
- Register: `drawings/GRO-MS-REG-revD-shop-release-register.pdf` (Rev A–C kept).
- As issued Rev 06 B (for history): `as-issued-rev06B-20261205-0750/`.

## Release set: 7 machined part numbers (6061-T6, clear anodize Type II after fit-up drilling)

| Sheet | Part | Qty | DXF (shop) |
|---|---|---|---|
| GRO-MS-001 D | FIT-BMP-002-L / -R H2 back-mount plate | 1 + 1 | `dxf/FIT-BMP-002-L-revD.dxf`, `-R-revD.dxf` |
| GRO-MS-002 D | FIT-SPN-001 spine rail (saw blank 283) | 2 | `dxf/FIT-SPN-001-revD-back-face.dxf` |
| GRO-MS-003 D | FIT-SPC-002 rail spacer block | 2 | `dxf/FIT-SPC-002-revD.dxf` |
| GRO-MS-004 D | FIT-SPC-001 fit-up spacer, nominal 3.4 | 2 + 2 spare | `dxf/FIT-SPC-001-revD.dxf` |
| GRO-MS-005 E | FIT-TRS-002-F ring half, front (blank 153 x 404) | 1 | `dxf/FIT-TRS-002-F-revE.dxf` |
| GRO-MS-006 E | FIT-TRS-002-B ring half, back (blank 119 x 401) | 1 | `dxf/FIT-TRS-002-B-revE.dxf` |
| GRO-MS-007 D | FIT-SPL-001 splice plate | 2 | `dxf/FIT-SPL-001-revD.dxf` |
| GRO-MS-000 E | Assembly, fit-up procedure, fastener schedule (28 washers) | 1 set | - |

- `dxf/*-REFERENCE-DO-NOT-CUT.dxf` show the holes drilled at fit-up. **Do not program from them.**

## Not in the release set (fit / print parts, with conditions)

- **SHL-003-LUG-RAIL (Z 1300, Z 1400): FIT PART, HOLD until the coat is cut.** Install order: `print-parts/SHL-003-LUG-RAIL-INSTALL.md`.
- **COL-001 Rev B collar: print-ready ON CONDITION of H2 head soft limits** pitch +1..+48 deg, yaw +-55 deg (Amendment B-B2).
- **SHL-014 pads:** use the `-rev06a` STL files (winding repaired). The as-issued pads are in `print-parts/superseded-do-not-print/`.

## Files

- **STEP:** `parts/*.step` and `Admiral-Sir-Grobie-Shop-rev06-coat-support-frame-ASSEMBLY.step`.
- **Drawings:** `drawings/GRO-MS-*-revC-*.pdf/.png/.svg`. **Package:** `drawings/Admiral-Sir-Grobie-Machine-Shop-Package-rev06c.pdf` (rev06, rev06a and rev06b package PDFs are kept, superseded).
- **BOM:** `BOM-rev06c.csv` and `drawings/GRO-MS-BOM-revE-bill-of-materials.pdf`. Earlier BOM CSV and sheets are kept, superseded.
- **Hand calc:** `calc/frame_hand_calc_rev06a.md` (inputs 6 kg, 2 g, 75 mm are ASSUMPTIONS, with their basis in section 0). Hand calc only; there is no FEA.
- **Checks:**
  - `verify_rev06a.py` -> `work/verify_rev06a.json`: frame (reuses `work/verify_rev06.json`, geometry unchanged), collar vs torso and vs head, pads, lugs, STL integrity, blanks, washers, licence headers.
  - `work/collar_head_clearance_rev06a.py`: collar vs head, pitch x yaw (Blender).
  - `work/shoulder_sweep_rev06a.py`, `work/shoulder_sweep_coat_gate_rev06a.py`, `work/shoulder_protrusion_rev06a.py`: shoulder checks, nothing filtered.
  - `work/lug_gap_rev06a.py`: rail-lug gap spread.
  - `qa/stl_qa.py`: weld, manifold, winding, signed volume for every STL.
  - `qa/qa_rev06a_*.json`: sheet text-overlap QA.
- **License:** `LICENSE.txt` in each folder. STEP/DXF/STL headers carry the SPDX ID; CSVs carry a `.license` sidecar.

## Rebuild

- Sheets: `PYTHONPATH=/workspace/grobie/drawings python3 make_shop_drawings_rev06.py`, plus `make_assembly_sheet_rev06.py`, `make_bom_rev06.py` and `make_register_gro_ms_reg.py`.
- Checks: `python3 verify_rev06a.py`.
- **Do not rerun `build_frame_rev06.py`.** It rewrites `parts/*.step` without the SPDX header comment.

## Open (not in this release)

1. SHL-012 yoke cowl.
2. Coat panel split.
3. Sleeve and trouser clamp bands.
4. Silicone molds.
5. Final H2 hole positions at fit-up (the official figure is +-3-5 mm).
6. FEA.
7. H2 head soft limits (pitch +1..+48, yaw +-55) to be set in the H2 configuration.
