<!-- SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later -->
# Collar clearance: Rev 06 B files superseded (Dec 5, 2026, Rev 06a)

`collar_revB_check.json` and `collar_revB_head_pitch_clearance.json` came from an inline script that was NOT saved, and they used the H2 head link plus a 4 mm skin offset (the "1.9 mm" figure). Audi could not reproduce them (7:50 AM re-check). **Do not use them.**

Replacement: `collar_head_clearance_rev06a.py` (saved; Blender mathutils BVH, exact point-to-triangle, signed by ray parity), run on the smooth head skin mesh itself, pitch x yaw:
- `collar_revB_head_clearance_pitch_yaw_rev06a.json`: pitch -30..+48 step 3, yaw -100..+100 step 10.
- `collar_revB_head_clearance_fine_rev06a.json`: yaw 40..60 step 2.
- Result: 4.8 mm at pitch 0 / yaw 0 (agrees with Audi's 4.8). Contact (negative) for pitch <= -3 and for |yaw| >= ~70 at every pitch.
- Decision: soft limits pitch +1..+48 deg, yaw +-55 deg -> minimum clearance 4.3 mm inside the envelope. Recorded in ENGINEERING-DECISIONS-rev00.md, Amendment B.
