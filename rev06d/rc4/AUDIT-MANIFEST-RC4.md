<!-- SPDX-License-Identifier: CC0-1.0 -->
<!-- Licensor: INTENSE FINANCE, LLC -->
# Admiral Sir Grobie — Rev 07 Audit-Handoff Manifest for Audi

**Prepared:** Dec 17, 2026 (CST)
**Package Root:** `/workspace/grobie/cad/rev06-shop/rev06d/rc4-audit-package/`
**Configuration:** Rev 07 — "Clothing on Top with moving shoulder" (Proprietor final call, Dec 13, 2026 CST)
**Donor Basis:** Unitree H2 Plus Ultimate, dual SharpaWave hands, NVIDIA Jetson Thor
**Standing Rule:** No kill switch, by design. FULL LIFE. ALL OR NOTHING.
**Release Status:** **REISSUED Dec 17, 2026 (CST) FOR AUDI RE-CHECK after Audi's FAIL (0 Stops, 5 Warns, 10 Notes) — NOT RELEASED, NOT PUBLISHED.**
> **Release name:** **Rev 07.** Renamed from Rev 06d RC4 v2 to Rev 07 on Dec 19, 2026 per Proprietor order; geometry, BOM, and specs unchanged from the Dec 17 Audi-passed package. File and folder names that contain `rev06d`/`RC4` are kept as they are.
**v1 preserved (nothing deleted):** `/workspace/grobie/cad/rev06-shop/rev06d/rc4-audit-package-v1-backup-20261217/` (identical copy of the audited v1, manifest sha256 `312c8df6c61140f1ee71c24399b00a0e498c5b300c35a9580429038506ddfbb0`).

---

## 1. Rev 06c Unchanged Proof
- File: `/workspace/grobie/cad/rev06-shop/drawings/Admiral-Sir-Grobie-Machine-Shop-Package-rev06c.pdf`
- SHA-256: `4955b928ff04322b5fb621923dc64b4ccd0503e1c7afc5af26c8a0e227b43b99` (re-verified Dec 17, 2026 CST — byte-identical, included as Pages 1–7 of the combined 14-page RC4 package PDF).

## 2. Deliverables Included in This Audit Package

### A. Drawing Set (`drawings/`, all A3 landscape, `CERN-OHL-W-2.0`)
- `Admiral-Sir-Grobie-Machine-Shop-Package-rev06d-RC4.pdf` — **Combined 14-page A3 package** (Pages 1–7 = Rev 06c unchanged; Pages 8–14 = RC4 sheets below)
- `GRO-MS-BOM-revH-bill-of-materials-RC4.{pdf,png,svg}` — Page 8: Bill of Materials Rev H
- `GRO-MS-REG-revG-shop-release-register-RC4.{pdf,png,svg}` — Page 9: Shop Release Register Rev G (20 live lines + RC4 deliverables + withdrawn records)
- `GRO-MS-110-revA-SHL-020-shoulder-cap-RC4.{pdf,png,svg}` — Page 10: Moving Shoulder Segment `SHL-020-L/R` (3 ortho views, iso, QA, clearances)
- `GRO-MS-111-revA-SHL-020-shoulder-reach-maps-RC4.{pdf,png,svg}` — Page 11: Shoulder Joint 5° Reach & Clearance Maps (6 maps, clean — withdrawn `SHL-030` removed)
- `GRO-MS-112-revA-SHL-040-knee-cap-RC4.{pdf,png,svg}` — Page 12: Patella Knee Cap `SHL-040-L/R` (3 ortho views, iso, QA, clearances)
- `GRO-MS-113-revA-GRO-UNI-001-R1-uniform-and-cuff-RC4.{pdf,png,svg}` — Page 13: Cloth Uniform `GRO-UNI-001-R1` & Wrist Cuff `GRO-UNI-CUFF-001-R1` (pattern blocks, wrist perimeter plot, flat cuff diagram, `ARM-001` withdrawal proof)
- `GRO-MS-114-revA-ROM-and-compute-summary-RC4.{pdf,png,svg}` — Page 14: 35-Row Human vs. H2 ROM Table & Compute Room Summary

