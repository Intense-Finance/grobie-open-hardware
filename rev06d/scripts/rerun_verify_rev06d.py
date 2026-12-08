# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0.txt).
# (The older dual-licence note below is kept unchanged; for this repository the code is GPL-3.0-only.)
# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Re-runs ../verify_rev06a.py UNCHANGED except its output path,
# so the Rev 06c file work/verify_rev06a.json is not rewritten. Output: rev06d/work/verify_rev06a-rerun-rev06d.json
import os
D = "/workspace/grobie/cad/rev06-shop/"; src = open(D + "verify_rev06a.py").read()
old = 'json.dump(rep, open(D + "work/verify_rev06a.json", "w")'; assert src.count(old) == 1 and src.count('"w")') == 1
src = src.replace(old, 'json.dump(rep, open(D + "rev06d/work/verify_rev06a-rerun-rev06d.json", "w")')
os.chdir(D); exec(compile(src, D + "verify_rev06a.py", "exec"), {"__name__": "__main__", "__file__": D + "verify_rev06a.py"})
