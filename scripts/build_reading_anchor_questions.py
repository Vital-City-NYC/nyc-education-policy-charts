#!/usr/bin/env python3
"""Writes reading-anchor-questions.html: a diagram (no data) after Emily Oster's original.
Drawn twice, wide and narrow, so the type stays readable on phones."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
TITLE = "How N.Y. reading exam anchor questions moved from 2023 to 2025 — and why it may explain the score jump"
BLUE, GREY, INK, MUTED, LIME, PINK = "#217ebe", "#cdcfde", "#050507", "#707175", "#dde44c", "#e7466d"
PASSAGES = ["Passage 1", "Passage 2", "Passage 3", "Passage 4", "Passage 1"]
ENERGY = [1, .74, .48, .2, 1]           # battery fill, read off the original drawing
ANCHORS = {2023: [2], 2025: [0, 1, 4]}  # columns holding the anchor questions
ALT = ("Diagram of a two-day exam with four passages on Day 1 and one on Day 2. A battery over each passage shows "
       "students’ energy or focus (illustrative only) falling from full at Passage 1 to nearly empty at Passage 4, then full again on Day 2. In 2023 the "
       "anchor questions were in Day 1, Passage 3. In 2025 the same questions were in Day 1, Passages 1 and 2, and Day 2, Passage 1.")

BOLD = ' font-weight="700"'

def text(x, y, s, size, fill=INK, anchor="middle", bold=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{BOLD if bold else ""}>{s}</text>'

def battery(cx, cy, level, w, h):
    x, y, p = cx - w/2 - 1, cy - h/2, 3
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
            f'<rect x="{x+w+.8:.1f}" y="{cy-h*.22:.1f}" width="3" height="{h*.44:.1f}" fill="{INK}"/>'
            f'<rect x="{x+p:.1f}" y="{y+p:.1f}" width="{(w-2*p)*level:.1f}" height="{h-2*p}" fill="{PINK if level < .3 else LIME}"/>')

def svg(cls, W, H, x0, cw, gap, split, y, fs, bat, narrow):
    xs = [x0 + i*(cw+gap) for i in range(4)]
    xs.append(xs[3] + cw + split)
    mid = [x + cw/2 for x in xs]
    o = []
    for name, a, b in (("Day 1", xs[0], xs[3]+cw), ("Day 2", xs[4], xs[4]+cw)):
        o.append(text((a+b)/2, y["day"], name, fs["head"], bold=True))
        o.append(f'<path d="M{a+1:.1f} {y["br"]+7}V{y["br"]}H{b-1:.1f}V{y["br"]+7}" fill="none" stroke="{INK}" stroke-width="1.5"/>')
    dx = xs[3] + cw + split/2
    o.append(f'<path d="M{dx:.1f} {y["day"]-10}V{H}" stroke="{MUTED}" stroke-width="1" stroke-dasharray="4 4"/>')
    for i, m in enumerate(mid):
        if narrow:
            a, b = PASSAGES[i].split()
            o += [text(m, y["pas"], a, fs["sm"], MUTED), text(m, y["pas"]+14, b, fs["sm"], MUTED)]
        else:
            o.append(text(m, y["pas"], PASSAGES[i], fs["sm"], MUTED))
        o.append(battery(m, y["bat"], ENERGY[i], *bat))
    label = ["Students’ energy/focus level", "(illustrative only)"]
    for k, line in enumerate(label if narrow else [" ".join(label)]):
        o.append(text(0, y["elab"]+14*k, line, fs["sm"], MUTED, "start"))
    for yr, top in ((2023, y["r1"]), (2025, y["r2"])):
        o.append(text(0, top-7 if narrow else top+y["h"]/2+5, yr, fs["head"], anchor="start", bold=True))
        for i, x in enumerate(xs):
            on = i in ANCHORS[yr]
            o.append(f'<rect x="{x:.1f}" y="{top}" width="{cw:.1f}" height="{y["h"]}" fill="{BLUE if on else GREY}"/>')
            if on:
                o.append(text(mid[i], top+y["h"]/2+4.5, "Anchors", fs["box"], "#fff", bold=True))
    s, e = y["r1"]+y["h"]+5, y["r2"]-6
    for frm, to, off in ((-.15, 0, .1), (-.07, 1, .1), (.15, 4, -.07)):
        x1, x2 = mid[2]+frm*cw, mid[to]+off*cw + (cw*.22 if narrow and to == 0 else 0)
        o.append(f'<path d="M{x1:.1f} {s}L{x2:.1f} {e}" stroke="{BLUE}" stroke-width="2" fill="none" marker-end="url(#{cls}-tip)"/>')
    return (f'<svg class="{cls}" viewBox="0 0 {W} {H}" role="img" aria-label="{ALT}"><defs><marker id="{cls}-tip" viewBox="0 0 10 10" refX="8.5" refY="5" '
            f'markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="{BLUE}" stroke-width="1.8"/></marker></defs>\n'
            + "\n".join(o) + "\n</svg>")

wide = svg("vc-aq-wide", 642, 344, 62, 105, 8, 30, dict(day=12, br=22, pas=49, bat=96, elab=76, r1=124, r2=296, h=48),
           dict(head=14, sm=12.6, box=14), (36, 19), False)
narrow = svg("vc-aq-narrow", 301, 394, 0, 54.6, 4, 16, dict(day=12, br=21, pas=47, bat=114, elab=83, r1=158, r2=344, h=50),
             dict(head=14, sm=12, box=12), (30, 17), True)
html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<link rel="stylesheet" href="https://public.flourish.studio/fonts/444ebd21-cdee-4085-9362-100608afa32c/stylesheet.css">
<style>
*{{box-sizing:border-box}}
body{{margin:0;background:#fff;color:{INK};font-family:"Atlas Grotesk","halyard-text",Arial,sans-serif}}
body:not(.embed){{padding:20px}}
.vc-aq{{border:1px solid {INK};padding:28px 28px 21px;max-width:860px;margin:0 auto}}
body.embed .vc-aq{{max-width:none}}
h1{{font-family:"Atlas Grotesk Medium","halyard-text",Arial,sans-serif;font-size:19.6px;font-weight:500;line-height:1.2;margin:0;text-wrap:pretty}}
.legend{{display:flex;flex-wrap:wrap;gap:6px 24px;font-size:12.6px;line-height:1.3;margin:20px 0 22px}}
.legend span{{display:flex;align-items:center;gap:5px}}
.legend i{{flex:none;width:11px;height:11px}}
svg{{display:block;width:100%;height:auto}}
svg text{{font-family:"Atlas Grotesk","halyard-text",Arial,sans-serif}}
.vc-aq-narrow{{display:none}}
.source{{font-size:9.8px;line-height:1.25;margin:22px 0 0}}
@media (max-width:559px){{
.vc-aq{{padding:20px 20px 15px}}
.vc-aq-wide{{display:none}}
.vc-aq-narrow{{display:block}}
.source{{font-size:11px}}
}}
</style>
</head>
<body>
<script>if (new URLSearchParams(location.search).get("embed") === "1") document.body.classList.add("embed");</script>
<div class="vc-aq">
<h1>{TITLE}</h1>
<div class="legend"><span><i style="background:{BLUE}"></i>Anchor questions (same questions both years)</span><span><i style="background:{GREY}"></i>Other questions</span></div>
{wide}
{narrow}
<p class="source">Source: Emily Oster</p>
</div>
<script>
(function () {{
  if (window.parent === window) return;
  function postHeight() {{
    var el = document.querySelector('.vc-aq');
    if (!el || innerWidth < 50) return;
    var h = Math.ceil(el.getBoundingClientRect().height);
    if (h > 0) parent.postMessage({{ type: 'vc-embed-height', id: 'reading-anchor-questions', height: h }}, '*');
  }}
  addEventListener('load', postHeight);
  addEventListener('resize', postHeight);
  var n = 0, t = setInterval(function () {{ postHeight(); if (++n > 20) clearInterval(t); }}, 300);
}})();
</script>
</body>
</html>
'''
(ROOT / "reading-anchor-questions.html").write_text(html)
print("wrote reading-anchor-questions.html")