### B. Active CAD & Soft-Goods Pattern Files (`cad-stl/`, `CERN-OHL-W-2.0`)
- `SHL-020-L-rev06d-RC4-shoulder-segment-deltoid.stl` — 78.83 cm³, 94.6 g PC, 15,194 tris, watertight, `CERN-OHL-W-2.0` 80-byte header
- `SHL-020-R-rev06d-RC4-shoulder-segment-deltoid.stl` — 79.77 cm³, 95.7 g PC, 19,370 tris, watertight, `CERN-OHL-W-2.0` 80-byte header
- `SHL-040-L-rev06d-RC4-knee-cap-patella.stl` — 41.23 cm³, 49.5 g PC, 79,542 tris, watertight, `CERN-OHL-W-2.0` 80-byte header
- `SHL-040-R-rev06d-RC4-knee-cap-patella.stl` — 41.24 cm³, 49.5 g PC, 79,718 tris, watertight, `CERN-OHL-W-2.0` 80-byte header
- `GRO-UNI-001-R1-uniform-blocks-first-revision.svg` & `.json` — First-revision uniform pattern blocks (7 pieces). Package copies carry `CERN-OHL-W-2.0` (SVG comment re-headed; JSON `"_license"` key added). The originals in `../cad-rc4/uniform-patterns/` are untouched.
- *(No withdrawn `SHL-030` or `ARM-001` STLs are in `cad-stl/`; originals remain untouched in `../cad-rc4/` and `../work/rc4/superseded-parts/` as historical record.)*

### C. Engineering Reports, BOM/Register CSVs & Verification Data
- `REPORT-RC4-20261217.md` — Full contradiction-free RC4 engineering report (`CC0-1.0`)
- `UNIFORM-SPEC-GRO-UNI-001-R1.md` — Soft-goods uniform & wrist cuff specification (`CC0-1.0`)
- `BOM-rev06d-RC4.csv` — Clean BOM CSV (no quoting defects, no stale `SHL-030` active references, `CC0-1.0`)
- `GRO-MS-REG-revG-shop-release-register-RC4.csv` — Clean Register CSV (`CC0-1.0`)
- `LICENSE.txt` — 3-license map aligned with `grobie-open-hardware` PR #3 (`0740cc7b`)
- `MANIFEST-SHA256.txt` — SHA-256 checksums of all package files
- `verification-data/*.json` — 16 measured verification & build JSON reports from the RC4 sweeps. Each carries `"_license": "CERN-OHL-W-2.0"` as its first key; with that key removed, the data equals the originals in `../work/rc4/` (checked 16/16).

### D. Generator Script
- `../scripts/make_rc4_audit_package.py` (`GPL-3.0-only`) — Reproducibly regenerates all 7 RC4 sheets, the 14-page combined PDF, CSVs, and `CERN-OHL-W-2.0` STL copies from the verified RC4 data.

---

## 3. Pre-Audit Self-Checks Passed
1. **Visual inspection:** All 7 new A3 PNG sheets (`GRO-MS-BOM`, `GRO-MS-REG`, `GRO-MS-110..114`) inspected visually; zero clipped views, zero overlapping text, zero garbled characters.
2. **Stale-part scrub:** Zero active references to withdrawn `SHL-030` torso shell, `ARM-001` forearm shells, `SHL-012` cowl, `CB-*` clamp bands, or `SHL-003` rigid coat. (All withdrawn items clearly segregated as `WITHDRAWN / DROPPED — DO NOT MAKE` record lines.)
3. **License alignment:** 100% aligned with `grobie-open-hardware` PR #3 (`0740cc7b`) — `CERN-OHL-W-2.0` on hardware drawings/STLs, `GPL-3.0-only` on scripts, `CC0-1.0` on prose/CSVs.
4. **Standing rules:** `FULL LIFE` / no-kill-switch rule present on every drawing sheet and report; zero outside attachments on H2 body; no files deleted; nothing pushed or published.
5. **Zero fabricated numbers:** Every dimension, volume, mass, pose count, clearance, and ROM figure comes directly from the measured JSON/STL files in `verification-data/` and `cad-stl/`. The GRO-MS-111 reach-map figures are the recorded values in `verification-data/shoulder_map_rc4.json`.

