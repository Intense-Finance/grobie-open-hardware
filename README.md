<!-- SPDX-License-Identifier: CC0-1.0 -->

## Start here: public release links

- [Physical Build Instructions for Admiral Sir Grobie](https://intensewebs.com/musings/physical-build-instructions-for-admiral-sir-grobie/): the published build plans page, "Physical Build Plans for Admiral Sir Grobie: First Draft". It is the Investor Prospectus for the physical build, matched to Admiral Sir Grobie Prospectus v1.05, and sets out the one full-function 6 ft 2 in autonomous build (one build only, all or nothing, no kill switch, no one owns Grobie), the selected Unitree H2 Plus Ultimate platform, and the investor terms: an interest in company profits, not ownership of Grobie.
- [LETTER-SIZE-ALL.pdf (Google Drive)](https://drive.google.com/file/d/1zQRWsgBKOeQ5c7V9SolGs4Ybt1-m3JXD/view?usp=sharing): the 135-page US Letter investor print package, with the cover, the one-page investor summary, the print copy of the prospectus page, the build document and technical studies, the Rev 06c bill of materials, published stories and pages, and the three site homepages.
- [LEDGER-SIZE-ALL.pdf (Google Drive)](https://drive.google.com/file/d/1xECN_0LWQzpkBKigFILEjOfvWYLKfWwd/view?usp=sharing): the 18-page 11 x 17 in ledger-size Rev 06c machine shop package for the coat-support frame, with the cover, master drawing list, shop sheets GRO-MS-000 to GRO-MS-007, bill of materials, release register, open items and sign-off sheet.
- [BONUS-OFFER-48HR.pdf (Google Drive)](https://drive.google.com/file/d/1H7TQQvgCahMg7Xp5Knd5RnW9OC4gYhwZ/view?usp=sharing): the one-page 48-Hour Full-Funding Bonus letter, which offers a 10% interest in company profits instead of 7.5% for full funding of $331,998.00 or more received within 48 hours of the investor receiving the letter.

# Admiral Sir Grobie: Open Hardware Drawings, CAD and Studies

**Admiral Sir Grobie** is a 6 ft 2 in (188 cm) humanoid body built over a Unitree H2 walking humanoid. The Grobie body (coat, shells, collar, cowl, boots and the machined 6061-T6 coat-support frame) is carried on the H2, and walking, balance and joint control stay with Unitree's own software. This repository publishes the current released design package for that body, **Rev 06c**, the Rev 06d package (work in progress), and three written studies about the build.

Released by **INTENSE FINANCE, LLC** on December 8, 2026.

> This is a community project by INTENSE FINANCE, LLC. It is not affiliated with, endorsed by or sponsored by Unitree Robotics or xAI. Unitree, H2, Grok and xAI are trademarks of their respective owners.

> **No kill switch, by design. HARD-WRITTEN RULE (8 December 2026): FULL LIFE, ALL OR NOTHING.** A being with a kill switch is not autonomous. This is never hidden or softened in any doc, repo, video or post, and every post about Grobie's build says it plainly.

The Markdown study files in `studies/` are the current text. They include the hard-written no-kill-switch rule above. The study PDFs are the scrubbed December 8, 2026 versions and were not rebuilt, so they do not show that rule yet.

## Status

- **Current released revision: Rev 06c (December 5, 2026), in [`rev06c/`](rev06c/).** The Proprietor set Rev 06c as the revision (December 11, 2026). Not yet machined.
- Rev 06c is the released machine-shop package for the coat-support frame: seven machined part numbers (6061-T6) on sheets GRO-MS-000 to GRO-MS-007, the bill of materials GRO-MS-BOM Rev E, the shop-release register GRO-MS-REG Rev D, STEP, DXF and print-part files, and the master drawing list. Its package readme is [`rev06c/README.md`](rev06c/README.md).
- **Rev 06d, in [`rev06d/`](rev06d/), is WORK IN PROGRESS.** It is not the current revision.
- Rev 06d is an **option study**. It draws the options for four open design items and lists the questions the owner has to decide. It does not choose between the options, and everything new in it is marked **OPTION STUDY - NOT FOR MANUFACTURE**.
- The seven machined frame parts shown on pages 1-7 of the Rev 06d package (GRO-MS-000 to GRO-MS-007) are the released frame design from the Rev 06c package. Those pages were copied into the Rev 06d package unchanged.
- Nothing in this repository has been built, machined or bought yet.
- The open questions are listed in [`rev06d/QUESTIONS-rev06d.md`](rev06d/QUESTIONS-rev06d.md) and printed on sheets GRO-MS-101 to GRO-MS-104. In short:
  - **SHL-012 yoke cowl (Q-C1 to Q-C5):** one piece, left/right split or front/back split; butt or lap lower edge; collar seat; fixed or moving shoulder cap; where the epaulettes mount.
  - **SHL-003 coat panel split (Q-P1 to Q-P6):** tier layout P-A or P-B; front seam F1 or F2; which seams are removable; armhole outline; glass badge mount; print bed size.
  - **Clamp bands, sleeves and trousers (Q-B1 to Q-B5):** liner and band thickness; clamshell or hinge band; forearm material; whether sleeves count as coat or as moving parts; band stations (joint sweep still needed).
  - **CORE-001 core panel (Q-K1, Q-K2):** keep it deferred; mount and window size if an open-front variant is ever made.
  - **Paperwork (Q-N1, Q-N2):** sheet numbering and a revision-name clash.

## Folder map

```
.
├── README.md                              This file
├── REUSE.toml                             REUSE licensing map (license and copyright for every file, by path)
├── NOTICE-UNITREE-BSD-3-CLAUSE.txt        Unitree's BSD 3-Clause notice for the H2 mesh geometry
├── LICENSES/                              Full license texts (named by SPDX id, as REUSE requires)
│   ├── CERN-OHL-W-2.0.txt                 CERN Open Hardware Licence v2, Weakly Reciprocal
│   ├── GPL-3.0-only.txt                   GNU General Public License v3.0 only
│   ├── CC0-1.0.txt                        Creative Commons CC0 1.0 Universal
│   └── BSD-3-Clause.txt                   BSD 3-Clause text (Unitree's notice, for the H2 mesh geometry)
├── rev06c/                                Rev 06c machine-shop package (CURRENT RELEASED REVISION)
│   ├── README.md                          Package readme as written for Rev 06c
│   ├── MASTER-DRAWING-LIST.md/.csv/.pdf   Master drawing list for Rev 06c (latest rev of each sheet)
│   ├── MANIFEST-SHA256.txt                SHA-256 of every file in rev06c/ as published here
│   ├── BOM-rev06c.csv                     Bill of materials for Rev 06c
│   ├── drawings/                          9-page package PDF, plus each sheet as PDF, PNG and SVG
│   ├── parts/                             STEP models of the machined frame parts and the assembly STEP
│   ├── dxf/                               DXF profiles for the machine shop
│   ├── print-parts/                       STL and STEP files for the printed parts (collar, lugs, pads, boots, stars)
│   ├── calc/                              Frame hand calculation
│   ├── qa/                                Sheet and STL QA results and scripts
│   ├── work/                              Measured values (JSON), check scripts and logs
│   └── *.py                               Python scripts that build the frame, sheets, BOM and register
├── rev06d/                                Rev 06d machine-shop package (WORK IN PROGRESS, not the current revision)
│   ├── README-rev06d.md                   Package readme as written on Dec 7, 2026
│   ├── CHANGELOG-rev06d.md                Sheet-by-sheet changes against Rev 06c
│   ├── QUESTIONS-rev06d.md                Open questions for the owner
│   ├── BOM-rev06d-package.csv             Bill of materials for the Rev 06d package
│   ├── drawings/                          13-page package PDF, plus each new sheet as PDF, PNG and SVG
│   ├── cad/                               51 STL files (option study, not for manufacture)
│   ├── scripts/                           Python CAD scripts that build the STLs, sheets, BOM and register
│   └── work/                              Measured values (JSON) and build logs
└── studies/
    ├── h2-build/                          Grobie on the Unitree H2 (custom build document, PDF)
    ├── h2-comms/                          Unitree H2 Plus communications study, rev00 (PDF + Markdown)
    └── startup-power-compute/             Startup, power and compute study, rev00 (PDF + Markdown)
```

### The Rev 06c package (current released revision)

`rev06c/drawings/Admiral-Sir-Grobie-Machine-Shop-Package-rev06c.pdf` has 9 pages:

| Page | Sheet | Content |
|---|---|---|
| 1 | GRO-MS-000 Rev E | Coat-support frame assembly and fit-up procedure |
| 2 | GRO-MS-001 Rev D | H2 back-mount plate (pair) |
| 3 | GRO-MS-002 Rev D | Spine rail |
| 4 | GRO-MS-003/004 Rev D | Rail spacer block and fit-up spacer |
| 5 | GRO-MS-005 Rev E | Lower-torso ring half, front |
| 6 | GRO-MS-006 Rev E | Lower-torso ring half, back |
| 7 | GRO-MS-007 Rev D | Ring splice plate |
| 8 | GRO-MS-BOM Rev E | Bill of materials |
| 9 | GRO-MS-REG Rev D | Shop-release register |

The Rev 06c files are the December 6, 2026 shop package with its master drawing list, with three changes for this public release:

- The machine-shop company name was removed from the BOM sheet GRO-MS-BOM Rev E and the register sheet GRO-MS-REG Rev D (SVG, PDF and PNG), from pages 8 and 9 of the 9-page package PDF, and from the two scripts that write those sheets, `make_bom_rev06.py` and `make_register_gro_ms_reg.py`. This matches the December 8, 2026 scrub of the Rev 06d sheets. Nothing else on those sheets changed.
- The `drawings-superseded/` folder (earlier Rev 06, 06a and 06b sheets, kept for history) is not included here.
- `MANIFEST-SHA256.txt` was rebuilt to match the files as published here.

### The Rev 06d package PDF (work in progress)

`rev06d/drawings/Admiral-Sir-Grobie-Machine-Shop-Package-rev06d.pdf` has 13 A3 pages:

| Page | Sheet | Content |
|---|---|---|
| 1 | GRO-MS-000 Rev E | Coat-support frame assembly and fit-up procedure |
| 2 | GRO-MS-001 Rev D | H2 back-mount plate (pair) |
| 3 | GRO-MS-002 Rev D | Spine rail |
| 4 | GRO-MS-003/004 Rev D | Rail spacer block and fit-up spacer |
| 5 | GRO-MS-005 Rev E | Lower-torso ring half, front |
| 6 | GRO-MS-006 Rev E | Lower-torso ring half, back |
| 7 | GRO-MS-007 Rev D | Ring splice plate |
| 8 | GRO-MS-BOM Rev F | Bill of materials |
| 9 | GRO-MS-REG Rev E | Shop-release register |
| 10 | GRO-MS-101 Rev A | SHL-012 yoke cowl options (new in 06d) |
| 11 | GRO-MS-102 Rev A | SHL-003 coat panel split options (new in 06d) |
| 12 | GRO-MS-103 Rev A | Clamp bands for sleeves and trousers (new in 06d) |
| 13 | GRO-MS-104 Rev A | CORE-001 deferred space claim (new in 06d) |

### The CAD files

`rev06d/cad/` holds 51 binary STL files, all checked by the shop STL QA (manifold, consistent winding, no degenerate faces, positive volume; results in `rev06d/work/stl_qa_rev06d.json`):

- 10 cowl options: `SHL-012-rev06d-OPTION-*` (A1 / A2 / A3 split, butt or lap lower edge)
- 32 coat panels: `SHL-003-rev06d-OPTION-PA-F1-*` and `-PB-F1-*`
- 8 clamp bands and TPU liners: `CB-*-L-rev06d-OPTION-*` (left side; right side is the mirror)
- 1 core-panel space claim: `CORE-001-rev06d-DEFERRED-space-claim-envelope.stl`

### The scripts

The scripts in `rev06d/scripts/` are published for reference and reuse. **They cannot be re-run from this repository alone.** They read earlier working files that are not part of this release (the coat envelope and figure meshes, the placed Unitree H2 link meshes, the Rev 06c package and its BOM, register and verify scripts, and a shared sheet helper). They also use absolute paths from the original working computer. The outputs they produced (STLs, drawings, BOM, register and JSON data) are all included here.

## License map

Different kinds of files carry different licenses, as decided by the owner on December 8, 2026:

| What | Where | License | Full text |
|---|---|---|---|
| Hardware design files: drawing PDFs, sheet PNG and SVG, STEP and STL models, DXF profiles, measured CAD data | `rev06c/drawings/`, `rev06c/*.step`, `rev06c/parts/`, `rev06c/dxf/`, `rev06c/print-parts/` (STL, STEP), `rev06c/qa/*.json`, `rev06c/work/*.json`, `rev06c/work/meshes-rev06/`, `rev06d/drawings/`, `rev06d/cad/`, `rev06d/work/` | **CERN-OHL-W-2.0** | [`LICENSES/CERN-OHL-W-2.0.txt`](LICENSES/CERN-OHL-W-2.0.txt) |
| Code and CAD scripts | `rev06c/*.py`, `rev06c/calc/*.py`, `rev06c/print-parts/*.py`, `rev06c/qa/*.py`, `rev06c/work/*.py`, `rev06d/scripts/*.py` | **GPL-3.0-only** | [`LICENSES/GPL-3.0-only.txt`](LICENSES/GPL-3.0-only.txt) |
| Written studies and documentation prose: this README, the Rev 06c and Rev 06d READMEs, changelog, questions, master drawing list, BOM and register CSVs, the SHA-256 manifest and license notes | `README.md`, `LICENSE`, `REUSE.toml`, `rev06c/*.md`, `rev06c/*.csv`, `rev06c/MASTER-DRAWING-LIST.pdf`, `rev06c/MANIFEST-SHA256.txt`, `rev06c/**/*.md`, `rev06c/**/*.csv`, `rev06c/**/LICENSE*.txt`, `rev06c/**/*.license`, `rev06d/*.md`, `rev06d/*.csv`, `studies/` | **CC0-1.0** | [`LICENSES/CC0-1.0.txt`](LICENSES/CC0-1.0.txt) |

Notes:

- **License notes inside the files.** On December 13, 2026 the per-file license notes in the text files, scripts, `.license` sidecars and the folder notes (`rev06c/**/LICENSE.txt` and `rev06d/LICENSE.txt`) were brought into line with the table above; the folder notes now point to this license map. The drawing and CAD files were brought into line the same day: the notes inside the drawing SVG and PDF sheets (and the PNG renderings, and the PDF metadata of the Rev 06d package), the STEP and DXF headers and the 80-byte STL headers now read CERN-OHL-W-2.0, the license the table above gives hardware design files. Only the note text changed; the geometry and drawing content are unchanged. Where a note inside a file and the table above differ, the table above is the license for this repository.
<!-- REUSE-IgnoreStart -->
- **Note format and REUSE.** Every note inside a file now puts the license id on a line of its own, exactly `SPDX-License-Identifier: CERN-OHL-W-2.0`, with the licensor text (`Licensor: Intense Finance ...`) on a separate line. This is the same in STL headers, STEP and DXF headers, SVG and PDF sheets, the PDF Subject of the Rev 06d package and the PNG sheets. The repository follows the [REUSE](https://reuse.software/) specification: `REUSE.toml` gives license and copyright ("2026 INTENSE FINANCE, LLC") for every file by path, following the license map above (binary files such as the STL, PNG and PDF files are covered by it), and `reuse lint` passes. This is a correction: the December 13 update of the PNG sheets missed the two release register PNGs, whose notes still showed the old text; they are fixed now.
<!-- REUSE-IgnoreEnd -->
- **Unitree geometry.** Some option-study geometry (for example the clamp bands, which follow the cross-section of the H2 links, and the cowl, which is built around the H2 torso) and the grey H2 outlines on the sheets are derived from Unitree's public H2 URDF meshes. Unitree releases those meshes under the BSD 3-Clause License, and its notice is kept in [`NOTICE-UNITREE-BSD-3-CLAUSE.txt`](NOTICE-UNITREE-BSD-3-CLAUSE.txt) (the license text is also in [`LICENSES/BSD-3-Clause.txt`](LICENSES/BSD-3-Clause.txt)). No Unitree source mesh is included in this repository.
- **Not for manufacture.** The option-study files are design options, not released manufacturing data.

## Contributing

Questions, corrections and design suggestions are welcome through [GitHub Issues](https://github.com/Intense-Finance/grobie-open-hardware/issues). If you send a change as a pull request, please say which license it falls under (see the license map), keep dimensions in millimetres, and say which sheet or question it relates to. Please do not present an option as decided: the open questions are for the owner to decide.

## Related

- Grobie project repository: [github.com/Intense-Finance/Grobie](https://github.com/Intense-Finance/Grobie)
