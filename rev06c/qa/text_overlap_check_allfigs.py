# Rev 05-shop variant: checks EVERY figure a script saves (original checks only the first). SPDX-License-Identifier: CC0-1.0 OR GPL-3.0-or-later. QA: runs a sheet script with savefig DISABLED (nothing written to cnc-drafts) and lists overlapping text boxes,
# text running off the sheet, and text hidden under images. Usage: python3 text_overlap_check.py script.py out.json
import sys, json, runpy, itertools, matplotlib
matplotlib.use("Agg")
import matplotlib.figure as mf
from matplotlib.image import AxesImage
res = {"sheets": []}; seen = set()
def check(fig, *a, **k):
    if id(fig) in seen: return
    seen.add(id(fig))
    fig.canvas.draw(); r = fig.canvas.get_renderer(); W, H = fig.canvas.get_width_height()
    texts = [t for t in fig.findobj(matplotlib.text.Text) if t.get_visible() and t.get_text().strip()]
    bb = [(t, t.get_window_extent(r)) for t in texts]
    imgs = [(i, i.get_window_extent(r), i.get_zorder()) for i in fig.findobj(AxesImage)]
    ov = []
    for (t1, b1), (t2, b2) in itertools.combinations(bb, 2):
        if b1.overlaps(b2):
            ix = min(b1.x1, b2.x1) - max(b1.x0, b2.x0); iy = min(b1.y1, b2.y1) - max(b1.y0, b2.y0)
            if ix > 1.5 and iy > 1.5: ov.append([t1.get_text()[:70], t2.get_text()[:70], round(ix, 1), round(iy, 1)])
    off = [t.get_text()[:70] for t, b in bb if b.x0 < 0 or b.y0 < 0 or b.x1 > W or b.y1 > H]
    hid = [t.get_text()[:70] for t, b in bb for i, ib, z in imgs if z > t.get_zorder() and b.overlaps(ib) and (min(b.x1, ib.x1) - max(b.x0, ib.x0)) > 2 and (min(b.y1, ib.y1) - max(b.y0, ib.y0)) > 2]
    res["sheets"].append(dict(n_text=len(bb), overlaps=ov, off_sheet=off, hidden_under_image=hid, first_text=[t.get_text()[:60] for t, b in bb][:3]))
mf.Figure.savefig = check
import matplotlib.pyplot as plt; plt.savefig = lambda *a, **k: check(plt.gcf())
OUT = sys.argv[2]; sys.argv = [sys.argv[1]]
runpy.run_path(sys.argv[0], run_name="__main__")
json.dump(res, open(OUT, "w"), indent=1)
for s in res["sheets"]: print(OUT, "texts", s["n_text"], "overlaps", len(s["overlaps"]), "off", len(s["off_sheet"]), "hidden", len(s["hidden_under_image"]))
