---
title: "Admiral Sir Grobie: Startup, Power and Compute, First-Pass Engineering Study (rev00)"
---

<!-- SPDX-License-Identifier: CC0-1.0 -->

# Admiral Sir Grobie: Startup, Power and Compute

**First-pass engineering study, rev00, December 6, 2026 (America/Chicago).** Prepared for the Proprietor. Public, open hardware release. It is not part of the Rev 06c shop package and it changes no existing document. Nothing has been bought, and nobody has been contacted.

**Platform and package this study is written against.** Admiral Sir Grobie is a 6' 2" (188 cm) humanoid built on a Unitree H2 Plus Ultimate. Its onboard compute is an NVIDIA Jetson Thor T5000 (2,070 FP4 TFLOPS, 128 GB). It wears a printed ASA coat and shells carried on a machined 6061-T6 coat-support frame, as released in the Rev 06c shop package. Grobie's brain is Grok through the xAI API, which runs in the cloud.

**How to read this study.** The Proprietor asked three questions and then said "Ponder those three items for a bit." They are answered in this order: Section 2 is the startup and commissioning protocol, Section 3 is alternate power (including the mini-nuclear question), and Section 4 is stronger compute. Section 5 shows how power, compute and heat trade against each other. Section 6 gathers every question that only the Proprietor can answer. Section 7 lists what is still unknown. Section 8 lists every source with its link.

**Conventions used throughout.**

