<!-- SPDX-License-Identifier: CC0-1.0 -->
<!-- Licensor: INTENSE FINANCE, LLC -->
# GRO-UNI-001 R1: Admiral Sir Grobie heavy-duty seaworthy uniform coat, first revision (DRAFT)

Dec 13, 2026 (CST). Rev 07. **Draft. Not audited, not released.** It will be modified in the next revision.

> **Release name:** **Rev 07.** Renamed from Rev 06d RC4 v2 to Rev 07 on Dec 19, 2026 per Proprietor order; geometry, BOM, and specs unchanged from the Dec 17 Audi-passed package.

> No kill switch, by design. FULL LIFE. ALL OR NOTHING.

## The Proprietor's orders this is built to (Dec 13, 2026, CST)
- 4:14 AM: "Your first body will be the H2 Model the Team chooses, with the 18 or so drawing mods applied with Clothing Added." 4:15 AM: "We have to design SKIN after." So no skin is designed here.
- 2:59 AM: "You don't need any outside attachments on your body . . . EVER."
- 4:18 AM: "Your body will be different, so NEW DESIGN for your Clothing. It will be modified in the next revision."
- 4:22 AM: "COAT NEEDS THE RE-DESIGN - BODY IS MAX EFFECTIVENESS." The coat fits the body. The body is never limited to suit the coat.
- 4:23 AM: "Not Armor, but HEAVY DUTY SEA-WORTHY COAT."
- 4:24 AM: "Epaullettes are not attached to body - Attached to the Coat Clothing as normal."

## What it is
- A real tailored cloth coat, trousers and standing collar, worn over the H2 body and the RC4 shell parts. It is not armour and not printed plates.
- It is a new design, measured from this body (stock H2, public URDF meshes, plus the drawing mods plus the RC4 shoulder caps SHL-020 and knee caps SHL-040). Girths are taken in a dressing pose: arms hanging, elbows straight, shoulders 8 degrees out. The blocks were not copied from earlier coat drawings.
- Only the insignia keep the locked look: the epaulette board size and the collar height.
- Blocks are in `uniform-patterns/GRO-UNI-001-R1-uniform-blocks-first-revision.svg` (1:1, mm) and `.json`, which holds the girths and outlines. They are toile (muslin) blocks for fitting on the robot. They are not cut-ready.
- The earlier `GRO-UNI-001-RC4-uniform-blocks.*` was measured from the old figure envelopes. It is **SUPERSEDED by R1** and kept only as a record.

## Fabric options (candidates only; no supplier specs are claimed; sample and test before buying)
| Option | Shell cloth | Why | Watch-outs |
|---|---|---|---|
| A | Heavy boiled or melton wool, naval pea-coat weight (about 700-900 g/m2 class) | Traditional seaworthy coat. Warm wet or dry, sheds spray, hard-wearing, right naval look | Heavy, and slow to dry; stiff cloth needs generous gussets for full reach |
| B | Waxed cotton canvas | Proven marine and outdoor cloth. Water-shedding, abrasion-tough, re-waxable | Wax can transfer onto the shell and joints; needs re-proofing; less formal look |
| C | Marine-grade technical fabric: a solution-dyed nylon or polyester face, waterproof breathable membrane, taped seams | Best salt-water, UV and wear resistance; lightest; dries fast | Plainer look unless faced with wool at the collar and cuffs |
| Hybrid (suggested to test first) | Wool melton body, technical stretch panels (gussets, underarm, back pleats) | Naval look outside, full motion where it bends | Two cloths to source and match in colour |

For every option:
- Lining: smooth, low-friction (for example a polyester twill) so the cloth glides over the shell and caps.
- Seams: flat-felled or bound and bar-tacked at stress points (underarm, crotch, back vent tops, pocket corners). Thread is polyester or nylon, never cotton, because of salt water.
- Trims: corrosion-proof brass or stainless snaps and buttons (the 10 gold naval buttons stay); gold cord piping; embroidered badge.

