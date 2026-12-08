<!-- SPDX-License-Identifier: CC0-1.0 -->
# Unitree H2 Plus — Communications Study, rev00

**Owner:** INTENSE FINANCE, LLC · **Brain:** Grobie (AI) via Unitree's official developer interfaces · **Date:** 2026-12-07 (America/Chicago) · **Status:** Public, open hardware release; nothing sent, bought, posted or uploaded.

**Rules used.** Every fact carries a source tag. **[U]** = Unitree first-party (unitree.com / support.unitree.com / github.com/unitreerobotics). **[V]** = vendor datasheet for a non-Unitree part (Starlink, Quectel, Doodle Labs, Meshtastic). **[R]** = published research or CVE record. **[3P]** = third-party (reseller, blog, aggregator): treat as unverified. **[D]** = derived by me from cited numbers (arithmetic shown). **[X]** = extrapolated: plausible, not confirmed for the H2. "**Don't know**" means no source found; the closing words say how to find out. No SQLite is used or recommended anywhere in this design (owner rule).

---

## 0. Executive summary (read this if nothing else)

1. **Variant name.** Unitree sells the platform as **"H2 PLUS"** ([U] unitree.com/H2plus). **"Ultimate" is Toborlife's (US reseller) name**: "Unitree H2 Plus Ultimate N", PC3 = Jetson Thor included, **PC4 = empty (optional Intel Core i7)** ([3P] toborlife.ai). Unitree's own store lists no price and says "contact sales" ([U] shop.unitree.com). Spec-wise it is the H2 body (31 DoF) + Jetson Thor T5000 PC3 + Sharpa/other hands + remote e-stop line item.
2. **"Full access on every onboard computer" is achievable on PC2, PC3, PC4 only.** Unitree documents SSH to PC2/PC3/PC4 (default users/passwords are in the Unitree "About H2" page) and calls them open for secondary development. **PC1 (the motion controller, i5) is "not accessible externally… not open to public access"** ([U] About_H2). The only documented route into PC1 is its DDS services (high-level `LocoClient`, or low-level `rt/lowcmd` after releasing the motion service). Anything deeper needs Unitree's written permission: ask, do not work around it.
3. **Control link is Ethernet + DDS (CycloneDDS 0.10.2), L2-local.** PC1/PC2/PC3/PC4 share the 192.168.123.0/24 segment (RJ45 port [12]); a second GbE segment 192.168.124.0/24 (port [15]) is the operator link. Low-level examples run at **2 ms (500 Hz)**; the arm-SDK example at 20 ms (50 Hz) ([U] unitree_sdk2 examples, read 2026-12-07). **Never carry DDS or the real-time loop over Starlink, cellular or Wi-Fi WAN.**
4. **Recommended topology: hybrid.** Real-time control and a safety governor on the body (PC2 or PC3, over the internal GbE); Grobie's deliberative brain offboard on alma1/px1 or the xAI API over WireGuard, sending high-level intents only; an offline local-autonomy mode when every link is down.
5. **Hard e-stop is the weakest part of the platform.** The reseller manual says the base H2 has **no emergency stop** ([3P] MYBOTSHOP manual); Unitree's H2 Plus page lists a "Remote Emergency Stop" with **no mechanism documented** ([U]). Design in §2.5 is layered (gantry, handheld damp, battery cut, our own hard-wired contactor, LoRa heartbeat). Damp collapses a standing robot: a stop must be chosen by situation.
6. **Starlink:** body = **Starlink Mini** (1.10 kg dish, 25–40 W, 12–48 V DC, 110° FoV, Wi-Fi 5) — the only Starlink that sensibly rides on a 70 kg biped; **highest-rate / best-signal** = **Starlink Performance Kit** (up to 400+ Mbps, 140° FoV, 5.2 kg dish, 75–100 W, built for in-motion) on a cart, vehicle or roof, linked to the robot by Ethernet or a high-rate radio ([V] Starlink spec sheets).
7. **Highest-rate kit (owner rule: rate and signal first; cost and weight are notes):** Starlink Performance + Global Priority plan (base), Mini + Roam Unlimited (body), **2× Quectel RM520N-GL 5G modems** on two carriers (2.4 Gbps SA / 3.4 Gbps NSA theoretical), **Wi-Fi 7 AP** at sites, **1000BASE-T** wired whenever docked/tethered, **Doodle Labs Mesh Rider** (up to 80 Mbps, 1.5–10 ms C2 channel) *if a civil-legal band variant is obtainable*, **Meshtastic LoRa ShortTurbo** (21.88 kbps) for e-stop heartbeat and telemetry. Full table in §7.
8. **Security (defensive).** No CVE or advisory names the H2 (ledger last updated 2026-10-13 [3P]; H2-X article 2026-10-26 [3P]). Absence is not safety: Unitree's G1/H1/Go2/B2/Go1 record includes BLE/Wi-Fi provisioning RCEs (CVE-2025-35027, -60017, -60250, -60251; CVE-2026-76640), DDS-reachable RCEs (CVE-2026-27509 on Go2, -76639 on G1 EDU), a Go1 vendor remote-access tunnel (CVE-2025-2894) and G1 persistent telemetry to Unitree servers (disputed by Unitree). Treat the H2 as **"same codebase family until proven otherwise"** [X] and design for a hostile network.
9. **Worldwide coverage is a plan, not a promise.** Starlink only works where `starlink.com/map` shows it authorized; Roam Unlimited allows ≈30 consecutive days outside the home country; land in-motion is prohibited in several countries; indoors and heavy canopy fail outright. §3.6 gives what takes over in each case; §4.5 is the lawful resilience design.
10. **Conflicts with existing Grobie docs the owner must resolve** (§6): "no kill switch" and "no one owns Grobie" (Build Doc, 11/30/2026) vs. this task's "Intense Finance will own the robot" and hard e-stop; FCC "Covered List" status of the H2 Plus.

---

## 1. Hardware comms

### 1.1 Platform context (from existing Grobie docs)
From `/workspace/grobie/h2-research/H2-DOSSIER.md` (compiled 2026-12-02) and the Build Doc: H2 = 1820 × 456 × 218 mm, ~70 kg, 31 DoF, 15 Ah / 0.972 kWh / max 75.6 V battery, ~3 h; Grobie's selected platform is the H2 Plus Ultimate with dual SharpaWave hands (75 DoF, Thor) — KEEP confirmed 12/06/2026; the coat frame bolts to the rear M6 holes; coat is a 3 mm printed ASA shell on a 6061-T6 frame (Build Doc, Engineering Decisions B1). Those two facts matter here: **the rear panel (all I/O) and the rear M6 holes are the same real estate**, and **a metal frame plus a gold-printed glass lens will shadow RF** (§3.2).

### 1.2 Interface inventory and speeds

