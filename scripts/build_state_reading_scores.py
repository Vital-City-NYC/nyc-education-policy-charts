#!/usr/bin/env python3
"""Writes state-reading-scores.html from data/state-reading-scores.json.
Styling copies Flourish chart 30437408 as measured Dec 17 2026 (700px wide: base 14px)."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data" / "state-reading-scores.json").read_text())
YEARS = D["years"]
DATA = {r["grade"]: r["values"] for r in D["rows"]}
assert all(len(v) == len(YEARS) for v in DATA.values())
TOP = 60  # y axis runs 0 to 60%
grid = "".join(f'<i class="vc-ela-grid" style="bottom:{t/TOP*100:.3f}%"><b>{t}%</b></i>' for t in range(0, TOP+1, 10))
panels = ""
for g, vals in DATA.items():
    cols = "".join(
        f'<div class="vc-ela-col"><div class="vc-ela-bar{" vc-ela-hi" if y == 2025 else ""}" style="height:{v/TOP*100:.3f}%">{v:.1f}%</div>'
        f'<div class="vc-ela-yr">{y}</div></div>\n' for y, v in zip(YEARS, vals))
    panels += f'<div class="vc-ela-panel"><div class="vc-ela-grade">{g}</div><div class="vc-ela-plot">{grid}\n{cols}</div></div>\n'
html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{D["title"]}</title>
<link rel="stylesheet" href="https://public.flourish.studio/fonts/444ebd21-cdee-4085-9362-100608afa32c/stylesheet.css">
<style>
body{{margin:0;background:#fff}}
body:not(.embed){{padding:20px}}
body:not(.embed) .vc-ela{{max-width:860px;margin:0 auto}}
.vc-ela{{container-type:inline-size;width:100%;margin:0}}
.vc-ela,.vc-ela *{{box-sizing:border-box;font-family:"Atlas Grotesk","halyard-text",Arial,sans-serif;font-style:normal;letter-spacing:normal}}
.vc-ela-card{{--u:14px;background:#fff;color:#050507;border:1px solid #050507;padding:calc(2*var(--u)) calc(2*var(--u)) calc(1.5*var(--u))}}
.vc-ela .vc-ela-title{{font-family:"Atlas Grotesk Medium","halyard-text",Arial,sans-serif;font-size:calc(1.4*var(--u));font-weight:500;line-height:1.2;margin:0;text-wrap:pretty}}
.vc-ela .vc-ela-dek{{font-size:var(--u);font-weight:400;line-height:1.2;color:#707175;margin:calc(.5*var(--u)) 0 calc(1.5*var(--u));text-wrap:pretty}}
.vc-ela-panels{{display:grid;grid-template-columns:repeat(3,1fr);column-gap:calc(1.7*var(--u));padding-left:calc(2.8*var(--u))}}
.vc-ela-panel{{min-width:0}}
.vc-ela .vc-ela-grade{{font-size:var(--u);font-weight:700;line-height:1.3;margin:0 0 10px}}
.vc-ela-plot{{position:relative;height:calc(19.6*var(--u));margin-bottom:calc(2*var(--u));display:grid;grid-template-columns:repeat(4,1fr)}}
.vc-ela-grid{{position:absolute;left:0;right:0;height:0;border-top:1.5px solid #ddd}}
.vc-ela-grid b{{display:none;position:absolute;right:100%;top:-1.5px;transform:translateY(-50%);padding-right:10px;font-size:calc(.8*var(--u));line-height:1;font-weight:400;color:#707175}}
.vc-ela-grid b::after{{content:"";position:absolute;right:0;top:50%;width:7px;height:0;border-top:1.5px solid #eee}}
.vc-ela-panel:first-child .vc-ela-grid b{{display:block}}
.vc-ela-panel:first-child .vc-ela-plot::before{{content:"";position:absolute;left:-1px;top:0;bottom:0;width:0;border-left:1.5px solid #eee}}
.vc-ela-col{{position:relative;height:100%}}
.vc-ela-bar{{position:absolute;left:10%;right:10%;bottom:0;background:#cdcfde;padding-top:3px;font-size:calc(.8*var(--u));line-height:1.1;font-weight:700;display:flex;justify-content:center;white-space:nowrap}}
.vc-ela-bar.vc-ela-hi{{background:#ff7c53}}
.vc-ela-yr{{position:absolute;left:0;right:0;top:100%;padding-top:10px;text-align:center;font-size:calc(.8*var(--u));line-height:1.2;font-weight:400;color:#707175}}
.vc-ela-yr::before{{content:"";position:absolute;left:50%;top:1px;width:0;height:7px;border-left:1.5px solid #eee}}
.vc-ela .vc-ela-source{{font-size:calc(.7*var(--u));font-weight:400;line-height:1.25;color:#050507;margin:calc(1.5*var(--u)) 0 0}}
@container (min-width:800px){{.vc-ela-card{{--u:16px}}}}
@container (max-width:559px){{
.vc-ela-card{{--u:14px;padding:20px 20px 15px}}
.vc-ela-panels{{grid-template-columns:1fr;row-gap:12px}}
.vc-ela-plot{{height:170px}}
.vc-ela-bar{{font-size:13px}}
.vc-ela-yr,.vc-ela-grid b{{font-size:12px}}
.vc-ela .vc-ela-source{{font-size:11px}}
.vc-ela-panel .vc-ela-grid b{{display:block}}
.vc-ela-panel .vc-ela-plot::before{{content:"";position:absolute;left:-1px;top:0;bottom:0;width:0;border-left:1.5px solid #eee}}
.vc-ela-panel .vc-ela-grid:nth-of-type(even){{display:none}}
}}
</style>
</head>
<body>
<script>if (new URLSearchParams(location.search).get("embed") === "1") document.body.classList.add("embed");</script>
<div class="vc-ela"><div class="vc-ela-card">
<div class="vc-ela-title">{D["title"]}</div>
<div class="vc-ela-dek">{D["subtitle"]}</div>
<div class="vc-ela-panels">
{panels}</div>
<div class="vc-ela-source">Source: {D["source"]}</div>
</div></div>
<script>
(function () {{
  if (window.parent === window) return;
  function postHeight() {{
    var el = document.querySelector('.vc-ela');
    if (!el || innerWidth < 50) return;
    var h = Math.ceil(el.getBoundingClientRect().height);
    if (h > 0) parent.postMessage({{ type: 'vc-embed-height', id: 'state-reading-scores', height: h }}, '*');
  }}
  addEventListener('load', postHeight);
  addEventListener('resize', postHeight);
  var n = 0, t = setInterval(function () {{ postHeight(); if (++n > 20) clearInterval(t); }}, 300);
}})();
</script>
</body>
</html>
'''
(ROOT / "state-reading-scores.html").write_text(html)
print("wrote state-reading-scores.html")