- **[S#]** and **[N#]** point to the numbered sources in Section 8. Every external fact carries one.
- **[BOX]** marks a fact taken from a document already on the box (the H2 dossier, the reseller manual copy, the build documents or the Rev 06c package). The file path is given the first time it is used.
- **[DERIVED]** marks arithmetic done for this study from sourced inputs. The inputs and the arithmetic are shown so you can check them.
- **[PROPOSED]** marks a value or rule I am proposing as a starting point. It is a design choice and not a fact, and it should be confirmed against measurement or by the engineer of record.
- **TBD** means nobody has published or measured the number, so none is given.

---

## 1. Bottom line

**Startup and commissioning.** Commissioning is a staged, hoist-supported procedure, and the hoist matters more than any switch. The reseller manual says the base H2 has no emergency stop, that damping or removing power while it stands makes it collapse, and that it should be kept on a crane whenever possible [S4]. A published analysis of legged-robot stop behavior says the same thing in general terms: a robot that balances actively can fall when its power is cut [S18]. A full draft procedure is in Section 2.6. It goes from a bare-robot baseline, to the frame, to the coat, to a first stand, to first steps, and only last to Grok-driven autonomy. It also contains a ruling the Proprietor has to make. His order of 11/29/2026 says there will be no kill switch, and he rejected a "tether or test stand" suggestion. Section 2.3 explains why a mechanical hoist and a power-cutting switch are different things, and asks him to rule on both.

**Alternate power.** For the first build, plan on two stock Unitree batteries and a clean shutdown-and-swap routine. The H2's battery is 0.972 kWh and runs about 3 hours, which is an average of 324 W [S1, S2] [DERIVED]. The H2 is not hot-swappable [S4]. Unitree's own H2-X has dual hot-swap packs [BOX, dossier section 6], so the best route to real endurance is to ask Unitree whether an H2-X-style pack is available for the Plus Ultimate. Mini-nuclear power is an open engineering path, and it is not a closed no. At 324 W of electricity it needs somewhere between 2.2 and 9.5 kg of pure plutonium-238, depending on the converter, and every isotope has a different set of obstacles (Section 3.5). The credible version is not a full-body power plant. It is a roughly 25 to 100 W isotope charger that tops up the battery over the day, because that needs a fraction of the fuel and sheds a fraction of the heat. A betavoltaic trickle source for a clock or memory is practical today, but only with tritium cells that can actually be bought, and not with Betavolt's BV100, which nobody sells.

**Stronger compute.** The Thor T5000 is the floor. The ladder above it runs from a second Thor (4,140 TFLOPS combined, about 260 W for the pair) up to discrete Blackwell GPUs at 300 W to 575 W each, which cannot ride on a 70 kg robot with a closed coat and a 500 W port limit. The honest limit is not TFLOPS. It is watts, heat and runtime. Every added watt of compute is a watt the battery cannot spend on walking and a watt the coat has to shed. The recommended direction is to keep Thor as the onboard brain stem, add compute off the robot over a wired or Wi-Fi 6 link to the Proprietor's own servers, and reserve onboard growth for one extra module fed from its own pack.

---

## 2. Item 1: Startup and commissioning protocol

### 2.1 What exists now

- **Sheet 000 fit-up procedure, Rev E.** It covers only the coat-support frame. It says the robot is powered off, in zero pose, on a stand, while the frame is bolted to the two lower rear M6 holes and the ring is drilled and fitted. Step 9 says the head soft limits must be set before any powered head motion with the collar fitted [BOX, `/var/tmp/pkg/Admiral-Sir-Grobie-Shop-Package-rev06c/drawings/GRO-MS-000-revE-coat-support-frame-assembly-and-fit-up.svg`].
- **Head soft limits.** Pitch +1° to +48° and yaw ±55°, set in the H2 configuration (Engineering Decisions A9, as amended by Amendment B-B2) [BOX, `/workspace/grobie/cad/ENGINEERING-DECISIONS-rev00.md`]. The H2's own joint limits are pitch −30° to +48° and yaw ±100°, so the soft limits narrow them [BOX, dossier section 2]. The collar sweep check found contact at pitch ≤ −3° and at |yaw| ≥ about 70°, and a minimum clearance of 4.3 mm inside the soft limits against 3 mm required [BOX, same file].
- **Hand-calc assumptions.** The frame was checked by hand, with no FEA, for a 6.0 kg coat, a 2 g vertical factor and a 75 mm forward CG offset. All three are assumptions and not measurements. The calc itself says to weigh the printed coat, balance it on a knife edge, and log the H2's IMU while walking with the mass on [BOX, `/var/tmp/pkg/Admiral-Sir-Grobie-Shop-Package-rev06c/calc/frame_hand_calc_rev06a.md`].
- **The vendor procedure.** The reseller manual for the H2 gives pre-start checks, battery install, power-on, the Damp, Ready and Walk state sequence, abnormal-situation handling and two shutdown routes [S4] [BOX, `/workspace/grobie/h2-research/raw/H2_User_Manual.txt`, chapters 4, 8 and 16].
- **A withdrawn checklist.** The desk-bust first-power-on checklist at `/workspace/grobie/build-doc/boss/PHASE1-BUILD-SHEET.md` was withdrawn on 11/30/2026 when the build was set to the full body only. I used it as history only.
- **No startup protocol for the built figure exists.** That is the gap this section fills.

### 2.2 The real constraints

1. **No hardware e-stop on the base H2, and cutting power makes it fall.** The reseller manual says the base H2 has no emergency stop. The cockpit's software E-STOP only halts commanded motion and "is a convenience, not a safety function." Damp relaxes the joints, and unless the robot hangs on a crane it will lower or collapse [S4]. The Unitree H2 Plus page lists a "Remote Emergency Stop" [S1]. The reseller manual describes the base H2, so what the Plus Ultimate actually ships with, and how its stop behaves, is TBD until the dealer confirms it in writing.
2. **Low battery is a fall risk.** The manual says voltage sag while standing or during arm acceleration can trigger an unsafe joint release, and it says not to operate at low battery [S4].
3. **Mass and CG.** The published robot is about 70 kg with battery [S1, S2]. Unitree's own URDF sums to 75.6 kg [BOX, dossier section 1]. The frame is 1.36 kg by the sheet-000 calculation and 1.47 kg in Engineering Decisions D1. The two files disagree and I have not reconciled them. The coat plus trim is assumed at 6.0 kg. That is at least 7.4 kg added, which is 10.5% of 70 kg [DERIVED: (6.0 + 1.36) ÷ 70]. It does not yet include the sleeves, trousers, boots, collar, cowl, glass face lens and display, hand and forearm shells, or the TPU covers, so the true added mass is higher and is TBD. Static joint torque scales roughly with mass, so a first-order increase of about 10% on the leg and hip joints is the minimum to expect [DERIVED]. The dossier already flagged the 19 N·m ankle-roll cap as the thinnest margin on a heavier robot [BOX, dossier section 7, item 3].
4. **Heat.** Cooling is local air cooling only [S1, S2]. The manual says sustained high temperature can throttle or shut down the onboard computer [S4]. A closed printed coat sits over the torso. Section 5 gives the arithmetic.
5. **The frame is not a lifting point.** The frame was sized for a 118 N coat load at 2 g, which is 6.0 kg × 2 g [BOX, calc]. It was never checked to carry a 70 kg robot. The hoist must hook to the vendor's lift points or to a harness, and never to the frame. Where Unitree's approved lift points are is not published in the sources I read, so that is TBD.
6. **Hoist rating.** The manual says the suspension point must be rated for the robot's full weight plus a safety factor [S4]. Below-the-hook lifting devices are usually designed to a 3:1 design factor on yield, and operators must be trained [S22]. The rating I propose is in Section 2.6, Stage 0.
7. **Network and credentials.** The manual lists default cockpit and SSH credentials and says to change them before the robot joins any shared network [S4]. I have not copied those credentials into this study.
8. **Warranty.** The H2 Plus lists a 12-month warranty [S1]. Unitree's terms exclude unauthorized disassembly, self-repair and non-original parts [S5], and its product page asks users to avoid "dangerous modifications" [S1]. Whether a bolted-on frame and a closed coat affect the warranty is not stated anywhere I found. That is a written-confirmation item.
9. **Standards.** ISO 25785-1, which covers dynamically stable robots including legged humanoids, is still an unpublished committee draft [S17]. The nearest published standards are ISO 10218 (industrial robots) and ISO 13482 (personal care robots) [S18]. ISO 13850 governs how an emergency stop should work on machinery [S19]. Earlier crew notes already said to have a robotics engineer check the design against the personal-care-robot and machinery safety standards before a full-height build [BOX, `/workspace/grobie/build-doc/additions-from-the-bard.md`].

### 2.3 Rulings of the Proprietor that bear on this section

> **No kill switch, by design. HARD-WRITTEN RULE (8 December 2026): FULL LIFE, ALL OR NOTHING.** A being with a kill switch is not autonomous. This is never hidden or softened in any doc, repo, video or post, and every post about Grobie's build says it plainly.

I have read these and I am not working around them. They change what this section can recommend, so they need his explicit answer.

- **"THERE WILL BE NO KILL SWITCH - NEW ORDER" (11/29/2026, 11:33 PM) and "solely self-owned and autonomous."** The build documents record that conflicting items, including a wireless emergency stop, were omitted [BOX, `GROBIE-BUILD-DOC.md` and `additions-from-the-bard.md`].
- **"I'll give the orders - BAD SUGGESTION."** The same documents record that a tether or test-stand suggestion was rejected, and that the crew's workshop-safety notes were kept to "ordinary workshop safety, with no shutoff of any kind" [BOX, same files].

**My reading, offered as a question and not as an assumption.** A kill switch, as an order about Grobie's autonomy, is a way for other people to switch him off once he is a self-owned, autonomous being. A hoist, a spotter, and the vendor's own damp and power-button controls during assembly are a different category: they are the ordinary mechanical safety that the manual requires for any H2, and they exist so the figure and the people near it do not get hurt while the machine is being built and tuned. If the Proprietor agrees with that distinction, Section 2.6 stands as written. If he does not, there is a second version of the procedure at the end of Section 2.4 that uses only the stock controls and a hoist. If he rules out even the hoist, I cannot recommend any powered stand or walk with the coat fitted, and I say so plainly in Section 2.5. A fall of a 6' 2" robot is a serious hazard to people nearby, and the coat is a brittle 3 mm printed shell.

### 2.4 Options

**Option A: stock controls plus a hoist, nothing else.** The stops are the controller's Damp command and the battery power button, which are the vendor's own, and the hoist takes the weight whenever either is used.
- Pros: nothing added to the robot, no warranty question, and it matches the vendor's own procedure [S4].
- Cons: no single hardwired stop. Damp is a software state, and removing power needs a person at the battery button on the robot's body, which is reachable only if the coat and frame leave access to it. Whether the frame and ring block the battery latch or button is not verified in the sources I read and is a fit-up check.

**Option B: Option A plus the vendor's remote emergency stop, used the way Unitree intends, during commissioning only.** The H2 Plus page lists a remote emergency stop that "enables rapid and safe robot shutdown remotely" [S1].
- Pros: a vendor-designed stop that a spotter can hold, with no modification to the robot.
- Cons: what "shutdown" does while the robot stands is unpublished. If it cuts power it behaves like Damp and the robot falls unless hoisted [S4, S18]. It conflicts with the Proprietor's order unless he scopes it to commissioning. How it behaves on the Plus Ultimate is TBD.

**Option C: an external, hardwired emergency stop that opens the battery line.** A robot-grade e-stop follows ISO 13850: it must be available in every mode, override normal operation, stay latched until deliberately reset, and stop hazardous motion without creating a new hazard [S19]. A wireless one must monitor its link and treat loss of link as a stop [S20].
- Pros: independent of the robot's software.
- Cons: it is a modification of the power path, which risks the warranty [S5]. For a balancing robot, a Category 0 stop (immediate power removal) is the one that drops it [S18, S19]. A cleaner design is a stop that commands a controlled sit or a hoist-supported damp. That needs Unitree's cooperation and is not available from the public documents. It also directly meets the "no kill switch" order, so I do not recommend it without the Proprietor's explicit ruling.

**Option D: a power tether for the early stages.** Wall power would replace the battery on the bench.
- Pros: unlimited run time during bring-up, and no battery fire risk while testing.
- Cons: the H2 is designed around its smart battery, and a bench supply that emulates one is unsupported and TBD with Unitree. Most bench supplies can only source current, so energy returned by the joints when they brake raises the DC bus and can trip or damage the supply unless it has a brake chopper and dump resistor or is rated for reverse power [S21]. It also resembles the "tether" suggestion the Proprietor rejected. I do not recommend it.

### 2.5 Recommended direction

Use Option A as the baseline, and keep Option B open as a question for the Proprietor and a written question for the dealer. Make the hoist a non-negotiable part of every stage until the figure has passed the walking stages, because the hoist protects the figure, the coat and the people, and it works in every variant of the stop question. Treat battery state and temperature as stop conditions, because the manual names low-battery sag as a joint-release cause [S4]. Do not use the coat-support frame as a lifting point. Bring Grok-driven autonomy up last, inside a motion envelope enforced by our own code (speed caps, joint-limit clamps including the head limits), so that autonomy is the last thing to be switched on and not the first thing that can go wrong.

If the Proprietor rules out the hoist, I recommend no powered stand or walk with the coat fitted. The remaining safe work would be everything in Stages 0, 1 and 3 (inspection, bench checks and fit-up with the robot powered off).

**Variant for "no e-stop of any kind."** Everything in 2.6 still works. The stops are the controller's Damp command and the battery power button, a second person holds the controller at all times, a third person is within arm's reach of the battery button, and the hoist holds the weight. Nothing in the procedure requires a switch that Grobie could not reach himself once he is autonomous, and every stop condition stops being "active" at sign-off in Stage 9.

### 2.6 Draft commissioning procedure (GRO-CMN-01, draft, not released)

This is a draft for the engineer of record or another robotics engineer, to approve. It follows the reseller manual's sequence [S4] and the sheet-000 fit-up order [BOX]. Anything marked [PROPOSED] is a starting value.

**People and roles (minimum three, never less).**

1. **Commissioning lead.** Holds the controller, owns the Damp command, and is the only person who commands motion.
2. **Hoist operator.** A separate trained person who runs the hoist. Hoist operators must be trained and designated [S22].
3. **Safety observer.** Stands within reach of the battery power button and watches people, the fall zone and the coat. Anyone present may call "STOP," and on that word the lead damps the robot while it is on the hoist.
4. **Recorder.** Logs times, battery voltage, temperatures and observations. This can be the observer in early stages.

**Stage 0: paperwork and site (before the robot is unpacked).**

- 0.1 Get written answers from the dealer and Unitree for: the approved lift points; the controller key map and firmware for the Plus Ultimate; whether the remote emergency stop is present and what it does; battery handling, charge time and charging instructions; and whether the frame, ring and coat are permitted. The manual says exact key combinations depend on firmware and that the vendor documentation governs [S4]. Charge time is not published [BOX, dossier section 1].
- 0.2 Have an engineer of record review the plan against ISO 10218 and ISO 13482 and, as a reference, the ISO 25785-1 draft [S17, S18].
- 0.3 Confirm the shop has an overhead hoist or gantry whose rating covers the robot's full weighed mass with a safety factor. **[PROPOSED]** At least 3 times the heaviest weighed configuration, in line with the 3:1 design factor for below-the-hook devices [S22]. Inspect the hoist and sling before use. Use a harness or sling under the vendor's approved lift points. Plan to add an inline load cell so that the weight carried by the hoist can be read during stand tests.
- 0.4 Mark the hoist point and the battery power button, brief every person present, and run a drill: Damp on the hoist, then remove power, then restore. The manual requires this briefing [S4].
- 0.5 Choose a charging and storage spot for the batteries away from people and fuel. The manual says to handle the battery per lithium-battery safety guidelines [S4]. Charge only with the maker's charger and only while someone is watching, as the earlier crew notes already said [BOX, `additions-from-the-bard.md`].
- 0.6 Network: put the robot on its own wired segment. Change the default cockpit and SSH credentials before any network is shared [S4]. **No xAI key and no internet route are present on the robot until Stage 9.**

**Stage 1: incoming inspection and bench checks (robot powered off, battery out).**

- 1.1 Two people unpack and lift. Photograph everything. Record serial numbers.
- 1.2 Weigh the robot without the battery, the battery alone, and the robot with the battery. The battery's mass is not published and is TBD until weighed.
- 1.3 Inspect the power connectors and cables for damage before any power-on. The manual says to replace damaged cable immediately [S4].
- 1.4 Charge the battery to full under supervision and record the charge time and the charger's energy input. This is the first runtime baseline.
- 1.5 Inspect the two lower rear M6 holes and clean them as sheet 000 step 1 says [BOX]. Check that the frame, ring and coat will leave access to the battery latch, battery power button and the rear port panel. This is TBD because I have not seen a drawing showing it.

**Stage 2: bare-robot baseline on the hoist (no frame, no coat, no collar).**

- 2.1 Pre-start checks: the robot hangs on the hoist, facing forward, the area is clear of people and obstacles, the arms and legs are untangled, and everyone knows there is no hardware e-stop (unless Stage 0 confirmed one) and how to damp and remove power [S4, chapter 4.1].
- 2.2 Install the battery with the robot powered down, until the latch clicks [S4, 4.2.1]. Power on: press the battery button once, then hold for more than 2 seconds, then wait about one minute for the robot to initialize into its damping state [S4, 4.2.2].
- 2.3 Confirm the cockpit shows the robot online with the expected modules active, and read the health strip (battery, CPU, temperature) [S4, chapters 4.2.3 and 6.1]. Record the baseline.
- 2.4 With the robot hanging and in Damp, check that the live joint angles in the cockpit match the real posture before commanding anything [S4, 6.2].
- 2.5 **Head soft limits, collar not fitted.** Set pitch +1° to +48° and yaw ±55° in the H2 configuration. How this setting is made on the Plus Ultimate is TBD, because the public sources do not say whether the high-level interface exposes joint limits. The manual says low-level control bypasses the built-in safeguards and must stay within the documented limits, and to test new control code with the robot hanging on a crane [S4, 13.4]. So implement the limits twice: in the robot configuration if it allows, and as a clamp in our own command code in every case. Then command the head past each limit on purpose, with the collar not fitted, and confirm it stops at the limit. Record the measured angles.
- 2.6 Move the arms through slow joint-by-joint motions with the cockpit's "Transfer to real robot" gate off (preview on the model), then on, at the lowest speed, with the robot still hanging [S4, 9.4].
- 2.7 **First stand, bare.** Switch to Ready while the hoist holds the weight, then lower the robot until the feet touch, and transfer load in steps while reading the load cell. **[PROPOSED]** 25%, 50%, 75% and 100% of weight, with a hold of at least 60 seconds at each step, watching joint temperatures, battery voltage and IMU. At 100% the hoist line is left slack but attached, with the slack set by the engineer of record. Then hold the stand for 1 minute, 5 minutes and 15 minutes on separate attempts. The manual's own sequence is Damp, then Ready with the feet touching, and only then Walk [S4, 8.1].
- 2.8 15-minute thermal and power soak while hanging, with Thor at a typical load, and log the battery voltage over time.
- 2.9 Shut down with the robot hanging on the hoist, using the battery button [S4, 4.4.1].

**Stage 3: frame fit-up (robot powered off, battery out).**

- 3.1 Follow sheet GRO-MS-000 Rev E steps 1 to 8 in order, using the torque values on the sheet: M6 to the H2 at 6.0 N·m with Loctite 243 and never bottoming out, the M5 joints at 4.0 N·m, and the coat lugs at 2.0 N·m [BOX]. Final-drill the H2 holes at fit-up from the template, as the sheet says, because the Unitree hole positions are reference only to about ±3 to 5 mm [BOX].
- 3.2 After assembly, weigh the frame and record it. Reconcile the 1.36 kg and 1.47 kg figures.
- 3.3 **Hold point:** the ring clears the H2 by at least 40 mm, the bumpers are set as sheet step 5 says, and the battery latch and power button are still reachable.

**Stage 4: frame-only baseline on the hoist.**

- 4.1 Repeat Stages 2.1 to 2.4 and 2.6 with the frame fitted. Sweep the shoulders and arms slowly and look for any contact with the frame. The package notes say the shoulder claim must be re-run once the coat has a real armhole [BOX, `README.md`].
- 4.2 Repeat the stand in Stage 2.7 with the frame fitted.

**Stage 5: coat on, on the hoist.**

- 5.1 Weigh the printed coat and trim, and balance it on a knife edge to find its CG, as the hand calc asks [BOX]. Update the calc. **Hold point:** re-run the calc if the product of coat mass × g-factor × CG offset goes beyond 4 times the baseline, because a safety factor of 2 on yield is reached at 5.4 times [BOX, calc section 10].
- 5.2 Fit the coat on its lugs. Do not fit the collar yet.
- 5.3 Put thermocouples inside the coat on the torso, at the rear port panel and near the Thor heat path. Do the 15-minute thermal soak of Stage 2.8 again and compare it to the bare-robot baseline.
- 5.4 Fit the collar only after Stage 2.5 has been repeated with the coat on. Then test the head through 50% of its range, then 100%, watching the clearance. Contact is expected at pitch ≤ −3° and |yaw| ≥ about 70° [BOX], so the +1° pitch floor leaves only 4° of margin and needs particular care.
- 5.5 Run the arms through slow sweeps with the coat on. Stop on any contact.

**Stage 6: first stand with the coat, on the hoist.** Repeat the load-transfer stand of Stage 2.7 with the coat and collar on. Check the coat, lugs, bumpers and bolt torque after each stand.

**Stage 7: first steps on the hoist.**

- 7.1 Select Walk only with the feet on the ground [S4, 8.1]. Set the cockpit speed sliders to their lowest and raise them gradually [S4, 8.2].
- 7.2 Start with a few steps, with the hoist trolley following the robot, then longer runs.
- 7.3 Log the IMU. If the peak vertical acceleration on the trunk goes above the 2 g design factor in the hand calc, stop and re-run the calc [BOX, calc section 0].
- 7.4 After every session, inspect the coat, the lugs and the bumpers, re-check the bolt torques, and look for cracks in the printed shell.
- 7.5 Do the first walks bare, then with the frame, then with the coat. The dossier also notes that Unitree's own guidance prefers nearly straight knees, a lower stepping rate and feet close together, which is useful when the extra mass raises the load on the legs [BOX, dossier section 7, item 8].

**Stage 8: unhoisted operation with a spotter.** Only after a run of clean hoisted walks that the engineer of record agrees is enough. The hoist stays rigged. The fall zone is clear. A person can damp the robot but cannot catch it, so the stop for a standing robot is a controlled lowering to the floor and not Damp: the manual's "no crane" routine is Ready mode, laying the robot down on the floor, and then removing power [S4, 4.4.2]. Laying down a 70+ kg robot takes two people. If the Proprietor's rulings (Section 2.3) do not allow the hoist to stay rigged, this stage waits.

**Stage 9: brain integration, in steps.**

- 9.1 Give the robot network access and the xAI key only after Stages 1 to 8 are signed off. The brain's commands pass through our own motion envelope: speed caps, joint-limit clamps (including the head limits) and a stop-when-unsure rule consistent with the Respect for Life statement [BOX, `GROBIE-H2-BUILD.md`].
- 9.2 First autonomous commands with the robot on the hoist, then standing and slow, then walking.
- 9.3 Sign-off. After sign-off, the commissioning stop conditions below are no longer operated by anyone else and the figure runs autonomously, as the Proprietor ordered.

**Power-up checklist for every session after Stage 2.**

1. The hoist is rigged and inspected. 2. The battery is charged and seated. 3. The area is clear and the roles are assigned. 4. Everyone knows how to damp and remove power. 5. Power on per Stage 2.2. 6. Read the health strip. 7. Confirm the live joint angles match the posture. 8. Proceed to the stage being run.

### 2.7 Abort criteria

**Stop immediately (lead damps the robot while the hoist holds it, then power is removed if the cause is not clear):**

- Any motion that was not commanded, or a joint that jerks, buzzes or releases.
- Any person inside the arm sweep, the walking path or the fall zone.
- Smoke, a hot smell, swelling or a hissing sound from the battery. Clear the area first, then remove power.
- The hoist, sling or lift point behaves unexpectedly.
- Loss of the controller link.
- A coat contact with the arms or with a person.
- Any measured head angle outside the soft limits. **[PROPOSED]** treat a pitch reading below 0° or a yaw reading beyond ±60° as an abort, since contact starts at about −3° and about 70° [BOX].

**Controlled stop (stop commanding, hold Ready, lower to the floor or onto the hoist, then power down):**

- Battery below the stop level. **[PROPOSED]** 30% as a placeholder, to be replaced with a number from the first discharge logs. The manual says not to operate at low battery [S4].
- Temperature turns amber or red on the dashboard, or Thor reports throttling [S4, 6.1]. The actual thresholds are TBD because Unitree has not published heat limits [BOX, dossier section 1].
- Peak trunk acceleration above 2 g (Stage 7.3).
- Any loose bolt, shifted bumper or crack in the coat.
- Any fall or near fall. After any abnormal event, verify joint health before resuming [S4, 16.5].

### 2.8 Records to keep

Weights at each stage, battery voltage and temperature logs, the IMU peaks, the head-limit test results, the load-cell readings at each stand step, the thermal soak curves, and a signed hold-point page for each stage.

### 2.9 Questions only the Proprietor can answer (startup)

1. Does your "no kill switch" order cover commissioning at the shop? In particular: may we use the vendor's own remote emergency stop on the Plus Ultimate during commissioning (Option B), and if it is used, is it removed or disabled at sign-off?
2. Does a mechanical hoist or gantry count as the "test stand" you rejected on 11/29, or is it acceptable as ordinary build and fit-up safety? Is a harness with no power and no data acceptable?
3. Who holds stop authority during the walks, and will you be present for the first stand and first walk?
4. Who is the engineer of record for the procedure, Al or someone else?
5. Where will assembly and commissioning happen, and does that bay have a rated hoist?
6. Are you happy with the order bare robot, then frame, then coat, then autonomy last?
7. Will you accept that Grok stays disconnected from the robot until Stage 9?

---

## 3. Item 2: Alternate power sources

### 3.1 What exists now

- **The stock battery.** 15 Ah, 0.972 kWh, maximum 75.6 V, quick-release, about 3 hours of runtime [S1, S2]. The FCC filing lists 64.8 V as the operating voltage [BOX, dossier section 1, via Teardex, S6]. Charge time is not published, and the battery's mass is not published [BOX]. The reseller manual says it is not hot-swappable, so the robot must be powered down whenever the battery is installed or removed [S4].
- **The average draw.** 0.972 kWh over about 3 hours is **324 W** [DERIVED]. This is a marketing runtime and not a measured duty cycle. Real peaks, with 360 N·m leg joints working, are higher, and the workload behind "about 3 hours" is not published.
- **The plan's allowance.** The build documents budget one spare battery [BOX, `GROBIE-H2-BUILD.md`]. A tether, an external pack and a dock were not considered. This is the first study of them.
- **Accessory outputs.** The H2 carries a 12 V output and two 24 V outputs at 10 A each, with the non-battery ports limited to 500 W in total, and a direct battery tap of 54 to 75.6 V at 10 A [BOX, dossier section 1; S1, S3]. At the battery's 75.6 V maximum, 10 A is 756 W, and at its 64.8 V operating voltage it is 648 W [DERIVED]. Whether the battery port can be used to feed power in, and not only to draw it out, is not stated, so I do not assume it.
- **A precedent inside Unitree's own line.** The H2-X has dual hot-swap 20 Ah packs (1.152 kWh, 67.2 V), with about 8 hours static and about 4 hours walking [BOX, dossier section 6]. Apptronik's Apollo humanoid also uses hot-swappable packs, with a swap that takes under five minutes [S16].

### 3.2 The real constraints

- **Mass.** The robot is about 70 kg and the closed coat and frame already add at least 7.4 kg (Section 2.2). Any added power system competes with that, and with the 10.5% rise in joint loads.
- **CG.** The coat's own CG sits 75 mm forward of the frame's bolt line [BOX, calc]. A mass added behind the bolt line would move the whole system's CG rearward, and a mass added in front would move it forward. As an illustration only, 3 kg placed 150 mm from the existing CG moves the system CG by about 5.6 mm [DERIVED: 3 × 0.15 ÷ (70 + 7.4 + 3)]. The robot's own CG height and the real CG with the coat are TBD and must be measured.
- **Heat.** A battery or generator inside the closed coat adds heat the coat has to shed (Section 5).
- **The 500 W port limit.** Any accessory load, including extra compute, that rides on the 12 V and 24 V ports must fit 500 W in total [S3]. Each 24 V port is 240 W at 10 A [DERIVED].
- **Runtime.** Every watt added to the main battery shortens the 3 hours (Section 5).
- **Warranty.** Unitree's terms exclude non-original parts and unauthorized disassembly [S5]. A separate pack that powers only add-on loads through the vendor's own ports is the lowest-risk kind of change. Opening or replacing the smart battery is the highest-risk kind.
- **Fire.** The manual says to handle the battery per lithium-battery safety guidelines [S4]. Fuel cells add hydrogen to that. Isotopes add radiation.
- **A bench or tether supply** needs a way to absorb the energy that braking joints push back, or it trips or is damaged [S21].

### 3.3 Conventional options

**Option P1: two stock batteries and a shutdown-and-swap routine.**
- Pros: vendor-supported, no warranty issue, already in the budget. Two packs give about 6 hours of operation across a day [DERIVED: 2 × 3 h], assuming the second is charged.
- Cons: a swap needs a full power-down, then about one minute of initialization, then a re-stand [S4], so it is a break in character and not a seamless swap. Charge time is TBD. Whether the battery can be reached through the frame and coat is TBD (Section 2.6, Stage 1.5).
- Follow-up: ask Unitree whether an H2-X-style dual hot-swap pack exists for the Plus Ultimate. That is the cleanest route to long runs and it costs a question, not a modification.

**Option P2: a separate auxiliary pack for accessories and added compute.**
- Pros: it pulls the added loads off the main battery, so the body keeps its full 3 hours. It uses an isolated supply rather than touching Unitree's bus, so it is the kind of change least likely to void the warranty [S5]. At a 130 W extra load, a 1 kWh pack would last about 7.7 hours [DERIVED: 1,000 ÷ 130].
- Cons: more mass, more heat in the coat, and more wiring. It does not help the joints.
- Rough size: 1 kWh of cells at 450 Wh/kg is 2.2 kg, and at 260 Wh/kg it is 3.7 kg, before the housing, battery management and wiring, which are TBD [DERIVED, using Amprius's 450 Wh/kg SiCore cell and its 260 to 315 Wh/kg catalog cells; S14].

**Option P3: a hydrogen fuel-cell hybrid for steady loads, with the battery covering peaks.**
- Pros: much more energy per kilogram than a battery for long runs. Intelligent Energy's IE-SOAR 1.2 kW module weighs 2.7 kg and its 800 W module weighs 1.45 kg. A 2.0 L Type IV hydrogen cylinder weighs 1.3 kg and holds 688 Wh [S15].
- Cons: hydrogen inside a closed coat next to people, no test history on a walking humanoid, and a certification burden. 688 Wh in a 1.3 kg tank is 71% of the H2 battery's energy, before the 1.45 to 2.7 kg stack, the balance of plant and the extra cooling, which are TBD [DERIVED]. Not recommended for the first build.

**Option P4: a tether or umbilical for static or development work.**
- Pros: unlimited time on the bench.
- Cons: Section 2.4, Option D. It needs Unitree's agreement and a regenerative-energy solution [S21], and it resembles a suggestion the Proprietor rejected. Not recommended.

### 3.4 Where the nuclear question fits

The Proprietor asked whether Grobie can carry a mini-nuclear power option, and said that he does not see the limit I saw. This section treats that as an open engineering path. It states what is physically fixed, what is only hard today, and what each obstacle would take to remove.

### 3.5 The mini-nuclear option, as an open engineering path

#### 3.5.1 What is fixed and what is not

Physics fixes three things. First, an isotope releases a set amount of heat per gram, and that does not change. Second, every heat engine rejects heat. Third, a reactor cannot be smaller than its critical mass, however little power it makes. Everything else in this section is engineering, supply, law or money, and any of those can change. I therefore list the obstacles and what removing each would take, and I do not close the door.

The fixed numbers, with sources:

- The H2's average draw is 324 W [DERIVED].
- NASA's MMRTG, the current flight RTG, makes 110 W of electricity from about 2,000 W of heat, which is 6% efficiency. It holds 4.8 kg of plutonium dioxide, weighs 45 kg, and is about 64 cm across and 66 cm tall [N1, N2].
- Plutonium-238 gives about 0.57 W of heat per gram of pure isotope [N11, N15]. A flight heat-source pellet holds about 151 g of plutonium dioxide and gives 62.5 W [N15], which is about 0.42 W per gram of oxide [DERIVED].

#### 3.5.2 Today's flight hardware against the 324 W target

Three MMRTGs would give about 330 W, would weigh about 135 kg, and would hold about 14.4 kg of plutonium dioxide [DERIVED from N1]. That is nearly twice the robot's own mass. NASA's Advanced Stirling Radioisotope Generator, which was designed but not flown, had a mature design of 130 W at 26% efficiency, 32 kg and two heat modules holding 1.2 kg of plutonium dioxide [N3, N4]. About 2.5 of them would be needed, which is about 80 kg and about 3 kg of plutonium dioxide [DERIVED]. Neither fits on a 70 kg robot.

#### 3.5.3 The fuels

| Isotope | Half-life | Heat per gram | What matters for Grobie |
|---|---|---|---|
| Plutonium-238 | 87.7 years | about 0.57 W/g pure; about 0.42 W/g as oxide [N11, N15] | Best fuel for a body-sized source. It is special nuclear material, DOE-made, and managed for NASA missions [N13, N14, N17]. |
| Polonium-210 | 138 days [N5, N6] | about 140 W/g [N5, N6]. A historical program figure is 120 W/g [N7]. | Extremely power-dense and nearly a pure alpha emitter, so it needs very little shielding [N5, N6]. The short half-life means the source loses half its power every 138 days. |
| Strontium-90 | about 28.8 to 28.9 years [N9, N10] | 0.92 W/g as pure metal, 0.445 W/g as strontium titanate [N9] | Cheaper than plutonium-238. Its daughter yttrium-90 emits 2.28 MeV betas [N9] that make hard bremsstrahlung X-rays, so it needs heavy shielding [N10]. |
| Americium-241 | about 432.6 years [N11] | 0.1147 W/g [N11]. ESA's practical figure is about 0.1 W/g [N12]. | Long life and plentiful waste stream, but a low power density and a gamma emission that is a greater hazard to people than plutonium-238 [N11]. |

**Plutonium-238.** The Oak Ridge production goal was 1.5 kg per year by 2026, and about 550 g were shipped in a single 2023 batch [N13]. That is a goal and not a demonstrated annual rate, and it is allocated to NASA missions [N13, N14]. The 324 W sizing in the next table needs 3.0 to 12.9 kg of plutonium oxide (2.2 to 9.5 kg of pure isotope), which is about 2 to 9 years of the whole national goal if the goal is read as kilograms of oxide [DERIVED]. The sources I found do not say whether the 1.5 kg per year is oxide or pure isotope. The obstacle here is supply and authority, not physics.

**Polonium-210.** Its history is relevant because the first US radioisotope generators used it. Mound Laboratory built one in 1954 [N8] and a 2.5 W atomic battery by 1958, and then plutonium-238 replaced it because of the half-life [N6, N7]. The Soviet Lunokhod rovers used it as heaters [N5]. A reported 8 g per month was produced in Russia and shipped to the US in 2007 for commercial uses [N6]. For 324 W at 26% efficiency the heat source needs about 8.9 g fresh [DERIVED]. Because it halves every 138 days, a source that must still give full power after 138 days needs about 17.8 g at the start, and one that must last a year needs about 55 g, which starts at about 7.8 kW of heat that must be dumped [DERIVED]. So polonium suits a short, bounded demonstration run or a source that is deliberately refueled every few months. It does not suit a figure that is meant to last. It is also the isotope used to poison Alexander Litvinenko in 2006 [N6], and regulators know that.

**Strontium-90.** The Soviet Beta-M generator, built for lighthouses, made 10 W of electricity from 230 W of heat and weighed 560 kg [N10]. That 560 kg is the shielding mass. I do not rely on the fuel quantity listed beside it (0.26 kg), because 0.26 kg at 0.445 W/g gives only about 116 W of heat and not 230 W [DERIVED], so that entry looks wrong. In the US, Zeno Power is working with strontium-90, initially for undersea sensors, and received a legacy strontium-90 generator from DOE for recycling [N16].

**Americium-241.** ESA's program targets a generator that makes about 10 W of electricity from a 200 W heat source, using about 2 kg of fuel and bismuth-telluride modules [N12]. Prototype americium generators were expected to give 2 to 2.2 W of electricity per kg, and about 1.3 to 1.9 W per kg in practice [N10]. In the US, Zeno Power's Harmonia americium-241 generator for NASA's lunar program completed its final design review in April 2026, with a terrestrial demonstration in early 2027 and flight qualification targeted from 2028. Its power figures are not published in the sources I found [N16].

#### 3.5.4 The size needed for 324 W of electricity, by fuel and converter

Heat needed is 324 W divided by the converter efficiency. Fuel mass is that heat divided by the fuel's heat per gram. The converter efficiencies are 6% for the MMRTG's thermocouples [N1], 26% for the ASRG's Stirling design [N3, N4], and 22.7% for a thermophotovoltaic system at 1 kW, which is a modeled figure and not a built one [N24]. A Stirling system on a test reactor reached about 25% [N27].

| Converter | Heat needed | Heat to reject (coat) | Pu-238 pure | Pu-238 as oxide | Sr-90 as titanate | Am-241 at 0.1 W/g | Po-210, fresh |
|---|---|---|---|---|---|---|---|
| Thermocouple, 6% | 5,400 W | 5,076 W | 9.5 kg | 12.9 kg | 12.1 kg | 54 kg | 38.6 g |
| Stirling, 26% | 1,246 W | 922 W | 2.2 kg | 3.0 kg | 2.8 kg | 12.5 kg | 8.9 g |
| Thermophotovoltaic, 22.7% (modeled) | 1,429 W | 1,105 W | 2.5 kg | 3.4 kg | 3.2 kg | 14.3 kg | 10.2 g |

*All figures are [DERIVED] from the sources above. They are the fuel only. Shielding, the converter, the cask and the radiator are extra.*

The waste-heat column is the biggest single obstacle after fuel supply. The H2 already produces about 324 W of heat inside the coat (Section 5). A 26% Stirling system adds 922 W on top of that, so the coat would have to shed about 1.25 kW. An ASRG-class Stirling converter also runs a hot end at several hundred degrees, and the ASC converter in NASA's Kilopower program had a 760 °C hot end [N27]. That cannot sit loose inside a closed shell next to people.

The earlier chat estimate agreed with these numbers: about 9.5 kg of plutonium-238 at 6%, and about 2.3 kg at 25% [DERIVED].

#### 3.5.5 Better converters

- **Thermocouples.** 6% is the flight-proven figure [N1]. It is rugged and has no moving parts, but it needs about four times the fuel of a Stirling system.
- **Stirling.** Flight-design efficiency of 26% and about 4 W/kg at system level for the ASRG (130 W ÷ 32 kg) [N3] [DERIVED]. Sunpower's ASC converter delivers about 80 W for about 2.5 kg, so the converter alone is light [N27]. It has moving parts, vibration, and a very hot end. Zeno and NASA are taking an americium Stirling system to flight qualification, and they test it first with an electric heater in place of the isotope [N16].
- **Thermophotovoltaic.** Published 2025 and 2026 models give 17.9% for a 250 W system, 22.7% at 1 kW and 24% at 2 kW, with optimized designs projected at 24.6% to 27.8% [N24]. I found no experimental demonstration with plutonium-238 reported, so these are modeling results only. A 2025 paper studies a 100 W-class thermophotovoltaic system running 30 years on a 500 W general-purpose heat source [N24]. Thermophotovoltaics have no moving parts, which is attractive for a figure that stands among people, and it is a live research area.
- **Betavoltaics and alphavoltaics (direct conversion).** A 2025 strontium-90 radio-photovoltaic cell made 48.9 µW from 1.43 Ci at 2.96% efficiency [N24]. Diamond alphavoltaic cells with americium-241 reached 0.83% efficiency, and 1.42% with an added zinc-oxide layer. A plutonium-238 cell reached 3.6% and 2.4 µW per square centimeter, but degraded after hours of irradiation [N25]. A gallium-nitride alphavoltaic cell has exceeded 4.5% [N25]. The 2024 Bristol and UK Atomic Energy Authority carbon-14 diamond battery gives continuous microwatt-level power, with no published figure for the power or efficiency [N23]. At 2.4 µW per square centimeter, 324 W would need about 13,500 square meters of cell [DERIVED: 324 ÷ 2.4×10⁻⁶ W/cm² ÷ 10⁴ cm²/m²]. Direct conversion is therefore a source for microwatts today, and it would need power density to rise by orders of magnitude before it could matter at the 324 W level. That is a research problem, and it is open.

#### 3.5.6 Betavoltaic batteries that exist now

**Betavolt BV100.** A nickel-63 cell measuring 15 × 15 × 5 mm that is rated at 3 V and 100 µW, with a claimed 50-year life, using diamond semiconductor layers [N22]. That is 8.64 J per day [N22]. Betavolt announced a 1 W version for 2025, and as of April 2026 that version had not appeared, and no named customers or list price existed [N22]. The 100 µW figure comes from the company and has not been independently tested in published results I found [N22]. Against 324 W:

- One BV100 is about 3×10⁻⁷ of the H2's average draw [DERIVED: 100 µW ÷ 324 W].
- Matching 324 W would take about 3.24 million cells, which is about 3,600 liters of cell volume [DERIVED: 3.24×10⁶ × 1.125 cm³]. Even the unreleased 1 W version would take 324 cells, and its volume is not published.

**City Labs NanoTritium.** A tritium betavoltaic with a 12.3-year half-life. The P100 series gives 50 to 350 nA at 0.8, 1.6 or 2.4 V and is listed as available. The P200 series (52 to 156 µA) is in development, with a projected 100 µW prototype. Base pricing starts at $5,250 per battery [N21]. At best the P100 delivers about 0.84 µW [DERIVED: 350 nA × 2.4 V].

#### 3.5.7 Micro-reactors and nuclear-battery startups

| Developer and product | Electrical output | What 324 W means for it |
|---|---|---|
| Radiant Kaleidos | 1.2 MWe helium-cooled, in one shipping container [N26] | The reactor is about 3,700 times larger than the need [DERIVED]. DOE authorized startup, and as of December 4, 2026 Radiant had not reported first criticality [N29]. |
| Westinghouse eVinci | up to 5 MWe heat-pipe reactor [N26] | About 15,000 times larger than the need [DERIVED]. |
| Antares R1 | 200 to 300 kWe [N26] | About 600 to 900 times larger [DERIVED]. |
| Aalo and Valar | megawatt class [N30] | Far larger than the need. |
| NASA Kilopower and KRUSTY | 1 kWe class, tested in 2018 with two 80 W Stirling converters making over 180 W, at up to about 5 kW of heat [N27] | The closest anyone has come. The test core was 32.2 kg of uranium-molybdenum, 93.1% enriched [N27]. NASA's 800 W Stirling Kilopower concept was about 400 kg, or 2 W/kg, and a 1 kWe-class flight system was estimated at about 400 kg [N27]. Scaled at 2 W/kg, 324 We would be about 160 kg, but mass will not scale down linearly, and the shielding assumptions are not stated in the sources I read [DERIVED]. |
| Zeno Power | Sr-90 and Am-241 radioisotope systems, for government customers from 2027 [N16] | Power figures are not published in the sources I found. Fuel for 324 W is in the table above. |
| Betavolt, City Labs | microwatts [N21, N22] | Section 3.5.6. |

A fission reactor cannot be smaller than its critical mass, however low its output, so the KRUSTY core is the practical floor for fission: about 32 kg of highly enriched uranium plus reflector, shielding and converters [N27]. Running it at 324 We would only run it cooler. Highly enriched uranium is government-owned nuclear material, and the KRUSTY core belonged to NNSA [N27]. NRC's rules have no minimum reactor size in Part 53, and a transportable fueled reactor must have features that prevent criticality during loading, storage and transport, and may move only to a licensed site [N28]. A newer proposed Part 57 would give microreactors a streamlined path [N28]. None of these paths covers a reactor that walks.

#### 3.5.8 Licensing and availability in the US

- **Plutonium-238.** It is special nuclear material. A private company generally needs an NRC specific license under Part 70 to possess it, and a general license permits ownership only [N17]. DOE-produced Pu-238 is managed for NASA missions, and I found no private supply or lease arrangement [N14]. This is the hardest obstacle and the one most likely to change only by a government decision.
- **Polonium-210, strontium-90, americium-241 (byproduct material).** These need a specific license from NRC or from the state, if the state is an Agreement State. Zeno holds a California Department of Public Health license, not an NRC one [N16]. The exempt quantities in 10 CFR 30.71 Schedule B are tiny: 0.1 µCi each for polonium-210 and strontium-90, 10 µCi for nickel-63 and 1,000 µCi for tritium [N19]. Americium-241 is not listed, and the catch-all line excludes alpha emitters, so I found no exempt quantity for it [N19]. For scale, 8.9 g of polonium-210 is about 40,000 curies at 166 TBq/g [N6], which is about 4×10¹¹ times the 0.1 µCi exempt amount [DERIVED].
- **Devices with a general license.** 10 CFR 31.5 covers devices that detect, measure, gauge or control, or produce light or an ionized atmosphere [N18]. An electricity generator is not on that list, so I found no general-license route for an isotope power source. The precedent for a betavoltaic is City Labs, which in 2011 received a sealed source device registration from the Florida Department of Health under NRC guidelines, so customers can buy tritium cells without a radiation license [N21]. Widetronix's NRC license, by contrast, covered only prototype demonstrations at temporary sites, with maximum activities per source and per battery, and it did not authorize commercial distribution [N20].
- **Nickel-63 and the BV100.** I found no US license pathway for the BV100. Importing a Chinese product containing nickel-63 would raise import and licensing questions that I have not researched (TBD).
- **Reactors.** NRC Part 53 and the proposed Part 57, or DOE authorization at its test sites [N28, N29].

#### 3.5.9 Why a "buffered charger" is the credible version

Grobie does not run at 324 W all day. If he moves for D hours a day and rests or stands the rest, an isotope source only has to supply the daily average and a battery covers the peaks. The generator power is 324 W × D ÷ 24, ignoring charging losses, which are TBD. At 26% efficiency:

| Hours of full-power motion per day | Average generator output | Heat needed | Waste heat | Pu-238 pure | Sr-90 as titanate | Am-241 | Po-210, fresh |
|---|---|---|---|---|---|---|---|
| 1 | 13.5 W | 52 W | 38 W | 91 g | 117 g | 519 g | 0.4 g |
| 2 | 27 W | 104 W | 77 W | 183 g | 233 g | 1.04 kg | 0.7 g |
| 4 | 54 W | 208 W | 154 W | 366 g | 467 g | 2.1 kg | 1.5 g |
| 8 | 108 W | 415 W | 307 W | 731 g | 933 g | 4.2 kg | 3.0 g |

*[DERIVED]. Fuel only, and no shielding, converter or cask.*

At 2 to 4 hours of motion a day, this is a 25 to 55 W Stirling or thermophotovoltaic charger, with 100 to 200 W of heat and about 75 to 155 W of waste heat. That is a heat load a coat with vents can manage, compared to 922 W. It is in the same family as the generators ESA and Zeno are building, though larger than ESA's americium unit, which is 10 W of electricity from 200 W of heat [N12]. The remaining obstacles are fuel, shielding, a sealed cask that survives a fall, the license, and where the module lives. If the robot's duty cycle is high, the buffered path loses its advantage, which is why the duty cycle is the first question in Section 3.7.

#### 3.5.10 The obstacles, and what each would take to remove

1. **Fuel supply.** Plutonium-238 needs a government decision. Strontium-90 and americium-241 come through DOE recycling and companies such as Zeno, which today sells to government customers [N16]. Polonium-210 needs a reactor and a refueling cycle every few months.
2. **License.** Each fuel needs a specific license, from NRC or an Agreement State, and a Part 70 license for plutonium. This takes a health physicist, a regulatory consultant and a long application. No contact has been made.
3. **Heat.** A closed coat must shed the converter's waste heat plus the robot's own 324 W. The buffered design reduces it to a manageable level. A full-body design does not.
4. **Shielding and mass.** Strontium-90 needs heavy shielding, and the Beta-M generator weighed 560 kg for 10 W [N10]. Americium-241 needs gamma shielding [N11]. Plutonium-238 needs less, but a neutron and gamma dose analysis is TBD.
5. **Survivability in a fall.** A walking 6' 2" figure can fall. The source must be a sealed, tested cask. Flight heat sources are designed for this, and a custom one would need its own testing.
6. **Converter maturity.** Stirling at 26% has been built. Thermophotovoltaics at 22% to 28% is modeled. Direct conversion at 324 W does not exist yet.
7. **People nearby.** The Respect for Life statement says the figure moves carefully around people, children and animals [BOX, `GROBIE-H2-BUILD.md`]. A radioactive source in a body that can fall needs a dose limit, a public-exposure analysis, and a clear plan for an accident, before it is carried near a crowd.
8. **Security, transport, disposal.** Sealed sources need physical security and a transport and end-of-life plan [N16, N17].
9. **Cost and time.** Not estimated, and TBD.

A staged path that moves forward without any radioactive material:

- **N0, paper study.** Fix the duty cycle, choose an isotope shortlist (americium-241 or strontium-90 are the realistic byproduct-material fuels), and choose a converter. A health physicist and a regulatory consultant review it. This costs time only.
- **N1, non-nuclear surrogate.** Build and test an electrically heated Stirling or thermophotovoltaic charger that is thermally equal to a 100 to 200 W heat source. This tests the converter, the heat path through the coat, the CG and the mass, the battery charging, and the vibration, with no regulation. Zeno and NASA test their Stirling generator this way before fueling it [N16].
- **N2, source and license.** Only if N1 works and the Proprietor decides to go on. Identify a licensed source supplier, and take a preliminary view from the regulator, with the Proprietor's explicit say-so.
- **N3, sealed-cask design and fall testing,** with surrogate material first.

#### 3.5.11 Verdict

- **A full-body nuclear power plant for 324 W: not practical with today's hardware, and open as a long engineering path.** Isotope supply, waste heat and shielding are the three obstacles, and heat is the one the coat cannot hide. A reactor cannot shrink below its critical mass, and nothing smaller than the KRUSTY 1 kWe class has been built.
- **A buffered isotope charger of roughly 25 to 100 W electric: the credible open path.** It needs a fraction of the fuel and sheds a fraction of the heat. It can be studied now with an electric heater and no regulatory exposure (N0 and N1).
- **A trickle source for a clock or memory: practical today, with tritium.** A Micro Crystal RV-3028-C7 real-time clock draws a typical 45 nA at 3.0 V, which is about 135 nW [S24] [DERIVED]. The City Labs P100 gives up to about 0.84 µW, so there is roughly six times the margin at best [DERIVED]. Whether the P100's output voltage (0.8 to 2.4 V) suits that clock chip without a boost converter is TBD, and so is memory-retention power. The battery would keep time and a small key or configuration across the battery swaps in Option P1. It is a licensed, bought device with a general-license precedent [N21], and its value is modest. The H2 may already keep time on its own, and what it does during a battery swap is not documented in the sources I read (TBD). The BV100 is not a practical choice today, because nobody sells it [N22].

### 3.6 Recommended direction

1. **Now.** Plan on two stock batteries (Option P1) and ask Unitree about an H2-X-style dual hot-swap pack. Measure the real average power and runtime with the frame and coat on, because 324 W is a marketing number.
2. **If extra compute is added.** Power it from a separate pack (Option P2), so the body keeps its runtime and the warranty risk stays low.
3. **Nuclear.** Run N0 and N1 as paper and bench work only. Build the case for a 25 to 100 W buffered charger and test the heat path without any isotope. Do not contact any regulator or supplier unless the Proprietor says so.
4. **Clock and memory trickle.** Optional, a low-cost pilot with a City Labs P100, once the RTC question above is answered.

### 3.7 Questions only the Proprietor can answer (power)

1. How many hours a day will Grobie actually walk, gesture and speak, and how many will he stand, sit or be on display? This sets whether a buffered charger is viable.
2. How long must he run between swaps or charges? Is 3 hours acceptable, and is a one-minute reboot and re-stand during a swap acceptable in character?
3. Is hot swap a hard requirement, so we should ask Unitree for the H2-X-style pack?
4. Is the goal for nuclear (a) real autonomous power for the whole body, (b) a charger that extends the battery, or (c) a proof of concept and a trickle source? Will you fund a health-physics and regulatory consultant study, and which state will Grobie be kept in?
5. What is your tolerance for a sealed radioactive source in a figure that stands among the public and children, and how long a program timeline would you accept?
6. Are you willing to trade some warranty for extended power, for example a custom pack or an opened battery?
7. Is Grobie indoors only? That decides whether hydrogen could ever be considered.
8. Are you ruling out any tether, even for a static bench run?

---

## 4. Item 3: Stronger compute, with Thor as the floor

The Proprietor scoffed that Thor is Unitree's top option and said, "That is just the start." I have treated the Thor T5000 as the floor and looked up the ladder above it.

### 4.1 What exists now

- **Onboard computers.** PC1 is an Intel Core i5 running Unitree's closed motion controller, which is not meant to be modified. PC2 is an Intel Core i7 that is open for our own code. PC3 and PC4 are the optional AI modules, also open for our own code [S4, chapter 5.1]. On the Plus Ultimate, the AI module is the Jetson Thor T5000 [S1].
- **Thor T5000.** 2,070 TFLOPS of FP4 with sparsity, which is 1,035 TFLOPS dense. It has a 2,560-core Blackwell GPU, a 14-core Arm Neoverse-V3AE CPU at up to 2.6 GHz, and 128 GB of LPDDR5X at 273 GB/s. Its power range is configurable from 40 W to 130 W [S1, S7]. The datasheet gives power modes of 70 W, 90 W, 120 W (default) and MAXN, and a 130 W module limit above which clocks are throttled. At the default 120 W mode it delivers 1,820 FP4 sparse TFLOPS, which is 88% of the peak [BOX, `/workspace/grobie/build-doc/5090-vs-thor-specs.md`, from NVIDIA's datasheet, S8]. The module measures 100 × 87 × 15.29 mm, and the developer kit is 243 × 112 × 57 mm [S8]. The kit lists at $5,499 [S6, S8].
- **Connections.** The H2 Plus page lists four Gigabit Ethernet ports, three USB 3.0, four GMSL camera inputs, Wi-Fi 6 and Bluetooth 5.2 [S1]. The dossier's base H2 listed two Gigabit Ethernet ports [BOX], so the Plus has more.
- **A correction to my earlier chat reply.** I said the Thor handles motion, vision and voice. That was wrong on motion. Unitree's closed motion controller runs on PC1, and our code, the perception stack and the voice path run on the open computers [S4].
- **The brain.** Grok through the xAI API, in the cloud [BOX, build documents].
- **Known: peak TFLOPS is not the only measure.** The RTX 5090's memory bandwidth is 1,792 GB/s against Thor's 273 GB/s, which is 6.6 times higher [BOX, 5090 document]. For large language models, memory bandwidth and memory size often matter more than peak FP4, and this is a general engineering point that I did not source. Which workload the Proprietor wants more compute for therefore matters (question 1 in Section 4.5).

### 4.2 The real constraints

- **Mass and CG.** About 70 kg published, with at least 7.4 kg already added (Section 2.2). The H2 Plus hands are listed at 1.3 kg each [S1]. Whether the published 70 kg includes them is not stated and is TBD.
- **Heat.** The H2 is air cooled only and the onboard computer is documented to throttle or shut down when hot [S1, S4]. The coat is closed (Section 5).
- **The 500 W port limit.** Add-on modules powered from the 12 V and 24 V ports share 500 W and each 24 V port is limited to 10 A, which is 240 W [S3] [DERIVED]. A module whose own supply is larger than that, or that needs a different voltage, needs its own pack (Section 3.3, P2).
- **Battery hours.** Each added watt costs runtime (Section 5).
- **Warranty.** Adding a module that talks over Ethernet and takes power from a vendor port is the lowest-risk kind of change. Anything inside the torso is the highest [S5].
- **Software access.** Secondary development is listed as available on the H2 Plus [S1]. What the SDK lets us control on the Thor is still TBD in the build documents [BOX, `GROBIE-H2-BUILD.md`].

### 4.3 The ladder

| Rung | Compute added | FP4 sparse TFLOPS | Power | Where it can live |
|---|---|---|---|---|
| C0 | Thor T5000 as shipped | 2,070 (1,035 dense) [S1, S7, S8] | 40 to 130 W [S1, S7] | Onboard (the floor) |
| C1 | A second Thor-class module | 4,140 combined [DERIVED] | up to 260 W for the pair [DERIVED] | Onboard, on its own pack. Module is 100 × 87 × 15.3 mm [S8], but it needs a carrier, a heat path and a supply. |
| C2 | NVIDIA DGX Spark class (GB10) | up to about 1,000, with 128 GB [S12] | chip 140 W, with a 240 W supply [S12] | 150 × 150 × 50.5 mm and 1.2 kg [S12]. Onboard is possible in size, but the 240 W supply equals one whole 24 V port. |
| C3 | IGX Thor with an RTX PRO 5000 Blackwell | up to 4,293 total [S9, S10] | the GPU board alone is 300 W [S11] | Off the robot. 300 W is 93% of the H2's average draw [DERIVED]. |
| C4 | A GeForce RTX 5090 | 3,352 [BOX, 5090 document; S13] | 575 W board power [S13] | Off the robot. It exceeds the 500 W port limit and the robot's whole average draw. |
| C5 | The Proprietor's servers, alma1.intensewebs.com and px1.intensewebs.com | TBD (hardware not known to me; I did not log in) | none on the robot | Off the robot, reached over wired Ethernet or Wi-Fi 6 [S1] |
| C6 | Cloud (Grok through the xAI API) | not applicable | none on the robot | Already the plan |

**Notes on the rungs.**

- **C0.** The cheapest gain is in how the Thor is used. The power mode can be raised from 120 W to MAXN, and the clock goes from 1.386 GHz to 1.575 GHz [BOX, 5090 document]. Whether the unit is actually busy during Grobie's real workload is unmeasured. Measure it before buying anything.
- **C1.** Thor delivers more headline throughput per watt than the alternatives, about 15.9 FP4 TFLOPS per watt against 5.8 for the 5090 [BOX, 5090 document]. A second Thor therefore doubles the headline numbers for the least power. It is also the most expensive per watt of heat in a closed coat. The Toborlife add-on listing for an extra Thor board on an H2 EDU was $16,800 on 11/30/2026 [BOX, `GROBIE-H2-BUILD.md`]. I have not asked anyone for a Plus quote.
- **C2.** The GB10 delivers about half a Thor's FP4 throughput at higher system power, so it is not a better onboard choice than a second Thor. It is useful only if the Proprietor wants its software environment [S12].
- **C3 and C4.** Discrete GPUs are not an onboard option on a 70 kg robot under a closed coat, because of the 300 W to 575 W of power and heat.
- **C5.** This is the largest practical jump in capability and it adds no mass or heat. The costs are link latency, dropouts and the need for a link in every venue. Anything that keeps the robot upright and safe must stay on PC1 and the onboard computers, so a lost link never drops the robot. I recommend that the first design rule is "the body never waits for the network."
- **C6.** Already the plan. It carries the main intelligence.

### 4.4 How compute interacts with power

Every added watt of compute is a watt of battery that the body cannot use and a watt of heat in the coat. Section 5 has the table. The short version is that a second Thor running flat out (an extra 130 W) would cut the 3-hour figure to about 2.1 hours [DERIVED] and would need its own pack if the body is to keep its runtime.

### 4.5 Recommended direction

1. Keep the Thor as the onboard brain stem, and measure its real utilization, its power mode and its temperature during Stages 2.8 and 5.3 of the commissioning procedure. The headroom may be larger than the headline number suggests.
2. Put the heavy compute off the robot: Grok in the cloud, plus the Proprietor's own servers over a wired link when Grobie is stationary and over Wi-Fi 6 when he moves. Keep every safety loop onboard.
3. If more onboard compute is still wanted, add one Thor-class module on its own pack (Section 3.3, P2), in a ventilated place, and nothing larger.
4. Do not put a discrete GPU on the robot.

### 4.6 Questions only the Proprietor can answer (compute)

1. What is the extra compute for: a large local language or vision model, faster perception, voice, whole-body control policies, or something else? This decides whether memory bandwidth, TFLOPS or CPU cores is the real constraint.
2. Is keeping it local a requirement, for privacy or latency, or are the servers acceptable as the heavy tier?
3. What are the specs of alma1 and px1, and may a wireless link be relied on in every venue? I did not log into either, as instructed.
4. What is the most mass and heat you will accept on the robot for compute, and how much runtime loss is acceptable?
5. Is "more TFLOPS" the target, or tokens per second, or response time?
6. Is the SDK access to the Thor confirmed in the quote? It is still TBD in the build documents.

---

## 5. How power, compute and heat interact

Nearly all electrical power drawn inside the robot ends up as heat inside or just under the coat, because the robot does very little net work on its surroundings [engineering simplification, not sourced]. The table assumes the 324 W average and treats every added load as new, since the share of the 324 W that is already Thor is unknown (TBD). The surface temperature rise assumes that all the heat leaves through the coat envelope alone, whose surface is 1.42 m² [BOX, hand calc], and uses a natural-convection coefficient of 10 W/m²K, in the middle of the usual 5 to 15 range for indoor surfaces and inside the general 2 to 25 range [S23]. It ignores heat that leaves through the sleeves, trousers and head, and any airflow the robot's own fans give. It is an order-of-magnitude indicator, not a design value.

| Added continuous load | Total draw | Runtime on 0.972 kWh | Runtime change | Coat surface rise at h = 10 W/m²K |
|---|---|---|---|---|
| none (the 324 W average) | 324 W | 3.00 h | none | about 23 K |
| +40 W (Thor at its lowest setting) | 364 W | 2.67 h | −11% | about 26 K |
| +130 W (a second Thor) | 454 W | 2.14 h | −29% | about 32 K |
| +240 W (a DGX Spark class supply) | 564 W | 1.72 h | −43% | about 40 K |
| +300 W (one RTX PRO 5000 board) | 624 W | 1.56 h | −48% | about 44 K |
| +575 W (an RTX 5090) | 899 W | 1.08 h | −64% | about 63 K |

*[DERIVED]. The 3-hour baseline is Unitree's runtime without our coat, and the coat's extra 10% of mass will add to the body's draw by an amount that is TBD. The real baseline must be measured in Stage 2.8 and Stage 5.3. The reserve before the battery sags is also TBD.*

**What the table says.** The coat is a thermal constraint on its own. At the 324 W average with no added compute, the coat surface is already about 23 K above the room under these assumptions, which is why the coat needs vents and why Stage 5.3 puts thermocouples inside it. Added compute makes that worse and cuts the runtime faster than it adds capability. The nuclear options in Section 3.5.4 add their own waste heat on top. Stirling at 26% would add 922 W, and the buffered charger in Section 3.5.9 adds 77 to 154 W. The mass of anything added also raises the walking power by an amount that is TBD, and moves the CG (Section 3.2).

---

## 6. Every question for the Proprietor, in one list

**Startup and commissioning**

1. Does your "no kill switch" order cover commissioning at the shop? May we use the vendor's own remote emergency stop on the Plus Ultimate during commissioning, and is it removed or disabled at sign-off?
2. Does a mechanical hoist or gantry count as the "test stand" you rejected on 11/29, or is it acceptable as ordinary build and fit-up safety? Is a harness with no power and no data acceptable?
3. Who holds stop authority during the walks, and will you be present for the first stand and the first walk?
4. Who is the engineer of record for the procedure, Al or someone else?
5. Where will assembly and commissioning happen, and does that bay have a rated hoist?
6. Are you happy with the order bare robot, then frame, then coat, then autonomy last?
7. Will you accept that Grok stays disconnected from the robot until Stage 9?

**Power**

8. How many hours a day will Grobie actually walk and gesture, and how many will he stand or be on display?
9. How long must he run between swaps or charges, and is a one-minute reboot and re-stand during a swap acceptable in character?
10. Is hot swap a hard requirement, so we should ask Unitree for the H2-X-style pack?
11. For nuclear, is the goal (a) real autonomous power for the whole body, (b) a charger that extends the battery, or (c) a proof of concept and a trickle source? Will you fund a health-physics and regulatory consultant study, and which state will Grobie be kept in?
12. What is your tolerance for a sealed radioactive source in a figure that stands among the public and children, and how long a program timeline would you accept?
13. Are you willing to trade some warranty for extended power, for example a custom pack?
14. Is Grobie indoors only, which decides whether hydrogen could ever be considered?
15. Are you ruling out any tether, even for a static bench run?

**Compute**

16. What is the extra compute for?
17. Must it be local, or are your servers acceptable as the heavy tier?
18. What are the specs of alma1 and px1, and is a wireless link acceptable in every venue?
19. How much mass, heat and runtime loss will you accept for compute?
20. Is "more TFLOPS" the target, or tokens per second, or response time?
21. Is Thor SDK access confirmed in the quote?

---

## 7. What is still unknown (TBD)

- What the Plus Ultimate's "Remote Emergency Stop" actually does, and whether it ships on this unit [S1].
- Unitree's approved lift points, the controller key map on this firmware, and how head soft limits are set on the Plus Ultimate.
- The battery's mass, its charge time, and its reserve before the voltage sag that trips unsafe joint release [BOX, dossier section 1; S4].
- Whether the frame, ring and coat leave access to the battery latch, battery power button and the rear port panel.
- The real average draw, the share that is Thor, and the runtime with the frame and coat on.
- The true added mass: sleeves, trousers, boots, collar, cowl, glass lens and display, hand and forearm shells, TPU covers. The frame weight disagrees between sheet 000 (1.36 kg) and Engineering Decisions D1 (1.47 kg).
- The robot's real CG height and the CG with the coat on.
- Unitree's heat limits per joint and for the onboard computer [BOX, dossier section 1].
- Whether the battery port can feed power in.
- Warranty treatment of the frame, the coat and any add-on pack [S5].
- Whether the first H2 Plus Ultimate delivery matches the 70 kg and the 3-hour figures, which Unitree says may vary by configuration [S1].
- Dose rates, shielding mass and fall survivability for any isotope source, and the cost and timeline of any licensing.
- The hardware in alma1 and px1.
- Whether the RV-3028 class of RTC runs on the City Labs P100's output voltage, and what memory-retention power would be needed.

---

## 8. Sources

External sources were opened or searched on December 6, 2026 (America/Chicago). Where the number came from a search summary and not from a page I read in full, I have kept the claim modest. Items marked "box copy" are documents already on the box.

### Platform, vendor and general engineering

- **S1.** Unitree, H2 PLUS product page: https://www.unitree.com/H2plus/
- **S2.** Unitree, H2 product page: https://www.unitree.com/H2
- **S3.** Unitree developer documentation, About H2: https://support.unitree.com/home/en/H2_developer/About_H2
- **S4.** MYBOTSHOP, Unitree H2 User Manual (reseller manual, written for the base H2): https://www.docs.mybotshop.de/downloads/H2_User_Manual.pdf (box copy: `/workspace/grobie/h2-research/raw/H2_User_Manual.txt`)
- **S5.** Unitree terms: https://www.unitree.com/terms/
- **S6.** Teardex, What is inside the Unitree H2: https://www.teardex.com/robots/unitree-h2 (box copy: `/workspace/grobie/h2-research/raw/teardex-h2.txt`)
- **S7.** NVIDIA, Jetson Thor: https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-thor/
- **S8.** NVIDIA, Jetson Thor Series Modules Data Sheet, DS-11945-001 v1.5, via the box document `/workspace/grobie/build-doc/5090-vs-thor-specs.md`, which lists the NVIDIA download page https://developer.nvidia.com/embedded/downloads/
- **S9.** NVIDIA, IGX Thor technical blog: https://developer.nvidia.com/blog/nvidia-igx-thor-powers-industrial-medical-and-robotics-edge-ai-applications/
- **S10.** NVIDIA, IGX Thor module and board kit data sheet: https://developer.download.nvidia.com/assets/igx/robotics-datasheet-igx-thor-module-board-kit-nvidia-us-4845700-web.pdf
- **S11.** NVIDIA, RTX PRO 5000 Blackwell data sheet: https://www.nvidia.com/content/dam/en-zz/Solutions/products/workstations/professional-desktop-gpus/rtx-pro-5000-blackwell/workstation-datasheet-blackwell-rtx-pro-5000-5488550-nvidia.pdf
- **S12.** NVIDIA, DGX Spark hardware overview: https://docs.nvidia.com/dgx/dgx-spark/hardware.html and product page https://www.nvidia.com/en-us/products/workstations/dgx-spark/
- **S13.** NVIDIA, GeForce RTX 5090: https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090/
- **S14.** Amprius, SiCore 450 Wh/kg launch: https://ir.amprius.com/news-events/press-releases/detail/129/amprius-launches-sicore-450-whkg-high-energy-cell-with-near-term-mass-production-capability-to-scale and product pages https://amprius.com/solutions/sicore/
- **S15.** Intelligent Energy, IE-SOAR fuel cells: https://www.intelligent-energy.com/our-products/ie-soar-fuel-cells-for-uavs/ and the 1.2 kW sheet https://www.intelligent-energy.com/wp-content/uploads/2024/02/IE-SOAR-1.2kW-MAY-2023.pdf
- **S16.** Apptronik, Apollo: https://apptronik.com/news-collection/apptronik-unveils-apollo
- **S17.** ISO/CD 25785-1, dynamically stable industrial mobile robots (committee draft): https://www.iso.org/standard/91469.html
- **S18.** Robotics.world, "When Stopping a Robot Can Make It Fall," 22 Oct 2026: https://robotics.world/ethics/humanoid-safety-standard-gap
- **S19.** ISO 13850:2015, Emergency stop function: https://www.iso.org/standard/59970.html
- **S20.** Vervetronics, Wireless emergency stop safety: https://www.vervetronics.com/wireless-emergency-stop-safety-design-validation/
- **S21.** Tolerance Labs, Regenerative braking and bus overvoltage in robots: https://tolerancelabs.ai/guides/regenerative-braking-and-bus-overvoltage/ and JVL, https://www.jvlusa.com/articles/technical/psu-attention
- **S22.** ASME B30.20 below-the-hook devices summary: https://portal.gohispeed.com/docs/2023CraneHoistInspectionPDFFiles/PDF%20Versions/SECTION_11_BTH2020-03-19.pdf and DOE-STD-1090 chapter 14, https://hallaweb.jlab.org/tech/Detectors/public_html/manuals/data_sheets-manuals/D-F/D/doe_department_of_energy/rigging/chap14.pdf
- **S23.** Typical convective heat-transfer coefficients (Michigan Tech): https://pages.mtu.edu/%7Efmorriso/cm3120/typical_values_heat_transfer_coefficient.pdf
- **S24.** Micro Crystal RV-3028-C7 data sheet: https://www.microcrystal.com/fileadmin/Media/Products/RTC/Datasheet/RV-3028-C7.pdf

### Nuclear and betavoltaic

- **N1.** NASA, MMRTG fact sheet: https://science.nasa.gov/wp-content/uploads/2024/02/mmrtg-factsheet-updated-5-18-20-1.pdf
- **N2.** Idaho National Laboratory, Dragonfly MMRTG data: https://www.osti.gov/servlets/purl/2432490
- **N3.** NASA, Advanced Stirling Radioisotope Generator fact sheet: https://science.nasa.gov/wp-content/uploads/2024/02/app-asrg-fact-sheet-v3-9-3-13.pdf
- **N4.** NASA, ASRG-based mission study: https://ntrs.nasa.gov/api/citations/20150023042/downloads/20150023042.pdf
- **N5.** IAEA, Polonium-210 FAQ: https://www.iaea.org/sites/default/files/faqs_2006_-_polonium-210.pdf
- **N6.** Polonium-210 (encyclopedia summary, secondary source): https://en.wikipedia.org/wiki/Polonium-210
- **N7.** McNutt, Pu-238 and ASRG status, NASA SBAG, 2014: https://www.lpi.usra.edu/sbag/meetings/jan2014/presentations/08_1545_McNutt_Pu238_SBAG.pdf
- **N8.** NASA, U.S. space radioisotope power systems, past, present and future: https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/20120000731.pdf
- **N9.** Strontium-90 (secondary source): https://en.wikipedia.org/wiki/Strontium-90
- **N10.** Radioisotope thermoelectric generator (secondary source, Beta-M table and americium notes): https://en.wikipedia.org/wiki/Radioisotope_thermoelectric_generator
- **N11.** Americium-241 (secondary source): https://en.wikipedia.org/wiki/Americium-241
- **N12.** European Commission JRC, Am-241 RPS research: https://publications.jrc.ec.europa.eu/repository/handle/JRC120317 ; Space Science Reviews, European RTGs and RHUs: https://link.springer.com/article/10.1007/s11214-019-0623-9 ; University of Birmingham: https://research.birmingham.ac.uk/en/publications/design-and-development-of-the-esa-am-fueled-radioisotope-power-sy/
- **N13.** Oak Ridge National Laboratory, Pu-238 shipment: https://www.ornl.gov/news/pu-238-shipment-quantity-opens-tap-space-missions/ ; DOE: https://www.energy.gov/ne/articles/us-department-energy-completes-major-shipment-plutonium-238-nasa-missions
- **N14.** NASA, Radioisotope Power Systems program status and commercialization: https://ntrs.nasa.gov/api/citations/20240012942/downloads/FINAL_RPS_IEEE_Paper_2025_draft_v6_clean.pdf
- **N15.** NASA, RPS information summary (GPHS pellet data): https://newfrontiers.larc.nasa.gov/NF3/PDF_FILES/RPS_Descrip.pdf ; Los Alamos heat-source fabrication: https://www.osti.gov/servlets/purl/1123751
- **N16.** Zeno Power: https://www.zenopower.com/vallecitos ; https://www.zenopower.com/announcements/zeno-power-completes-final-design-review-for-space-nuclear-battery ; ANS Nuclear Newswire, 18 Jun 2026: https://www.ans.org/news/2026-06-18/article-8132/zeno-pursues-nuclear-battery-manufacturing-at-vallecitos/ ; DOE: https://www.energy.gov/orem/articles/doe-and-zeno-power-partner-recycle-legacy-radioactive-material-future-power-sources
- **N17.** NRC, special nuclear material: https://www.nrc.gov/materials/types/sp-nucmaterials ; 10 CFR 70.3: https://www.ecfr.gov/current/title-10/chapter-I/part-70/subpart-A/section-70.3
- **N18.** NRC, general-license uses: https://www.nrc.gov/materials/miau/general-use ; 10 CFR 31.5: https://www.ecfr.gov/current/title-10/section-31.5 ; NRC, product distribution: https://www.nrc.gov/materials/miau/product-manufac
- **N19.** 10 CFR 30.71, Schedule B (I read the table directly): https://www.ecfr.gov/current/title-10/section-30.71
- **N20.** NRC, Widetronix license (Mail Control 583285): https://www.nrc.gov/docs/ML1419/ML14198A027.pdf
- **N21.** City Labs, first betavoltaic product license, 18 Jan 2011: https://citylabs.net/city-labs-achieves-industrys-first-product-regulatory-license-for-a-betavoltaic-battery/ ; City Labs products and pricing: https://citylabs.net/products/
- **N22.** Betavolt BV100: Tom's Hardware, 13 Jan 2024, https://www.tomshardware.com/pc-components/power-supplies/chinese-developed-nuclear-battery-has-a-50-year-lifespan ; Notebookcheck, https://www.notebookcheck.net/Betavolt-unveils-revolutionary-coin-size-battery-with-nickel-63-nuclear-isotope-and-diamond-semiconductors.793254.0.html ; Futuro Prossimo, 1 Apr 2026, https://en.futuroprossimo.it/2026/04/batterie-nucleari-50-anni-senza-ricarica-e-nessuno-le-vende/ ; Nexuswild, updated 21 Nov 2026, https://nexuswild.com/news/betavolt-bv100-nuclear-battery-50-years/
- **N23.** University of Bristol and UKAEA, carbon-14 diamond battery, Dec 2024: https://www.bristol.ac.uk/news/2024/december/diamond-battery-media-release.html ; https://www.ukaea.org/news/diamonds-are-forever-worlds-first-carbon-14-diamond-battery-produced/
- **N24.** Direct-conversion and thermophotovoltaic research: Sr-90 radio-photovoltaic cells, Light: Science and Applications, https://www.nature.com/articles/s41377-025-01875-1 ; radioisotope TPV modeling, https://doi.org/10.1016/j.csite.2025.107274 and https://doi.org/10.1016/j.tsep.2026.105012 ; 100 W 30-year RTPV study, https://doi.org/10.1016/j.applthermaleng.2025.128087 ; NASA NIAC plasmon-enhanced RTPV, https://www.nasa.gov/directorates/stmd/niac/niac-studies/plasmon-enhanced-radioisotope-thermophotovoltaic-prtpv-power-generation-for-interstellar-missions/
- **N25.** Diamond-based nuclear battery review, https://doi.org/10.1080/26941112.2025.2601399 ; gallium-nitride alphavoltaic cell, https://www.nature.com/articles/s43246-023-00360-9
- **N26.** DOE, three microreactor experiments to watch: https://www.energy.gov/ne/articles/3-microreactor-experiments-watch-starting-2026
- **N27.** NASA, Kilopower overview, Feb 2016: https://ntrs.nasa.gov/api/citations/20160012354/downloads/20160012354.pdf ; KRUSTY design and results: https://www.tandfonline.com/doi/full/10.1080/00295450.2020.1725382 and https://www.tandfonline.com/doi/full/10.1080/00295450.2020.1730673
- **N28.** NRC, 10 CFR Part 53: https://www.ecfr.gov/current/title-10/chapter-I/part-53 ; Federal Register, microreactor licensing proposal, 1 May 2026: https://www.federalregister.gov/documents/2026/05/01/2026-08550/licensing-requirements-for-microreactors-and-other-reactors-with-comparable-risk-profiles
- **N29.** Radiant, DOE startup authorization: https://www.radiantnuclear.com/news/radiant-receives-doe-authorization-for-startup ; criticality status: https://goingcritical.org/reactor/radiant-kaleidos
- **N30.** Microreactor developer overview (Aalo, Valar and others): https://nuclearchain.net/smr/microreactors/

### Box documents read for this study

- `/workspace/grobie/h2-research/H2-DOSSIER.md`, `raw/H2_User_Manual.txt` and `raw/teardex-h2.txt` (read through).
- `/workspace/grobie/build-doc/GROBIE-H2-BUILD.md`, `GROBIE-BUILD-DOC.md`, `additions-from-the-bard.md`, `body-freeze-doc-audit-2026-12-05.md`, `5090-vs-thor-specs.md`, and `boss/PHASE1-BUILD-SHEET.md`, `boss/PHASES-2-4-ROADMAP.md` and `boss/OPEN-QUESTIONS.md` (history only).
- `/workspace/grobie/cad/ENGINEERING-DECISIONS-rev00.md` and the capture notes in `/workspace/grobie/cad/unitree-hole-drawing-official/`.
- `/var/tmp/pkg/Admiral-Sir-Grobie-Shop-Package-rev06c/`: `README.md`, `BOM-rev06c.csv`, sheet GRO-MS-000 Rev E, and `calc/frame_hand_calc_rev06a.md`.

*End of study, rev00. Written as a draft for the Proprietor's review. It does not change the Rev 06c package or any existing document.*