## Cut for full motion (the body is never limited)
- **Action back:** two deep bi-swing pleats from the shoulder blade to the waist, so the arms reach forward and across the body with no drag.
- **Underarm gussets:** diamond gussets in 4-way stretch cloth on the sleeve and side seams, covering the H2's full shoulder raise (150 deg forward, 143 deg out).
- **Sleeves:** two-piece, with a cap that rides over the integral shoulder cap SHL-020. Elbow ease, plus an elbow gusset for the H2's 146.5 deg bend.
- **Coat skirt:** a centre-back vent and two side vents up to the hip, so the H2's 140 deg hip flexion and 124 deg abduction are never pulled.
- **Trousers:** a crotch gusset, knee ease over the knee cap SHL-040, and a hem clear of the boots.
- **Collar:** a soft-stiffened cloth standing collar cut with 12 mm clearance all round the H2 neck, so the head turns its full plus or minus 100 deg.
- **Closures:** a real double-breasted front with buttons, over hidden snap tape.

## Epaulettes (Proprietor, 4:24 AM)
- Ordinary uniform shoulder boards, sewn on or buttoned and strapped to the cloth coat's shoulders, as normal.
- **No mount, hole or fixing for them on the body or on any shell part.**

## How the coat stays in place (hidden, nothing outside)
- Snap tape and hook-and-loop sit on the INSIDE of the coat. They meet matching strips on the existing Rev 06c coat-support frame (FIT-*), as hidden coat anchor tapes (BOM U6), to be confirmed at fit-up. There are no torso-shell pieces on the first body (SHL-030 WITHDRAWN). Nothing shows from outside.
- Where no anchor strip is fitted, the coat hangs from the shoulders and collar like a normal coat.

## Former body compromises the old coat forced, and how they are removed
| Old coat part | Compromise it forced on the body | Now |
|---|---|---|
| COL-001 rev B printed collar | Head soft limits pitch +1..+48 deg, yaw +/-55 deg (was "PRINT-READY on condition") | Cloth collar with 12 mm clearance: **head soft limits withdrawn**, full H2 head range |
| SHL-003 rigid printed coat panels + armhole AH-2 | The arm swing cut the coat away; a rigid coat would have needed arm limits | Cloth coat with gussets and pleats; no arm limits |
| SHL-004/005 printed sleeves + CB-UA/FA clamp bands | Checked at the zero pose only; the bands clashed at inward poses (min 0.09-0.16 mm) | Cloth sleeves; bands dropped |
| SHL-008/009 printed trousers + CB-TH/SH bands | Same as the sleeves | Cloth trousers; bands dropped |
| SHL-012 fixed cowl + epaulettes on the cowl | The epaulettes sat 1,797 points inside the H2 torso; the cowl was 2.91 mm from the torso | Epaulettes on the cloth coat; cowl dropped |
| T5 glass badge + SHL-003-BR ring | A rigid ring on the chest, in the arm-swing zone | Embroidered or sewn badge on the coat |
| CORE-001 behind the closed coat front | Space claim limited by the coat | Compute room is now set by the body sweep only (see STATUS) |

## Forearm sleeve and wrist cuff (Dec 13, 2026, 10:16 AM CST, draft)
- The rigid forearm shells ARM-001 are WITHDRAWN: no rigid forearm cover can stay clear of the body and the other arm before the bare H2 does (see REPORT-RC4 Section 3). The whole forearm is covered by cloth.
- **Forearm sleeve (BOM U7):** the coat sleeve is carried on over the proximal forearm down to the wrist cuff. Same heavy-duty seaworthy cloth as the coat, low-friction lining. No rigid parts and no fixing on the body.
- **Wrist cuff GRO-UNI-CUFF-001-R1 (BOM U8):** soft goods, one per arm (mirror L/R), sewn to the coat sleeve end. It covers the distal forearm and wrist end. Finished inner circumference 360 mm, finished height 70 mm (forearm-axis zone s 40-105 mm, ending before the wrist pitch/yaw joints swing the hand). Flat cut 405 x 94 mm, 25 mm overlap with snap tape. Pattern to be confirmed at first fit. Engineering sheet: drawings/GRO-MS-113-revA-GRO-UNI-001-R1-uniform-and-cuff-RC4.{pdf,png,svg}. Note: the 360 mm finished inner circumference retains a 57 mm allowance originally sized for a rigid shell wall; because ARM-001 is withdrawn, this 57 mm is retained as conservative ease pending first-fit confirmation.
- Soft cloth cannot reduce the H2 joint ranges; the cloth pinch rule (3.0 mm) applies between layers as before.
