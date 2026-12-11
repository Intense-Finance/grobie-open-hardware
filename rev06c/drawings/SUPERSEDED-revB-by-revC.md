<!-- SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later -->
# Rev B sheets are superseded by Rev C (Dec 5, 2026, CST, Shop Rev 06a)

`GRO-MS-*-revB-*`, `GRO-MS-BOM-revB-*` and `GRO-MS-REG-revA-*` are kept unchanged. Use Rev C (BOM Rev C, register Rev B). Geometry of every part is unchanged; the DXF files in `../dxf/` Rev C are identical to Rev B apart from the revision text.
What changed on paper:
- Blank sizes: SPN-001 saw blank 283 (was 282, 0.9 per end); TRS-002-F 153 x 404 and TRS-002-B 119 x 401 (were 152 x 404 and 118 x 400: 0.95 / 0.78 per side).
- Engagement: ring to rail M5x16 + washer = 9 mm (1.8 d); H2 M6x20 = 10.6 mm (1.8 d) at the 3.4 spacer.
- General note 2: 1.5 d applies to structural joints; BPR-A is exempt (thread strip factor 95).
- Washers: 28 in total (one per M5 bolt), same number on sheet 000 and in the BOM.
- BOM and register: pads rev06a, rail lugs FIT PART, collar soft limits.
Do not make parts from a Rev B sheet.

Also superseded (kept unchanged, do not use): `Admiral-Sir-Grobie-Machine-Shop-Package-rev06.pdf` -> use `Admiral-Sir-Grobie-Machine-Shop-Package-rev06a.pdf` (sheets 000-007 Rev C, BOM Rev C, register Rev B); `../BOM-rev06.csv` -> use `../BOM-rev06a.csv`; `GRO-MS-REG-revA-*` -> use `GRO-MS-REG-revB-*`. Added after the second pass (Dec 5, 2026, CST): BOM file names for P2 and P7 now point to the real files (`SHL-003-LUG-revB.stl`, `COL-001-revB-trimmed-Z1640.stl`); the Rev C BOM first issued named non-existent revC STL files.