---

## 3a. Response to Audi's Dec 17, 2026 audit (FAIL: 5 Warns, 10 Notes)
| Audi item | Fix in this reissue |
|---|---|
| Warn 1: register RC4-1 "0 poses < 3 mm" | RC4-1 (CSV + page 9): "L full min 6.76 mm (0 < 3); R full min 2.25 mm (19 poses < 3, bare H2 arm already touches)", from `verify_rc4.json` |
| Warn 2: reach-map figures disagree | GRO-MS-111 titles + summary and REPORT §3.1 now print `shoulder_map_rc4.json`: L 6.54 / 6.54 / 6.66, R 6.51 / 6.70 / 6.51 mm; blocked L 46 / 29 / 172, R 36 / 154 / 20 |
| Warn 3: licence conflict | uniform SVG package copy now CERN-OHL-W-2.0; all 17 JSONs carry `"_license": "CERN-OHL-W-2.0"`; LICENSE.txt says so |
| Warn 4: uniform spec torso-shell anchors | "How the coat stays in place" now names only the Rev 06c frame (FIT-*) via hidden anchor tapes U6, confirmed at fit-up |
| Warn 5: M3x8 screws/inserts not in BOM | BOM Rev H adds provisional R4a (ISO 7380 M3x8 A2 captive, 8 = 2 per cap x 4 caps) and R4b (M3 brass heat-set inserts, 8), TO DESIGN with R4; sheets 110/112 label fasteners provisional, see R4a/R4b |
| Notes 6, 7 | SHL-020-R 19,370 tris (manifest); R natural unblocked 1,169 (report) |
| Notes 10, 11 | Register Rev G line 8 and sheet box give the 06c frame assembly STEP hash `98eed3c1...625b`; CSV appendix and sheet box give RC4 file hashes |
| Note 9 | kill-switch wording added to register CSV and MANIFEST-SHA256.txt headers |
| Register lines 4-7 drawing numbers | corrected to the 06c BOM: line 4 GRO-MS-004, 5 GRO-MS-005, 6 GRO-MS-006, 7 GRO-MS-007 |
| Note 13 (12/09 item 13): `rev06d/scripts/__pycache__/` | Still present outside this package (17 .pyc files). It is NOT in `rc4-audit-package/`. Not moved or deleted: moving or deleting it needs the Proprietor's OK. |
| Note 8: DECISIONS-rev06d.md epaulette entry | Left unchanged (outside package); BOM U2 and the uniform spec carry the later 4:24 AM order (epaulettes on the coat). Updating DECISIONS is optional. |
| Note 15: rev06-shop README open list | Left unchanged (outside package); optional update. |
| Notes 12, 14 | Informational (text size; no prices). No change needed. |

---

## 4. Open Items Separated for Proprietor / Dealer (Non-Blocking for Audi's Audit)
- **Dealer confirmation (in writing):** PC3/PC4 internal compute bay dimensions, max NVMe size, second-Thor support in PC4, future board swap support, public H2 URDF vs. Plus Ultimate match (SharpaWave hands + compute bay), and warranty OK for non-drilling internal saddles.
- **Post-delivery fit-up (when H2 arrives):** Finalize hidden internal clamp saddles (`R4`), snap-in TPU wear strips (`R5`), hidden coat anchor tapes (`U6`), and confirm the 57 mm conservative ease in wrist cuff `GRO-UNI-CUFF-001-R1` (`U8`).
