"""Project cover cards for the profile gallery and link previews (1200 x 627, the size LinkedIn and GitHub use).

python tools/cover.py spec.json out.jpg

spec.json: {"label": "EDGE DETECTION · WILDFIRE", "title": "...", "stats": [["84.5% → 76.0%", "caption"], ...],
            "chart": "/abs/path/chart.png", "chips": ["YOLO11s", ...], "repo": "github.com/Ashhar-Hussain/..."}
Rendered with headless Chrome, so the text is set by a real browser.
"""
import html
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image

W, H = 1200, 627

TEMPLATE = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:%(W)dpx;height:%(H)dpx;overflow:hidden;font-family:'Fira Sans',sans-serif;color:#fff;
  background:linear-gradient(135deg,#0b1724 0%%,#0f2440 55%%,#14345f 100%%);position:relative}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(120,160,220,.06) 1px,transparent 1px),
  linear-gradient(90deg,rgba(120,160,220,.06) 1px,transparent 1px);background-size:40px 40px}
.glow{position:absolute;right:-120px;top:-160px;width:620px;height:620px;border-radius:50%%;
  background:radial-gradient(circle,rgba(70,130,220,.22),rgba(70,130,220,0) 70%%)}
.bar{position:absolute;left:0;right:0;top:0;height:6px;background:#ebc36c}
.left{position:absolute;left:56px;top:46px;width:%(LW)dpx}
.label{font-weight:600;font-size:16px;letter-spacing:.6px;color:#ebc36c;text-transform:uppercase}
.title{font-weight:700;font-size:%(TS)dpx;line-height:1.15;margin-top:16px}
.rule{width:52px;height:4px;background:#ebc36c;margin-top:14px;border-radius:2px}
.stat{margin-top:26px}
.big{font-weight:700;font-size:38px;color:#ebc36c;line-height:1.1}
.cap{font-size:17px;color:#dbe8f8;line-height:1.38;margin-top:6px}
.card{position:absolute;right:42px;top:%(CT)dpx;width:%(CW)dpx;height:%(CH)dpx;background:#fff;border-radius:14px;
  box-shadow:0 18px 40px rgba(0,0,0,.45);padding:10px;display:flex;align-items:center;justify-content:center}
.card img{max-width:100%%;max-height:100%%}
.chips{position:absolute;left:56px;bottom:72px;width:%(LW)dpx;display:flex;flex-wrap:wrap;gap:8px}
.chip{font-size:15px;color:#e8f0fb;border:1px solid #3e6ca8;background:rgba(30,62,105,.55);border-radius:14px;
  padding:4px 12px}
.foot{position:absolute;left:56px;bottom:32px;font-size:15px;color:#9fb3cc}
.foot b{color:#fff;margin-right:14px}
</style></head><body><div class="grid"></div><div class="glow"></div><div class="bar"></div>
<div class="left"><div class="label">%(label)s</div><div class="title">%(title)s</div><div class="rule"></div>%(stats)s</div>
<div class="card"><img src="%(chart)s"></div>
<div class="chips">%(chips)s</div>
<div class="foot"><b>Ashhar Hussain</b>%(repo)s</div>
</body></html>"""


def render(spec, out):
    e = html.escape
    chart = spec["chart"]
    cw = 600
    iw, ih = Image.open(chart).size
    ch = min(330, int((cw - 20) * ih / iw) + 20)
    stats = "".join(f'<div class="stat"><div class="big">{e(b)}</div><div class="cap">{e(c)}</div></div>'
                    for b, c in spec["stats"])
    page = TEMPLATE % {"W": W, "H": H, "LW": 470, "TS": spec.get("title_size", 34), "CT": max(150, (H - ch) // 2 - 10),
                       "CW": cw, "CH": ch, "label": e(spec["label"]), "title": e(spec["title"]), "stats": stats,
                       "chart": "file://" + os.path.abspath(chart),
                       "chips": "".join(f'<span class="chip">{e(c)}</span>' for c in spec["chips"]),
                       "repo": e(spec["repo"])}
    with tempfile.TemporaryDirectory() as d:
        page_path = os.path.join(d, "cover.html")
        open(page_path, "w").write(page)
        png = os.path.join(d, "cover.png")
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", f"--window-size={W},{H}", f"--screenshot={png}",
                        "file://" + page_path], check=True, capture_output=True, timeout=120)
        Image.open(png).convert("RGB").crop((0, 0, W, H)).save(out, quality=90)


if __name__ == "__main__":
    render(json.load(open(sys.argv[1])), sys.argv[2])
    print("saved", sys.argv[2])