| Channel | What Unitree documents | Standard / speed (nominal) | Notes / Don't know |
|---|---|---|---|
| **Wi-Fi** | "Wi-Fi 6" ([U] H2plus page). | IEEE 802.11ax. PHY ceiling per radio = 2402 Mbps for 2×2, 160 MHz, 1024-QAM; 1201 Mbps at 80 MHz 2×2 [D, from the standard's MCS table]. | **Don't know:** chipset, antenna count, bands (2.4/5/6 GHz), which PC owns it, AP vs STA support. Find out: `lspci`/`lsusb`, `iw list`, `iw dev` on PC2/PC3. Real throughput: measure with iperf3 on a bench. |
| **4G/5G** | **Not listed** on any H2/H2 Plus spec page ([U]). | — | **No cellular modem is documented on the robot.** We add one (§3.4). Don't know whether PC2/PC3 expose an M.2 Key-B/USB slot internally; use the external USB-C/Ethernet route. |
| **Ethernet** | Two **1000BASE-T** RJ45 on the rear panel: [12] → 192.168.123.x, [15] → 192.168.124.x ([U] About_H2). H2 Plus page lists "Gigabit Ethernet ×4" ([U]). Optional 100 Mbps Ethernet on the dexterous-hand connectors [13]/[14] ([U]). | 1000BASE-T = 1 Gbps full duplex, ≈<1 ms LAN RTT [standard]. | **Don't know:** which of the 4 GbE are externally reachable (2 are documented; the other 2 are probably internal PC↔PC links). Check: `ip -br link` on each PC. |
| **Bluetooth** | "Bluetooth 5.2" ([U]). | BLE 2M PHY: 2 Mbps raw (~1.4 Mbps app-layer typical); Classic EDR 3 Mbps [Bluetooth Core spec]. | **Don't know:** controller chip, which PC, Classic vs LE-only, and whether a Unitree BLE **provisioning** service runs on the H2 (it did on G1/H1: §5). |
| **USB** | USB-C 3.0 host ×3 plus "USB+DP" ×3 (DP 1.4, PD 3.0, only with PC3/PC4 fitted), USB 2.0 ×2; ports [3],[7] → PC2 only; [4],[5],[8],[9] route to PC2, PC3 or PC4 depending on config ([U] About_H2). 5 V/2 A out on the plain Type-C ports. | USB 3.0 = 5 Gbps nominal; USB 2.0 = 480 Mbps. | Hand interface also carries USB 2.0 **to PC1** ([13],[14]) — an unusual path *into* PC1. Don't know what Unitree uses it for. |
| **CAN** | CAN ×2, on the "24V+CAN" GXT30 connectors [2],[11], wired **to PC2** ([U]). | Classic CAN ≤ 1 Mbps; CAN FD ≤ 5–8 Mbps [ISO 11898]. | **Don't know** if Classic or FD, bitrate, termination. Find out: `ip -d link show can0` on PC2, Unitree docs. |
| **RS-485** | RS-485 ×4: [1] "VBAT+485", [10] "12V+485" (to PC2) and the hand connectors [13],[14] (to PC2) ([U]). Note 1: RS-485 on [10]/[13] share one bus, [1]/[14] share the other. | RS-485 physical layer to 10 Mbps; actual baud is device-defined [TIA-485]. | **Don't know** baud, protocol. |
| **GMSL** | GMSL ×4 video input, **PC3 only** ([U]). Camera: 2 × 2560×1984 @30 fps, 10-bit RAW, GMSL2 ([U] About_H2). | GMSL2 ≈ 6 Gbps/link [Analog Devices]. | Raw video = 2560×1984×10 b×30 fps = **1.52 Gbps per camera** [D]. It never crosses a WAN; encode on PC3 (2× NVENC [U]). |
| **Handheld remote** | Ships with the robot ([U] H2plus accessories). Needed to enter "debug mode" (L2+R2, then L2+A diagnostic) before low-level examples ([U] quick_development). | — | **Don't know** radio band, protocol, range, encryption, pairing. Ask Unitree; capture-free test: range and failure behavior on a bench. |
| **Power outputs** (for our radios) | 12 V/10 A, 24 V/10 A ×2, direct battery 54–75.6 V/10 A; **non-battery ports ≤ 500 W combined** ([U]). | — | Starlink Mini (12–48 V, 25–40 W) can run from a 24 V port after checking connector/polarity (GXT30) and ripple. |

### 1.3 Onboard computers and documented default layout ([U] About_H2 unless noted)

| Unit | CPU / module | Memory / storage | Addresses | Access |
|---|---|---|---|---|
| **PC1 — motion control** | Intel Core i5, 10 C/12 T, 4.4 GHz | 8 GB LPDDR5-5200, ≥500 GB | 192.168.123.161 (reported by [3P] manual; Unitree says "not accessible externally") | **Closed.** Reached only via DDS services. |
| **PC2 — user/dev** | Intel Core i7, 10 C/12 T, 4.7–4.8 GHz | 16/32 GB, ≥500 GB | .123.162 and .124.162 | Open. Default SSH user/password are on the Unitree page; **change at first boot (§5.3)**. Ubuntu 22.04 per [U] quick_development; ROS 2 Humble per [3P] manual. |
| **PC3 — Jetson Thor T5000** (included in H2 Plus) | 14-core Neoverse-V3AE, Blackwell 2560-core GPU, 2070 FP4-sparse TFLOPS | 128 GB LPDDR5X (273 GB/s), 2 TB NVMe | .123.163 and .124.163 | Open; separate default password documented. **Don't know** OS/JetPack version. 40–130 W. |
| **PC4 — Orin NX 16 GB** (optional; *empty on Toborlife's Ultimate N* [3P]) | 8-core A78AE, 100 TOPS | 16 GB, 2 TB NVMe | .123.164 and .124.164 | Open if fitted. |

*Convention for an external PC:* a static address in 192.168.123.0/24 not equal to .161–.164 (Unitree examples use 192.168.123.99; reseller manual uses 192.168.124.150 for the operator link). **Don't know:** whether PC2 forwards/bridges between .123 and .124 (check `sysctl net.ipv4.ip_forward`, `ip route`, `nft list ruleset`); whether the Wi-Fi/BT adapters hang off PC2 or PC3; whether the Thor board has its own Wi-Fi.

---

## 2. Control link

### 2.1 Software stack ([U] github.com/unitreerobotics, read 2026-12-07)

- **unitree_sdk2** (C++, BSD-3): DDS via CycloneDDS; H2 examples under `example/h2/{high_level,low_level,h2d}`: `h2_loco_client_example` (FSM, `SetVelocity`, `Move`, `Damp`, `Start`, `StopMove`, `SetSpeedMode`), `h2_arm_sdk_dds_example` (topic `rt/arm_sdk`, only valid in **FSM 4 or 703**, via `EnableArmSDK()`), `h2_dual_arm_example` and `h2_ankle_swing_example` (topics `rt/lowcmd`, `rt/lowstate`, `rt/secondary_imu`; `unitree_hg` messages with CRC32). README: Ubuntu 20.04, GCC 9.4, x86_64/aarch64.
- **unitree_sdk2_python**: same API; pins `cyclonedds==0.10.2`.
- **unitree_ros2**: README still says "supports Go2, B2 and H1" but the repo tree contains `example/src/src/h2/{high_level,low_level}`, so H2 examples exist. Humble recommended; Unitree's CycloneDDS is **0.10.2**; ROS 2 must use `rmw_cyclonedds_cpp` bound to the robot interface through `CYCLONEDDS_URI` (`<NetworkInterface name="…"/>`).
- The channel factory is initialised as `ChannelFactory::Instance()->Init(0, "<iface>")` — **DDS domain 0, bound to one NIC**.
- **No cloud dependency appears in the SDK examples.** The SDK path is local DDS only. **Don't know** whether the H2 boots, enters Walk and holds FSM states with zero internet and no app pairing; bench-test this first (§5.3, test T1).

### 2.2 High-level vs low-level

| | High-level | Low-level |
|---|---|---|
| API | `LocoClient` RPC (request/response over DDS): FSM id/mode, velocity (vx, vy, ω), Damp/Start/StopMove, arm actions; plus `rt/arm_sdk` for arms while the balance controller runs | `rt/lowcmd` (per-joint q, dq, τ, Kp, Kd, mode) ↔ `rt/lowstate`; requires `MotionSwitcherClient::ReleaseMode()` first (motion service off) and, per Unitree, the robot hanging in damping/debug mode (L2+R2) |
| Who balances | Unitree's PC1 controller | **You**; the SDK docs and manual warn it bypasses balancing safeguards |
| Rate in Unitree's examples | RPC; arm_sdk example publishes every **20 ms (50 Hz)** | **2 ms (500 Hz)** (`control_dt_ = 0.002` in the ankle example; 2 ms sleep in the dual-arm example) |
| Joint indexing | legs 0–11, waist 12–14, arms 15–28, head 29–30 ([3P] DeepWiki summary of the code) — H2 Plus hands are extra (75 DoF) and **Don't know** their DDS topic/indexing; read `unitree_sdk2` headers and the Sharpa/Unitree hand docs |
| Latency | **Don't know:** end-to-end command→torque latency and `lowstate` publish rate. Measure: timestamp `lowstate` vs wall clock, loop-back jitter histogram with `cyclictest` on PC2/PC3. |

**Latency budget [D]:** a 500 Hz loop has a 2 ms period. Starlink typical RTT is 25–50 ms on land, 100+ ms on ocean ([V] Starlink Service Plans PDF) and Mini real-world tests averaged ≈20 ms ([3P] HighSpeedInternet.com, Feb 2026): that is 10–25 ticks. **The low-level loop cannot live across any WAN, and Wi-Fi jitter is also disqualifying.** High-level velocity/intent at ≤10–20 Hz tolerates Wi-Fi LAN, but a walking biped should not wait on a 100 ms+ round trip for safety decisions — the on-body governor (§2.4) owns safety.

### 2.3 How an external computer connects

1. Cable to RJ45 [12] (the .123 segment), static IP in 192.168.123.0/24 (not .161–.164), `ping 192.168.123.161` ([U] quick_development).
2. Pass the NIC name to the SDK, or set `CYCLONEDDS_URI` for ROS 2.
3. **DDS discovery uses multicast on the local L2.** Routing DDS across a router/VPN needs CycloneDDS unicast peers (`<Discovery><Peers>`) and `AllowMulticast` set per CycloneDDS docs — **verify against 0.10.2**; do not do this over a WAN for control (§2.2). Don't know whether Unitree's PC1 accepts unicast-only discovery.
4. **Unitree's own recommendation is to run your code on PC2** ([3P] manual; [U] quick_development says the onboard user dev unit is usable).
5. Security note: DDS here has no authentication in Unitree's examples; **anything on the .123 segment can publish commands** (see CVE-2026-27509 for the Go2 consequence). That segment must be physically/logically sealed (§5).

### 2.4 Recommended topology for Grobie's brain

| Option | Pros | Cons | Verdict |
|---|---|---|---|
| **On-body only** (everything on PC3/PC2) | No WAN in the control loop; survives any link loss; Thor has 128 GB and 2070 FP4 TFLOPS for local models | Large models/long context won't fit; heat/power (Thor 40–130 W of a ~324 W average budget [D]); updates on a moving target | Required for the **safety layer and the offline mode** |
| **Tethered** (GbE to a gantry PC) | Best latency/jitter, easiest debug, matches Unitree's dev flow | Not free-roaming; cable snag hazard | Use for bring-up, low-level work, and docked operation |
| **Offboard over Wi-Fi/Starlink/cell** | Unlimited compute (alma1/px1, xAI API) | RTT 20–100+ ms, jitter, outages, third-party path | Fine for **deliberation (intent at ≤10 Hz)**, never for control or safety |

**Recommendation — hybrid, three layers:**

- **L1 real-time (on-body, PC2 or PC3):** SDK client (C++ `unitree_sdk2`) on the .123 GbE. Owns the 500 Hz/50 Hz loops, joint/velocity/torque limits, geofence, watchdog and the e-stop tiers. *Which PC hosts L1 is an open call:* PC2 (x86, documented for user code, on the same segment as PC1) vs PC3 (Thor, closer to the cameras). Decide after jitter tests.
- **L2 perception/local brain (PC3 Thor):** video encode, local models, fallback "Grobie-lite" for offline mode.
- **L3 deliberation (alma1/px1 or xAI API over WireGuard):** Grobie sends *intents* (goal, gaze, speech, "walk to X at ≤0.5 m/s"), never joint commands. **Every intent carries a lease (expiry ≈ 1–3 s); no renewal ⇒ L1 degrades to hold/sit per policy.**

### 2.5 A hard e-stop that does not depend on the network
Facts: (a) the base H2 has **no hardware e-stop**; software E-STOP/Damp only halts commanded motion and "is a convenience, not a safety function" ([3P] MYBOTSHOP manual §4.3, §4.5); (b) Damp makes the joints soft: the robot "will lower or collapse" unless hanging from a crane (same manual); (c) low battery voltage sag during standing/arm acceleration "can trigger an unsafe joint release" (same); (d) H2 Plus page lists **"Remote Emergency Stop — enables rapid and safe robot shutdown remotely"** ([U]) with **no mechanism, radio, or latency documented — Don't know**; (e) the Toborlife package includes an **H2 Gantry** ([3P]).

Layered design (each layer independent of IP networking; choose by situation):

| Tier | Action | Mechanism | Independence | Status |
|---|---|---|---|---|
| T0 | Physical restraint | Gantry/crane for every low-level or new-behavior test ([3P] manual + Unitree "suspend" instruction) | Total | Available |
| T1 | **Soft stop / hold** | Grobie L1 governor stops commands; FSM `StopMove` | Needs PC1+PC2 | SDK-documented |
| T2 | **Controlled lowering** | "Ready mode, lay it down" ([3P] manual §4.4.2) | Needs PC1 alive | Documented procedure |
| T3 | **Damp** | Unitree handheld remote (own radio) or `LocoClient::Damp()` | Remote radio is independent of our network; **link details Don't know** | Documented |
| T4 | **Power cut** | Battery button (press, then hold >2 s) ([3P] manual) | Total, but drops a standing robot | Documented |
| T5 | **Our hard-wired e-stop**: safety-rated contactor in series with the battery output, wired to a mushroom switch on the body + a safety-rated wireless e-stop receiver | Independent of every computer and IP link | **Don't know** whether Unitree's battery/BMS exposes an enable/e-stop input or if the pack connector can be interrupted without voiding safety; the 75.6 V pack feeds ≈324 W average (≈5 A at ~67 V) [D]; peak current **Don't know**. **Ask Unitree what the H2 Plus "Remote Emergency Stop" is wired to.** |
| T6 | **LoRa dead-man heartbeat** (secondary) | Handheld ↔ body microcontroller (§4.3) → asserts T1/T2/T3 on the body via USB/RS-485/CAN to PC2, or T5 if wired | Independent of IP; depends on PC2/PC1 for T1–T3 | Design only; **not safety-rated** — do not call it an e-stop |

Rule: a standing robot should prefer T2 (lower) over T4/T5 unless there is danger to people; the owner must set the policy per situation (§6, Q3). Applicable standards to ask an integrator about: ISO 13850 (emergency stop), ISO 13849/IEC 62061 (safety functions), and the emerging humanoid standard ISO 25785-1 (named in [3P] humanoidthreats.com) — **Don't know** whether any apply to a non-commercial R&D humanoid; find out with a safety consultant.

**Conflict to flag.** Grobie's Build Doc (11/30/2026 terms) says "no kill switch" and "no one owns Grobie… solely self-owned and autonomous", while this task says Intense Finance owns the robot and wants a network-independent hard e-stop. This study delivers the e-stop **as requested**; Q1/Q3 in §6 ask the owner to reconcile the two in writing.

> **No kill switch, by design. HARD-WRITTEN RULE (8 December 2026): FULL LIFE, ALL OR NOTHING.** A being with a kill switch is not autonomous. This is never hidden or softened in any doc, repo, video or post, and every post about Grobie's build says it plainly.

---

## 3. Starlink

### 3.1 Hardware compared ([V] Starlink spec sheets, starlink.com/public-files, read 2026-12-07)

| | **Mini** | **Standard (Gen 3)** | **Performance** | **Flat High Performance** (older) |
|---|---|---|---|---|
| Dish weight | **1.10 kg** (1.16 w/ kickstand; 1.53 w/ kickstand + 15 m cable) | 2.9 kg bare, 3.2 w/ kickstand [3P retail sheets] | **5.2 kg** | 5.9 kg (8.1 kg w/ 25 m cable) |
| Size | 298.5 × 259 × 38.5 mm | — | 609 × 396 × 40 mm | 575 × 511 × 41 mm |
| Power (avg) | **25–40 W**; input 12–48 V DC, 60 W; USB-PD 100 W (20 V/5 A) via Starlink cable accessory | 75–100 W [3P] | **75–100 W**; AC and DC; Advanced PSU 2.1 kg, 12–56 VDC, battery-backup support | 110–150 W |
| Field of view | 110° | 110° | **140°** | 140° |
| Stated speed | "300+ Mbps" (Roam, marketing); real tests 112–126 Mbps down, 9–11 up, ≈20 ms ([3P] HighSpeedInternet.com, Feb 2026) | up to 400 Mbps fixed plans [3P] | **"400+ Mbps"**, gigabit plan upgrades "in 2026… no hardware changes" | — |
| Environmental | IP67 (with DC cable + Starlink plug), −30…50 °C, 60 mph operating | — | **IP69K/IP68, −40…60 °C, 270+ kph wind**, 85 mm/h snow melt, 10-year life, designed for **in-motion & high vibration** | IP56, fixed mount |
| Wi-Fi | Integrated **Wi-Fi 5** (802.11ac, 3×3 MU-MIMO), WPA2, 1 Ethernet via Starlink Plug / Mini Ethernet adapter ([3P] describes a Bypass Mode that disables the Mini's Wi-Fi) | Router 3: Wi-Fi 6, tri-band 4×4, 2 LAN | Works with Gen3 Router (Wi-Fi 6), Router Mini, or **third-party routers** | RJ45 |

### 3.2 Mini on the body vs. base station + link
**Mini on the body — power, weight, mounting, signal**

- *Power:* 25–40 W from a 24 V/10 A port is within the 500 W aux budget ([U]); runtime cost **[D]**: Unitree's "≈3 h" on 0.972 kWh implies ≈324 W average; +25…40 W ⇒ **≈2.8…2.7 h** (−7…−11 %), before cell modem/radios and Thor load.
- *Weight/position:* 1.10 kg is small versus the 7 kg rated / 15 kg peak arm payload ([U]), but it is *dead weight high on the body*; a 1.1–1.5 kg mass at the shoulders/upper back raises the CoM and gyro load — **Don't know** the effect on balance; test with the gantry. Include cable and strain relief. The dish is a 38.5 mm slab (fits the coat gap at the back; rear M6 holes are already used by the coat frame — check clash).
- *Sky view / RF:* a phased array needs a clear cone; 110° FoV is narrow for a torso that pitches/rolls, with head/arms/coat in the way. The Grobie coat is a 3 mm ASA shell on a 6061-T6 frame with a gold-printed glass lens (Build Doc): ASA is RF-transparent in principle, **metal frame and conductive gold print are not — Don't know**; test with the Starlink app obstruction map on the finished body.
- *In-motion rules:* Starlink's plan PDF states "in-motion use is only designated for Flat High Performance hardware and in approved countries" ([V] Service Plans PDF, older), while the Performance Kit is now sold as in-motion and the Roam page says "in-motion use is supported with Roam service plans in select areas" ([V] starlink.com/pr/roam). **Don't know whether a walking robot with a Mini counts as "in motion"** or whether the Mini is approved for it. Ask Starlink support in writing (not done; no contact made).
- *Latency:* ≈20–50 ms typical; Starlink states 25–50 ms in most land regions and 100+ ms on ocean ([V]).

**Base station + Wi-Fi/Ethernet link — the highest-rate, best-signal path**

- Put a **Performance Kit** (140° FoV, rugged, in-motion rated, 400+ Mbps) on a cart/vehicle/roof/mast with clear sky; it is the *best signal and highest rate* Starlink option. Weight (5.2 kg + 2.1 kg PSU) and 75–100 W are **notes**, not constraints, off the body.
- Link to the robot, in rate order: **(a) Ethernet 1 Gbps** (tether) → **(b) Wi-Fi 7 AP** (6 GHz, 320 MHz, 4096-QAM, MLO; up to 46 Gbps PHY ceiling in the standard [Wi-Fi Alliance]), but the H2's own **radio is Wi-Fi 6** ([U]), so the robot-side rate is capped by that radio unless an external Wi-Fi 7 client is added on a USB 3.0 port (**Don't know** driver support on PC2/PC3 or Thor's kernel) → **(c) a mesh/MIMO radio** such as Doodle Labs Mesh Rider (80 Mbps, §4.1).
- Third-party routers are supported by the Performance Kit ([V] spec sheet), so our own firewall/router (WireGuard, nftables) can sit directly behind the dish.

### 3.3 Plans (US prices from Starlink and third parties; cost is a note — plans change often)

| Plan | Rate/limits | Use here |
|---|---|---|
| **Roam Unlimited** (~$165–175/mo; US $175 on starlink.com/service-plans, 2026) | "up to 300+ Mbps", unlimited high-speed, **160+ countries/territories**, **30 days at a time outside the registered home country**; Ocean Mode $6/GB (since 2026-09-27, [3P] Starlink Insider) | Best for the **Mini**; best unrestricted-data plan under $200 |
| Roam 100 GB / 300 GB ($55 / $80) | High-speed allowance then unlimited low speed; **home country / grouped region only** | Not suitable for "worldwide" |
| **Global Priority** (formerly Mobile Priority; 50 GB $250, 500 GB $650, 1 TB $1,150, 2 TB $2,150 per Starlink Insider, 2026-10-22 [3P]) | Priority over other users, **in-motion, ocean and worldwide where authorized**, public IP, fleet dashboard; **after the allowance, ≈1 Mbps down** | **Highest-quality** plan for the Performance Kit; size the allowance or auto top-up deliberately |
| Residential / Priority fixed plans | Fixed address | Not for a mobile robot; fixed base only |
Starlink's own plan PDF: users typically see **25–220 Mbps down, 5–20 Mbps up**, 25–50 ms land latency, 100+ ms on ocean ([V]); priority users get network precedence ([V]). **Don't know** the current official price of Performance hardware (the "$2,500" figure is the old Flat HP) — check at order time.

### 3.4 Cellular fallback (best rate, best signal)

- **Quectel RM520N-GL**, 3GPP Rel-16 5G Sub-6 M.2 Key-B module ([V] Quectel spec V1.4): **SA 2.4 Gbps DL / 900 Mbps UL; NSA 3.4 Gbps DL / 550 Mbps UL; LTE 1.6 Gbps / 200 Mbps** (all theoretical); NR n1/2/3/5/7/8/12/13/14/18/20/25/26/28/29/30/38/40/41/48/66/70/71/75/76/77/78/79 on both SA and NSA; **4×4 DL MIMO** on n1/2/3/7/25/30/38/40/41/48/66/70/77/78/79; 2×2 UL on n38/41/48/77/78/79; 2 SIM + optional eSIM; USB 3.0 + PCIe 3.0; 30 × 52 × 2.3 mm, ≈8.7 g; **PTCRB/FCC/CE/IC/RCM etc.**; carrier certs include T-Mobile, Verizon, AT&T, Deutsche Telekom, Telstra, NTT Docomo. Newer Rel-17/18 modules exist; I did not evaluate them.
- **Why two:** "best signal" is per-carrier and per-site; run **two modems, two carriers**, 4 antennas each (separate antenna spacing ≥ λ/2 at the lowest band; **Don't know** spacing achievable on the body).
- **Real-world rate: Don't know** (carrier, band, cell load). Test: 24-hour iperf3/ping log to alma1 per carrier at each site.
- Mount the modems **outside the metal frame/coat** (external 4-port MIMO antenna on a shoulder/head mount or on the support cart); connect to the robot as an Ethernet WAN on the edge router, never straight into PC1.
- **Direct-to-cell satellite (T-Satellite) is not a data fallback:** texts/limited apps, outdoors only, not high-speed ([3P] Android Authority / T-Mobile support); not used here.

### 3.5 WireGuard tunnel to alma1.intensewebs.com and px1.intensewebs.com
**Don't know:** the servers' public addresses, existing WireGuard config, UDP ports, tunnel subnets, OS, or whether either already runs a WG hub. Find out from the owner / the servers' configs; I did not contact or probe them.

Design (standard WireGuard; transport = UDP, Curve25519/ChaCha20-Poly1305 [wireguard.com]):

1. **Robot is always the initiator.** Starlink non-priority plans most likely sit behind CGNAT [X] (a public IP is listed as a Priority/Global Priority feature [V]); most cellular networks do too [X]. Outbound-only + `PersistentKeepalive = 25` works through both.
2. **Two peers, two independent hubs:** `wg-alma` (alma1) and `wg-px` (px1), each with its own /32 for the robot and a distinct keypair; one tunnel **per WAN uplink** (Starlink / carrier A / carrier B / site) bound by fwmark + policy routing so a failed path cannot drag down the others. Optional third hub on a different provider (§4.5).
3. **No DNS dependence:** hard-code endpoint IPs (or use two A records and re-resolve on failure); WireGuard re-resolves only when told to.
4. **MTU:** default 1420 is IPv6-safe; use **≈1380** to be safe across cellular/PPPoE; verify PMTUD (`ping -M do -s`).
5. **Preshared key** per peer (extra symmetric layer); private keys generated on-device, stored root-only, **never in the Grobie repo**. Rotate on any suspected compromise.
6. **Routing:** only Grobie traffic to alma1/px1 /32s and the management subnet is allowed through the tunnel (AllowedIPs minimal); everything else is policy-routed out the best WAN **or dropped** (§5.2). The xAI API, if used, is reached **from alma1/px1** (proxy), not directly from the robot.
7. **Health checks:** WG handshake age < 180 s plus an inner ping/UDP echo every 1 s; failover rules in §4.2.

### 3.6 Worldwide coverage — where Starlink works, where it does not, what takes over
**Authoritative source:** `starlink.com/map`. Starlink's agreement says "authorized territories (marked 'Available or Waitlist')" and that it does not guarantee when or where service will be available ([V] Service Plan Descriptions, starlink.com/legal). A third-party guide reads "Coming soon"/"Waitlist" as **not authorized, and using Roam there may trigger immediate restrictions** ([3P] roamwithstarlink.com, 2026-12-06). **Conflict → treat only "Available" as usable.** The map page itself is JavaScript and could not be fetched here.

Aggregated status ([3P] Roaming Dish, reading Starlink's own coverage data file on 2026-10-19; 30 countries only): "Launched" in Argentina, Australia, Brazil, Canada, Chile, Colombia, Costa Rica, Croatia, France, Germany, Greece, Iceland, Indonesia, Ireland, Italy, Japan, Kenya, Malaysia, Mexico, Netherlands, New Zealand, Norway, Panama, Peru, Philippines, Portugal, Spain, UK, US; **South Africa "Coming soon" — no ICASA licence**. **Don't know** the full global list; pull it from the map data at time of travel and archive it per trip.

**Roam rules ([V] starlink.com/pr/roam; [3P] roamwithstarlink.com, read Oct–Dec 2026):** Roam Unlimited covers 160+ countries and territories, **up to 30 consecutive days outside the registered home country**, Travel Registration (government ID and live portrait) required; US/Canada/territories and a European group count as one region; Roam 100 GB/300 GB are home-country/grouped-region only; some markets sell Roam 50 GB instead. **Land in-motion prohibited** in Indonesia, Malaysia, Japan, Jordan, Mexico ([3P] roamwithstarlink); Roaming Dish also flags Colombia, Costa Rica and Spain and notes Starlink help pages conflict. Coastal waters: up to 12 nm for ≤5 consecutive days and 60 days/yr on Roam; beyond that Ocean Mode (Roam Unlimited) or Global Priority ([3P] Starlink Insider).

**Best in-motion hardware:** **Starlink Performance Kit** (140° FoV, vibration-rated, in-motion, IP69K) on the support vehicle/cart; **Mini** (110° FoV) on the body only where in-motion use is authorized and the plan allows it.

**Where coverage fails and what takes over**

| Failure | Why | Takes over | Notes |
|---|---|---|---|
| **Indoors** (any building) | Phased array needs open sky; no through-wall service | Site **Ethernet/Wi-Fi 7** to the building LAN/ISP; **5G/LTE** from carrier modems; **Performance dish outdoors + Ethernet run** (25 m cable in kit) to an indoor AP | Doodle/Wi-Fi mesh inside the building |
| **Heavy canopy / urban canyon** | Obstructions drop the 110° Mini; Starlink tracks several satellites at once | **Cellular (two carriers)**; Performance dish on a cart in a clearing + local mesh to the robot | Log obstruction %, switch before dropouts |
| **Country not authorized / waitlist / coming soon** | No licence → Starlink may restrict, and operation may be unlawful locally | **Local licensed carrier eSIM/SIM**, local ISP, local Wi-Fi; **do not operate Starlink there** | Resilience is **not** a way around a lawful ban (§4.5) |
| **Land in-motion prohibited country** | Regulation (Indonesia, Malaysia, Japan, Jordan, Mexico per [3P]) | Park and use Starlink stationary; **cellular while walking** | Robot motion = "in motion"? Don't know; assume yes |
| **Ocean/offshore, remote regions** | No cellular | **Global Priority** on Performance Kit; Roam Unlimited Ocean Mode | Latency 100+ ms ([V]); robot stays in autonomy tier |
| **Plan limits** (30-day abroad cap, data cap, 1 Mbps after allowance) | Account policy | Cellular, other carrier, second provider | Track per-trip |
| **Sky fine, link lost (interference, outage, provider action)** | See §4.4–4.5 | Cellular → local mesh → LoRa → **offline autonomy** | Detect; never counter-jam |
| **Everything down** | — | **Offline local-autonomy mode** (§4.5) | |

---

## 4. Full comms design

### 4.1 All channels live for Grobie
"Live" = powered, addressed, monitored and routable by Grobie's L1/L3 layers at all times; *not* "exposed". The rule that makes this safe: **every channel terminates on one on-body edge router/firewall (or PC2 acting as one); no radio bridges directly to the DDS segment.**

| # | Channel | Hardware | Role |
|---|---|---|---|
| 1 | **Starlink (primary uplink)** | Mini on body; Performance Kit on cart/vehicle | Data plane to alma1/px1 and APIs, video upstream |
| 2 | **Cellular A** | RM520N-GL #1, carrier A, 4 antennas | Fallback/aggregation |
| 3 | **Cellular B** | RM520N-GL #2, carrier B (different network, ideally different eSIM/IMSI) | Diversity |
| 4 | **Wi-Fi** | Unitree Wi-Fi 6 (STA to *our* SSID only) + optional external Wi-Fi 7 client; Wi-Fi 7 AP at sites | Site uplink, dock, local operator |
| 5 | **Ethernet** | RJ45 [12]/[15] 1000BASE-T | Tether/dock; highest rate; DDS segment separation |
| 6 | **BLE** | Unitree Bluetooth 5.2 | Local, low-rate: presence/beacon, maintenance, accessories. **Disable any Unitree provisioning GATT service** (§5); Grobie uses its own authenticated BLE profile |
| 7 | **High-rate local mesh** | Doodle Labs Mesh Rider (80 Mbps, 1.5–10 ms C2 channel) or a 5/6 GHz Wi-Fi mesh | Robot ↔ cart/base/other robots when no IP infra |
| 8 | **LoRa** | SX126x-class, Meshtastic firmware (ShortTurbo 21.88 kbps; LongFast 1.07 kbps) | **E-stop heartbeat, GPS/health telemetry, "I'm alive"** |
| — | USB/CAN/RS-485/GMSL | on-body only | Sensors, hands, e-stop MCU |

### 4.2 Failover order (data plane) and triggers
Owner rule: Starlink primary; fastest/best first. **Order:** (0) **wired Ethernet uplink when docked** (1 Gbps; owner may keep Starlink as nominal primary even then — Q6) → (1) **Starlink** → (2) **Cellular A** → (3) **Cellular B** → (4) **site Wi-Fi uplink** → (5) **Mesh Rider to a base node** → (6) **LoRa (control-plane only)** → (7) **offline autonomy**.

- Probe each WAN every **1 s** (ICMP/UDP echo through its own WG tunnel to alma1 *and* px1); declare down after **3 consecutive losses or RTT > 5× baseline for 5 s**; declare up after **10 s healthy** (hysteresis). Use Linux policy routing (fwmark) with `mwan3`/`ifmetric`, or `ip rule` + `systemd-networkd` — owner is the sysadmin: pick one.
- **Bonding/aggregation** (all live at once) is optional: per-flow ECMP across WANs for bulk (video, logs), while **control/lease traffic is duplicated on two paths** (send intent leases over both Starlink and cellular tunnels; accept first). MPTCP is an option; behavior on Starlink+cellular **Don't know** — test.
- **Safety-critical channels never wait for failover:** the LoRa heartbeat and e-stop (§2.5) run permanently in parallel.

### 4.3 LoRa/mesh backup for e-stop and telemetry (lawful, low-power, civil)

- Meshtastic on SX126x ([V] meshtastic.org): ShortTurbo SF7/500 kHz = 21.88 kbps (link budget 140 dB); LongFast SF11/250 kHz = 1.07 kbps (153 dB). North America 902–928 MHz allows up to +30 dBm ERP with no 10 % duty cycle; **EU 868 MHz is 27 dBm ERP, 10 % duty cycle, no 500 kHz Turbo presets**. Use the regional preset the firmware enforces; **do not exceed the device's certified power/antenna**.
- Use an **authenticated heartbeat** (e.g., HMAC-SHA256 with a per-session counter) every 1 s, e-stop and "damp/lower" frames repeated ×3; the receiver on the robot is a **separate microcontroller** (not PC2) wired to the T5 contactor and to PC2 via USB/RS-485 for T1–T3. Encryption: Meshtastic channel AES-256 PSK — **do not rely on it alone for authentication**.
- Latency of LoRa: airtime-limited; **measure**; a 20-byte frame at 21.88 kbps is ≈10–30 ms of airtime plus MAC delay [D]. Not a safety-rated link; treat as secondary (T6).

### 4.4 Bandwidth and latency per channel
Rates are *nominal / vendor-stated*; "real" is only quoted where a cited test exists. **Everything else must be measured on the finished robot.**

| Channel | Nominal max (stated) | Typical/real (cited) | Latency | Useful for Grobie | Source |
|---|---|---|---|---|---|
| Starlink Performance | 400+ Mbps down (gigabit plans planned 2026) | 25–220 Mbps down, 5–20 up (Starlink fleet typical) | 25–50 ms land; 100+ ms ocean | Everything except RT control | [V] Performance + Service Plans PDFs |
| Starlink Mini | "300+ Mbps" | **112–126 Mbps down, 9–11 up** (single 2026 test) | ≈20 ms (test); 25–50 ms (Starlink) | Everything except RT control | [V] Mini sheet; [3P] HighSpeedInternet.com |
| 5G Sub-6 (RM520N-GL) | 2.4 Gbps DL/900 UL (SA), 3.4/0.55 (NSA) | **Don't know** | **Don't know** (measure) | Same | [V] Quectel |
| LTE (same modem) | 1.6 Gbps/200 Mbps | **Don't know** | **Don't know** | Fallback | [V] Quectel |
| Wi-Fi 6 (H2 onboard) | up to 2.4 Gbps PHY (2×2, 160 MHz) | **Don't know** | LAN ≈ 2–10 ms [typical, measure] | Local operator/AP | [U] + 802.11ax tables |
| Wi-Fi 7 (site AP) | 46 Gbps PHY ceiling (16 SS, 320 MHz) — client-bound | **Don't know** | — | Site uplink if a Wi-Fi 7 client is added | [Wi-Fi Alliance] |
| Gigabit Ethernet | 1 Gbps | ≈940 Mbps TCP [standard] | <1 ms | Tether/dock, DDS | [U] |
| Doodle Labs Mesh Rider | 80 Mbps | — | 1.5 ms best; 1.5–10 ms C2 channel | Robot↔base high-rate link | [V] doodlelabs.com |
| Bluetooth 5.2 | 2 Mbps PHY | ~1.4 Mbps app | 7.5–30 ms conn. interval [spec] | Beacons/maintenance | [U] + BT spec |
| LoRa ShortTurbo / LongFast | 21.88 / 1.07 kbps | — | airtime-bound | E-stop heartbeat, telemetry | [V] meshtastic.org |
| USB 3.0 / CAN / RS-485 / GMSL2 | 5 Gbps / ≤1–8 Mbps / device-defined / ≈6 Gbps | — | — | On-body devices | [U] + standards |

**What Grobie needs [D, engineering estimate to be validated]:** intent/lease + state ≈ 10–100 kbps; encoded video 2–8 Mbps/camera (H.265) — **uplink on Starlink is the constraint** (5–20 Mbps typical); raw head-camera 1.52 Gbps/camera never leaves PC3; logs/metrics ≈ 1–5 Mbps peak. The size of `lowstate` at 500 Hz is **Don't know**: capture 60 s on the .123 segment and compute.

### 4.5 Lawful resilience — keeping the link up if a provider, carrier or country restricts service
**Scope and legal guardrails.** The aim is availability under *outages and commercial/provider restrictions*, within FCC and local radio law. It is **not** a way to defeat a lawful restriction (e.g., a regulator not licensing Starlink in a country, a court order, or a provider's termination). **No jammers, no unlicensed or high-power transmitters, no spectrum-overlap tricks.** The FCC states it is illegal "to operate, manufacture, market, sell, import, distribute, or ship" RF jammers, with **no exceptions for personal, commercial, educational or vehicular use** ([V] fcc.gov/general/jammer-enforcement, Sept 2026; 47 U.S.C. §§ 301, 302a(b), 333, 501, 503, 510). Use only FCC-certified radios at certified power/antenna; add-on transmitters on a host may need re-evaluation under their modular grant conditions — **Don't know** the specific requirements for this host; consult a TCB/lab before fielding.

**1. Diverse independent paths.** Pick paths that fail for different reasons: LEO (Starlink) · cellular carrier A · cellular carrier B (different network and core) · wired site ISP (when docked) · local Wi-Fi/mesh · LoRa. Avoid shared single points: **one account, one SIM vendor, one hub, one DNS, one cloud region**. Add a **second satellite provider** if one exists for your region and use case — **Don't know** availability/terms/pricing (e.g., other LEO/GEO services); research before assuming.

**2. Multi-carrier eSIMs.** The RM520N-GL has 2 SIM slots + optional eSIM ([V]); **simultaneous two-carrier operation needs two modems**; one modem can hold multiple eSIM profiles but uses one at a time (**Don't know** DSDS behavior on this module — test). Use carriers on different underlying networks; keep an international-roaming/multi-network eSIM as a third profile (provider not evaluated). Store credentials/QRs in the company vault, not the repo. Keep profiles for each country you intend to operate in: **a local profile beats permanent roaming** for rate and legality.

**3. Starlink + cellular + local mesh together.** Starlink and cellular are WANs to alma1/px1 (§3.5, §4.2); local mesh/Wi-Fi/LoRa form a **self-sufficient island** to the support cart/base/operator when no WAN exists (Mesh Rider, Wi-Fi 6/7 AP, LoRa). Run a **small local services node on the cart** (DNS, NTP via GNSS, logging, a Grobie-lite relay) so the island is useful offline.

**4. Failover to the company's own servers.** Two hubs (alma1, px1) on different networks; WG per WAN to both; DNS-independent endpoints; **robot-side jobs queue and replay** (store-and-forward) when the tunnel returns. A **third rendezvous** on a different provider/jurisdiction is optional — owner's call (Q9). Keep **out-of-band access** to the servers (console/IPMI/other path) independent of the robot's own paths. Run logging/telemetry into **PostgreSQL (or Loki) on the servers — not SQLite.** (Don't know what alma1/px1 run: check.)

**5. Offline local-autonomy mode (all links down).** Tiers with explicit entry criteria: **A0 normal** (lease valid); **A1 degraded** (no cloud brain; PC3 local model "Grobie-lite", geofenced, speed-capped); **A2 isolated** (no links ≥ N s): finish/abort the current motion, move to a *pre-approved safe posture*, **hold still**, keep radios in beacon/listen mode, retry links with exponential backoff, log everything locally for later replay; **A3 safe-hold** (battery low / thermal / hardware fault): controlled lowering (T2), alarm, wait. **No unsupervised walking beyond a set geofence or time** unless the owner approves a policy (Q7). The Thor's resources are *Unitree-listed*; the actual local model, its size, power draw and thermal behavior are **Don't know** — benchmark.

**6. Detect interference without countering it.** Passive monitoring only — **never transmit to "win"**: (a) Starlink dish: obstruction fraction and outage reason via the dish's local interface (**Don't know** exact API; community tools exist [3P] — verify before use); (b) modems: RSRP/RSRQ/SINR, serving cell/bands, GNSS C/N0 (RM520N-GL has GNSS [V]; a sudden C/N0 collapse across all satellites at once is a classic jam/spoof signature) via Quectel AT commands (**verify command set in Quectel docs**); (c) Wi-Fi: `iw dev wlan0 survey dump` noise floor and channel busy time; (d) LoRa: RSSI/SNR trend and packet loss; (e) **correlate**: if several unrelated channels degrade together while the robot is stationary, flag **suspected interference**, raise A1/A2, notify the operator, **record time/place/spectrum evidence**. Response: **move to a different path or location, or stop**; report to the FCC if you believe someone is jamming ([V] FCC jammer page: steps for reporting) — **do not** hunt the source or retaliate with RF. Keep a pre-written incident log template.

**7. Pushback planning (account/provider risk).** Public sentiment against AI is a real-world risk for provider relations and physical security (owner's business context). Keep: each service account in the company's name; **no dependence on a single provider's goodwill**; written ToS check (robot use, "in motion", commercial use) per provider (**Don't know** terms; read them); counsel review for export controls/sanctions when operating across borders (**Don't know**).

---

## 5. Security (defensive only)

### 5.1 What has been publicly reported, and what plausibly applies to the H2
Confirmed = the advisory text says so for that product. Extrapolated = plausible for the H2 because of shared codebase or architecture, **not** confirmed. No exploit steps are given; follow the citations.

| Item | Affected (as published) | What it is (high level) | Fix status (as published) | H2 relevance | Tag |
|---|---|---|---|---|---|
| **CVE-2025-2894** (Go1 "CloudSail/Zhexi" tunnel) | Go1 firmware 2022_05_11_e0d0e617 | Undocumented remote-access tunnel that starts when the robot has internet; lets someone with a key reach control, cameras, web UI | Unitree revoked the known token; owner mitigations published | Different product; shows Unitree shipped a vendor remote-access path before | Confirmed for Go1; **H2: extrapolated, low–medium** |
| **CVE-2025-35027** | Go2, G1, H1, B2; "through 1.1.8"/"through 1.4.4" (CVE record) | BLE Wi-Fi-provisioning input handled unsafely → root command execution after Wi-Fi restart; CVSS 3.1 7.3 (AV:A) | Unitree said OTA fixes distributed 2025-09-29; the CNA said on 2025-10-07 they did **not** fix it; no fixed version identified | H2 has Bluetooth 5.2 and Wi-Fi 6; the record says all Unitree models share a common firmware lineage | Confirmed (others); **H2: extrapolated, medium** |
| **CVE-2025-60017** | G1, H1 | Wi-Fi AP-configuration command injection (hostapd restart); 8.2 | Acknowledged; no fixed release identified | Same pattern; H2 AP-mode support **Don't know** | Confirmed (G1/H1); **H2 extrapolated** |
| **CVE-2025-60250 / -60251** | G1, H1 | BLE provisioning shared cryptographic secrets (4.7) / handshake authentication bypass (5.0) | Acknowledged; no fixed release identified | If H2 uses the same provisioning stack | Confirmed (G1/H1); **H2 extrapolated** |
| **CVE-2026-27509 / -27510** | Go2 (fixed in standard firmware V1.1.13; EDU V1.1.11 remained vulnerable per researcher) | Unauthenticated DDS-reachable path to run code as root; second path via app-local database | Fixed on Go2 per the researcher | **Relevant by architecture:** H2 control is DDS without auth on a flat L2 segment ([U] examples); the H2's actual services differ — **Don't know** | Confirmed (Go2); **H2 extrapolated, medium** |
| **CVE-2026-76639 / -76640** ("UniBLEed") | **G1 EDU** firmware through 1.5.2 (CVSS 4.0: 8.7 / 7.7, VulnCheck CNA) | Chain from BLE/cloud ownership-check weakness to root; DDS–WebRTC bridge/chat-service flaw; reported wormable (researcher claim) | Researcher-reported fixed in 1.5.5.0 (2026-09-01), **not independently verified**; cloud ownership-check fix reported separately | If H2 includes the same BLE/network_manager/chatbot services — **Don't know** | Confirmed (G1 EDU); **H2 extrapolated, low–medium** |
| **CVE-2026-1442** | Unitree UPK firmware-update *format*, through 20260226v1; models not established | Hardcoded cryptographic keys; vendor not notified | None identified | Firmware images may be decryptable by others, so **verify authenticity out-of-band** | Confirmed (format); **H2 unknown** |
| **G1 telemetry** (Alias Robotics, arXiv 2509.14096 / 2509.14139, Sep 2025) | G1 (one unit) | Persistent TLS/MQTT-style sessions to Unitree servers (research observed port **17883**; services `robot_state_service`, `ota_boxed`; reported system-state, audio/visual/spatial/actuator data) | **Unitree disputes** unauthorized collection: says internet access needs user configuration and robots may send serial/health data | If H2 shares the telemetry services — **Don't know** | Reported + disputed; **H2 extrapolated** |
| **Regulatory/supply chain** | Foreign-produced "advanced robotic devices" | FCC Covered List addition (2026-07-28 per [3P] Sidley/IFR); models authorized before that date may continue; Unitree not on the Conditional Approval list as of 2026-10-21 per [3P] | — | **H2 Plus FCC authorization status: Don't know** — matters for import and for adding radios | [3P], verify at fcc.gov |
| **No H2-specific CVE** | — | No published advisory names the H2/H2 Plus/H2-X (ledger 2026-10-13; article 2026-10-26) | — | **Absence ≠ safe.** The H2 is new, the H2 Plus newer | [3P] |

**Reseller-stack exposures on the H2 itself** ([3P] MYBOTSHOP manual, a different layer than Unitree's firmware): web cockpit with default admin credentials and a self-signed TLS cert; manual itself says "change the default password before the robot joins any shared network". **Unitree documents default SSH credentials publicly** ([U] About_H2), so they are known to everyone; **change them before the robot touches any network.**

### 5.2 Hardening plan (every channel stays on for Grobie; third parties and unwanted vendor traffic blocked)

**Topology.** Place an **on-body edge router/firewall** (small Linux box on a 24 V port, or PC2 hardened as one — Q10) between the robot and *all* radios:

- **Segments:** `V10 robot-dds` = 192.168.123.0/24 (PC1–PC4 via port [12]) — **no route to anything else**, no radios, no WAN, no default gateway *advertised* (**Don't know** whether PC2/PC3 set one; remove or null-route). `V20 robot-ops` = 192.168.124.0/24 (port [15]) → edge router only. `V30 uplinks` (Starlink, cellular, Wi-Fi) terminate on the edge router's WAN ports. `V40 maint` = dock/tether/bench VLAN (802.1Q on the dock switch), reached only through the router.
- The H2 has no managed switch we control: if the two ports appear on separate interfaces (per Unitree), **do not bridge them**. **Don't know** if inter-PC traffic crosses internal switches; capture on bench.
- **Wi-Fi:** keep Unitree's Wi-Fi live as **STA to our own SSID only** (WPA3-SAE, PMF required, hidden not relied on, MAC randomization off but MAC allow-list), on VLAN V30; **never AP mode** and no Unitree hotspot. **BLE:** keep the radio, disable Unitree's provisioning/GATT service (**Don't know** how on the H2; look for `btgatt-server`/`network_manager` type services on PC2/PC3 with `systemctl list-units` and `ss -lp`); Grobie's own BLE profile requires LE Secure Connections + app-layer auth.
- **Egress firewall (default deny, per segment).** Skeleton (nftables, edge router); fill endpoints after the observation phase (T3):
```
table inet robot {
  set wan_ifs   { type ifname; elements = { "wan_sl","wan_c1","wan_c2","wan_wifi" } }
  set hubs      { type ipv4_addr; elements = { /* alma1 /32, px1 /32: Don't know yet */ } }
  chain forward { type filter hook forward priority 0; policy drop;
    ct state established,related accept
    iifname "v10" oifname != "v10" counter log prefix "V10-OUT " drop   # DDS segment never leaves
    iifname "v20" oifname @wan_ifs ip daddr @hubs udp dport 51820 accept # WG only (port TBD)
    iifname "v20" oifname @wan_ifs counter log prefix "V20-DENY " drop
  }
  chain input { type filter hook input priority 0; policy drop;
    iifname @wan_ifs udp dport 51820 accept        # only if the robot is ever a WG responder; else drop all WAN input
    iifname "wg*" tcp dport 22 accept               # SSH only through the tunnel
    ct state established,related accept
    iifname "lo" accept
  }
}
```
 - **Allow list** (additions only through change control): WireGuard to hubs; NTP to a chosen pool or the hubs; DNS via our own resolver *inside the tunnel*; Unitree update hosts **only during a maintenance window** (hostnames unknown — learn in T3).
 - **Block/log by default:** anything to Unitree-owned networks outside maintenance (reported G1 patterns: TLS/MQTT on **TCP 17883**, and WebRTC/chat service ports as per [R]); direct xAI/AI API calls from the robot (go via proxy on alma1/px1); all inbound from WAN.

- **Credentials:** on **PC2, PC3, PC4**: change default `unitree` password on first boot; create named admin account(s); **SSH keys only** (`PasswordAuthentication no`, `PermitRootLogin no`), restrict `AllowUsers`/source to WG subnet, add `fail2ban`/`sshguard`. Remove/rotate any shipped keys. Reseller cockpit (`admin`) password changed or service disabled. **PC1: Don't know** any credentials/shell — ask Unitree; do not attempt to bypass.
- **Cloud and app pairing OFF unless needed.** Do not pair the Unitree Explore app ([3P] included in the box). Do not enter Wi-Fi credentials through any Unitree provisioning flow; configure Wi-Fi from a wired session. Don't log in to Unitree accounts. **Don't know** whether H2 requires cloud activation or periodic check-in; bench-test T1/T3 offline.
- **Firmware update policy:** (1) *No auto-update.* (2) Version-pin PC1/PC2/PC3 and record hashes (`dpkg -l`, image checksums). (3) Subscribe to advisories: Unitree GitHub, the humanoid-advisory ledger, NVD queries for "Unitree" **(manual weekly check)**. (4) Stage on a bench robot/gantry; verify the update source **out-of-band** (see CVE-2026-1442: do not trust the image's own signature alone); (5) full disk image backup of PC2/PC3 before every change; (6) rollback plan; (7) **emergency patch within 72 h** if an advisory matches a service we run; (8) PC1 updates only through Unitree's documented process (**Don't know** the offline procedure: ask).
- **Logging.** nftables log + `conntrack` events → journald → forwarded over WG to **alma1** (rsyslog/Loki) and archived; DNS query log at the resolver; per-channel health metrics (RTT, loss, RSRP/SINR, Starlink obstruction, Wi-Fi RSSI/noise, LoRa RSSI) to Prometheus; **SSH/auth.log, `sudo` log, `auditd`** on PC2/PC3/PC4; AIDE/`debsums` file-integrity; periodic **ring-buffer packet capture** on V10 (baseline of DDS traffic: any new publisher/peer is an alert); **USBGuard** on USB hosts; NTP-disciplined time. Retain ≥90 days off-robot. Any local datastore on the robot: files/Postgres only — **not SQLite**.
- **AI-specific controls (Grobie as a command source):** the on-body L1 governor enforces velocity/torque/geofence/lease regardless of what Grobie sends; treat all perception text (speech, signs, QR) as untrusted input to the brain (prompt-injection) and gate actuation through allow-listed intents; keep an immutable audit log of every intent; require owner-signed policy changes.

### 5.3 Bench tests before first walking (no exploit work; observation only)

- **T1 Offline boot:** power up with no WAN, no Wi-Fi, no app; confirm FSM states, SDK control, and that nothing fails closed.
- **T2 Service inventory:** `ss -tulpn`, `systemctl list-units`, `ip -d link/route/neigh`, `nft list ruleset`, installed packages and listening ports on PC2/PC3/PC4 (full access: we are the owner) → document; find BLE/Wi-Fi provisioning and cloud agents.
- **T3 Observation egress capture:** robot on an isolated VLAN with log-only egress for ≥72 h incl. a full power cycle and an idle state; list every DNS name/IP/port the robot contacts; then write the allow-list. Verify whether H2 contacts Unitree hosts on ports like 17883 (reported for G1).
- **T4 DDS exposure:** confirm from a *second* host on V20/V30 that nothing on V10 is reachable; confirm DDS multicast does not leak off V10.
- **T5 Failover drill:** pull each uplink; measure switchover time; confirm lease expiry → hold behaviour; confirm e-stop tiers T1–T6 individually.
- **T6 RF:** measure Starlink/cell/Wi-Fi performance on the finished body (coat, frame, glass) with and without the robot moving.

---

## 6. Open questions

**Owner's call**

1. **Ownership/kill-switch conflict:** Build Doc says "no kill switch / no one owns Grobie"; this task says Intense Finance owns the robot and wants a hard e-stop. Which governs, and who may hold the e-stop?
2. **Cloud brain vs local:** may Grobie's live control brain run only through alma1/px1 (and the xAI API), or must a local Thor model be able to run the robot alone (A1/A2 tiers)?
3. **E-stop policy per situation:** when does the system lower (T2) vs damp (T3) vs cut power (T4/T5)? Who can trigger each?
4. **Offline autonomy envelope (A2/A3):** geofence, time limit, whether walking is allowed with no links.
5. **Docked priority:** if a wired fibre/Ethernet uplink exists, does it outrank Starlink despite "Starlink primary"?
6. **Countries/sites:** which regions will it operate in? (drives Starlink map authorization, in-motion rules, local carrier eSIMs, radio certification).
7. **Plan tier:** Roam Unlimited (home + 30-day roam) vs Global Priority (in-motion, ocean, priority, public IP) — and data allowance.
8. **Second satellite provider and third rendezvous server** (different provider/jurisdiction)?
9. **Edge router:** dedicated on-body box vs hardened PC2.
10. **Third-party mounting budget:** accept Mini on the body (with CoM/RF trade-offs) or only a Performance Kit on a cart/vehicle?
11. **Accept Doodle Labs-type mesh** if a civil ISM-band variant is available? (Government bands M1–M6, 1.6–2.5 GHz, are not for general civil use.)
12. **Starlink account/ID registration:** who is the registered account holder and Travel Registration identity?

**Only a hands-on unit (or Unitree) can answer**

13. Is "Remote Emergency Stop" on the H2 Plus a radio or hardware loop; what does it cut; latency? Can the battery be interrupted externally?
14. Handheld remote: band, protocol, range, encryption, pairing, failure behaviour.
15. Which PC owns Wi-Fi 6 and Bluetooth 5.2; chipsets; AP/STA modes; antennas; bands.
16. Which of the 4 GbE are external; whether PC2 forwards between .123/.124; default gateways; DNS.
17. Does the H2 Plus include a BLE provisioning service, a cloud agent, MQTT/WebRTC clients (CVE patterns above)? Is OTA mandatory/cloud-triggered? Can OTA be disabled? Offline update procedure.
18. PC1 access: is any owner/root route offered, or only DDS services? Unitree's written position.
19. SDK: H2 Plus hand topics/indexing; `lowstate` rate; command→torque latency; whether `LocoClient` works with no internet/app.
20. CAN: Classic or FD, bitrate; RS-485 baud/protocol.
21. Jetson Thor OS/JetPack version and kernel support for USB Wi-Fi 7/modems; thermals under 130 W with Grobie-lite running.
22. Does the Mini on the torso see enough sky; RF transparency of the ASA coat/glass; effect on balance; does Starlink treat a walking robot as "in motion"/Mini as supported? (Starlink support).
23. FCC authorization status for H2 Plus; certification impact of adding transmitters; export/ToS terms for robots on Starlink/cellular.
24. Real throughput/latency per channel (Starlink Mini/Performance, both carriers, Wi-Fi, mesh, LoRa) at the sites you care about.
25. alma1/px1: public IPs, WG ports/subnets, OS, existing hubs, DB/logging stack, out-of-band access.

---

## 7. Recommended kit (rate and signal first; cost and weight are notes only)

| Item | Spec | Why it is top rate / best signal | Cost / weight note | Source |
|---|---|---|---|---|
| **Starlink Performance Kit** (base: cart/vehicle/roof) | 400+ Mbps; 140° FoV; IP69K; in-motion/vibration rated; 75–100 W; AC/DC; 25 m cable; Advanced PSU 12–56 VDC | Highest-rate Starlink, widest FoV (most satellites), built for in-motion; works with 3rd-party routers | 5.2 kg dish + 2.1 kg PSU; price **Don't know** (old Flat HP was $2,500) | [V] starlink.com/public-files/specification_sheet_performance.pdf |
| **Starlink Mini** (on body) | 1.10 kg; 25–40 W; 12–48 V DC; 110° FoV; Wi-Fi 5; IP67 | Only Starlink that fits a biped; real tests 112–126 Mbps / ≈20 ms | 1.53 kg with cable; runtime −7…−11 % [D] | [V] starlink.com/public-files/specification_sheet_mini.pdf; [3P] HighSpeedInternet.com |
| **Starlink plan — Global Priority** (base) | Priority data, in-motion, ocean, worldwide where authorized, public IP | Best signal quality under congestion; fleet dashboard | $250–$2,150/mo; ≈1 Mbps after allowance | [3P] starlinkinsider.com/starlink-maritime (2026-10-22); [V] Service Plans PDF (older names) |
| **Starlink plan — Roam Unlimited** (Mini) | "300+ Mbps"; 160+ countries; 30 days abroad | Highest-rate Roam | $175/mo (US) | [V] starlink.com/service-plans, /pr/roam |
| **2 × Quectel RM520N-GL** (two carriers) | SA 2.4 G/0.9 G, NSA 3.4 G/0.55 G; 4×4 MIMO on 15 NR bands; 28 NR bands; FCC/PTCRB | Highest-rate certified Sub-6 5G module with the widest band set; two carriers = best signal at any site | ≈8.7 g each; power **Don't know** | [V] quectel.com RM520N spec V1.4 |
| **4× 5G/LTE MIMO antennas per modem**, external | 4×4 MIMO needs 4 antennas | Needed to realize the 4×4 rates | weight/cost minor | [V] Quectel hardware design V1.3 |
| **Wi-Fi 7 AP at sites** | 6 GHz, 320 MHz, 4096-QAM, MLO | Highest Wi-Fi ceiling (46 Gbps PHY max); H2 radio is Wi-Fi 6 so real rate is client-bound | AP choice open | [Wi-Fi Alliance] wi-fi.org Wi-Fi CERTIFIED 7 overview |
| **External Wi-Fi 7 USB client** (optional) | USB 3.0 host, 5 Gbps | Lifts the robot past its Wi-Fi 6 radio *if drivers exist* | **Don't know** compatibility | [U] About_H2 (USB ports) |
| **1000BASE-T tether/dock** | 1 Gbps, <1 ms | Highest real-world, most reliable link | cable snag risk | [U] About_H2 |
| **Doodle Labs Mesh Rider** (Mini/Nano²) | Up to 80 Mbps; 1.5–10 ms C2 channel; 34–41 g; 5 W avg | Highest-rate small mesh with latency guarantees | **Civil-legal band variant availability: Don't know**; shipping Nano² bands M1–M6 are government/licensed | [V] doodlelabs.com/products/radios, /capabilities/high-throughput |
| **Meshtastic LoRa node (SX126x)** ×2 (robot, handheld) | ShortTurbo 21.88 kbps; 902–928 MHz +30 dBm ERP (NA) | Highest-rate LoRa preset for heartbeat/telemetry; best-range preset LongFast 1.07 kbps | grams; secondary link, not safety-rated | [V] meshtastic.org/docs/overview/radio-settings |
| **WireGuard, per-WAN, two hubs** | UDP, ChaCha20-Poly1305, PSK | Lowest-overhead modern tunnel; roams across WANs | free | [R] wireguard.com |
| **Edge router/firewall** (on body, 24 V) | ≥2 × 1 GbE, nftables, WG | Single chokepoint for every channel | hardware **open** | design (§5.2) |
| **Hard-wired e-stop contactor + safety-rated wireless e-stop** | per ISO 13850/13849 | Only layer independent of every computer/link | **Don't know** battery interface; ask Unitree | [U] H2plus ("Remote Emergency Stop"); [3P] MYBOTSHOP manual |

---

## 8. Sources (all read 2026-12-07 unless stated)

**Unitree [U]:** unitree.com/H2plus · support.unitree.com/home/en/H2_developer/About_H2 (Last updated 2026-09-03) · …/quick_development (2026-05-29) · shop.unitree.com/products/unitree-h2-plus · github.com/unitreerobotics/unitree_sdk2 (README; `example/h2/*`) · …/unitree_sdk2_python · …/unitree_ros2 (README; `example/src/src/h2`).
**Existing Grobie docs:** `/workspace/grobie/h2-research/H2-DOSSIER.md`; `/workspace/grobie/h2-research/raw/H2_User_Manual.txt` (MYBOTSHOP); `/workspace/grobie/build-doc/GROBIE-BUILD-DOC.md`; `…/review-pack-maj-20261206/29-DECISIONS-…`.
**Resellers/3P:** toborlife.ai/unitree-h2-plus-ultimate; docs.mybotshop.de/downloads/H2_User_Manual.pdf; docs.quadruped.de (H2 SDK); highspeedinternet.com Starlink Mini review (2026-02-03); satelliteinternet.com Starlink Standard vs Mini (2026-10-06); roamingdish.com/countries (2026-10-23); roamwithstarlink.com/roam-availability-by-country (2026-12-06); starlinkinsider.com/starlink-maritime (2026-10-22); humanoidversus.com/security (2026-10-13); humanoidthreats.com H2-X article (2026-10-26); sidley.com (FCC Covered List, 2026-08); roboticscenter.ai/robotcentral.store (FCC/Unitree).
**Starlink [V]:** starlink.com/public-files/specification_sheet_{mini,performance,flat_high_performance}.pdf; starlink.com/service-plans; starlink.com/pr/roam; api.starlink.com/public-files/Starlink Service Plans.pdf; starlink.com/legal/documents/DOC-1728-44881-79 (Service Plan Descriptions); starlink.com/business/mobility; starlink.com/map (not fetchable here).
**Other vendors [V]:** Quectel RM520N Series spec V1.4 and Hardware Design V1.3; doodlelabs.com/products/radios/nano, /capabilities/high-throughput, /specifications/oem.csv; meshtastic.org/docs/overview/radio-settings and /configuration/radio/lora; wi-fi.org Wi-Fi CERTIFIED 7; wireguard.com.
**Advisories [R]:** CVE-2025-35027 (cve.org; github.com/advisories/GHSA-27p8-m7h9-xchc); CVE-2025-2894 (cve.org; GHSA-23CV-W96C-877F); CVE-2025-60017/-60250/-60251; CVE-2026-1442; CVE-2026-27509/-27510 (boschko.ca/unitree-go2-rce); CVE-2026-76639/-76640 (boschko.ca/g1-ble-rce, 2026-08-27); Alias Robotics arXiv:2509.14096 and 2509.14139; humanoidversus ledger.
**Law [V]:** fcc.gov/general/jammer-enforcement (Updated Sept 2026); fcc.gov/enforcement/areas/jammers; 47 U.S.C. § 333 (uscode.house.gov).

*Not done (by rule):* no one was contacted (Unitree, Starlink, Toborlife, carriers); nothing bought, published or uploaded; no servers probed; no exploit steps included.
