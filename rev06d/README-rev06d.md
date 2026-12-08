<!-- SPDX-License-Identifier: CC0-1.0 -->
<!-- Copyright 2026 INTENSE FINANCE, LLC. Dedicated to the public domain under CC0 1.0 (LICENSES/CC0-1.0.txt). The older note below is kept unchanged. -->
<!-- SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance) -->
# Admiral Sir Grobie - Shop Rev 06d (option study beside Rev 06c)

Dec 7, 2026 (CST). **The machine-shop release is still Rev 06c** (`../drawings/Admiral-Sir-Grobie-Machine-Shop-Package-rev06c.pdf`). 06c is under outside review and none of its files were changed.
Rev 06d draws the options for four open items and lists the calls the Proprietor needs to make. It does not choose between them.

- Package (13 A3 pages): `drawings/Admiral-Sir-Grobie-Machine-Shop-Package-rev06d.pdf`. Pages 1-7 are identical to 06c.
- New sheets: GRO-MS-101 (SHL-012 cowl), GRO-MS-102 (coat panel split), GRO-MS-103 (clamp bands), GRO-MS-104 (CORE-001 space claim), plus BOM Rev F and REG Rev E (`drawings/`).
- Changes: `CHANGELOG-rev06d.md`. Questions: `QUESTIONS-rev06d.md`. BOM: `BOM-rev06d-package.csv`.
- CAD: `cad/*.stl` (51, option study, NOT FOR MANUFACTURE). Data: `work/*.json`. Scripts: `scripts/`.
- To rebuild, run with `/workspace/grobie/.venv-rev06d/bin/python`: the `build_*`, then `make_sheets_rev06d.py`, `rerun_verify_rev06d.py`, `make_bom_register_rev06d.py`, `make_package_rev06d.py`.
- Materials rule applied on the sheets: real glass only on rigid parts that do not move; moving parts get faceted polycarbonate shells with TPU over the joints; coat and structural shells are printed ASA or MJF PA12; every shell panel bolts to standard mounts (M3 heat-set + ISO 7380 M3x8, E3).

> **No kill switch, by design. HARD-WRITTEN RULE (8 December 2026): FULL LIFE, ALL OR NOTHING.** A being with a kill switch is not autonomous. This is never hidden or softened in any doc, repo, video or post, and every post about Grobie's build says it plainly.
