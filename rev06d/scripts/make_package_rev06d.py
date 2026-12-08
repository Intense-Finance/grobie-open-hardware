# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 INTENSE FINANCE, LLC.
# This program is free software under the GNU General Public License v3.0 (LICENSES/GPL-3.0.txt).
# (The older dual-licence note below is kept unchanged; for this repository the code is GPL-3.0-only.)
# SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later (Intense Finance). Builds the Rev 06d package PDF.
# Pages 1-7 are copied byte-for-byte content from the Rev 06c package (read only); 8 = BOM Rev F, 9 = REG Rev E, 10-13 = GRO-MS-101..104 Rev A (option study).
from pypdf import PdfReader, PdfWriter, Transformation, PageObject
S = "/workspace/grobie/cad/rev06-shop/"; R = S + "rev06d/drawings/"; A3 = (1190.55, 841.89)
src = PdfReader(S + "drawings/Admiral-Sir-Grobie-Machine-Shop-Package-rev06c.pdf"); w = PdfWriter()
for i in range(7): w.add_page(src.pages[i])
for f in ["GRO-MS-BOM-revF-bill-of-materials", "GRO-MS-REG-revE-shop-release-register", "GRO-MS-101-revA-SHL-012-yoke-cowl-OPTIONS", "GRO-MS-102-revA-SHL-003-coat-panel-split-OPTIONS",
          "GRO-MS-103-revA-clamp-bands-sleeves-trousers-OPTIONS", "GRO-MS-104-revA-CORE-001-core-panel-DEFERRED-space-claim"]:
    p = PdfReader(R + f + ".pdf").pages[0]; pw, ph = float(p.mediabox.width), float(p.mediabox.height); s = min(A3[0] / pw, A3[1] / ph)
    q = w.add_page(p)
    if abs(s - 1) > 1e-3: q.scale_by(s)       # prepends a cm operator and scales the boxes
w.add_metadata({"/Title": "Admiral Sir Grobie - Machine-Shop Package Rev 06d (option study pages 10-13; release = Rev 06c pages 1-7 unchanged)", "/Author": "Intense Finance",
                "/Subject": "SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later"})
out = R + "Admiral-Sir-Grobie-Machine-Shop-Package-rev06d.pdf"; w.write(out); print("ok", len(PdfReader(out).pages))
