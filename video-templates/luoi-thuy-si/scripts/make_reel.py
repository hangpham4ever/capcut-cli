#!/usr/bin/env python3
"""Lưới Thụy Sĩ (Swiss Grid) reel: reel.json -> reel.html (the animated graphics layer).

The page is 1080x1920. The footage band (y 330..938) is left transparent; compose.sh puts the
video under it. window.seek(t) sets every style for time t, so render.js can grab exact frames.

usage: make_reel.py reel.json out.html --fonts <dir holding fontsource-inter-tight-*>
"""
import argparse, json, pathlib, html as H

INK, RED, MUTE, PAGE = "#111111", "#E2231A", "#77766F", "#EAE9E5"
BAND_T, BAND_H = 330, 608

# ---------------- icons (viewBox 240, ink stroke 12, one red part) ----------------
# classes the idle animation uses: .w1 .w2 .w3 (pulse), .z1 .z2 (float up), .draw (draws itself)
ICONS = {
 "sound": f'<path d="M30 95h40l50-40v130l-50-40H30z" fill="{INK}"/><path class="w1" d="M150 90q20 30 0 60" stroke="{RED}"/><path class="w2" d="M172 70q38 50 0 100" stroke="{RED}"/><path class="w3" d="M194 50q56 70 0 140" stroke="{RED}"/>',
 "bolt": f'<path d="M130 20L60 135h55l-15 85 80-125h-58z" fill="{RED}" stroke="{RED}"/>',
 "headphones": f'<path d="M40 150v-30a80 80 0 0 1 160 0v30"/><rect x="30" y="140" width="45" height="70" rx="14" fill="{INK}"/><rect x="165" y="140" width="45" height="70" rx="14" fill="{INK}"/><path class="w1" d="M100 175h40" stroke="{RED}"/>',
 "moon": f'<path d="M150 40a85 85 0 1 0 50 140a70 70 0 0 1-50-140z" fill="{INK}"/><text class="z1" x="150" y="80" font-family="Inter Tight" font-weight="900" font-size="56" fill="{RED}" stroke="none">z</text><text class="z2" x="190" y="40" font-family="Inter Tight" font-weight="900" font-size="40" fill="{RED}" stroke="none">z</text>',
 "shield": f'<path d="M120 20l85 30v60c0 60-40 95-85 112C75 205 35 170 35 110V50z"/><path class="draw" pathLength="1" d="M80 85l80 80" stroke="{RED}" stroke-width="16"/><path class="draw" pathLength="1" d="M160 85l-80 80" stroke="{RED}" stroke-width="16"/>',
 "lotus": f'<path d="M120 60c25 30 25 80 0 110c-25-30-25-80 0-110z" fill="{RED}" stroke="{RED}"/><path d="M120 170c-30-5-70-30-80-75c40 0 70 25 80 75zM120 170c30-5 70-30 80-75c-40 0-70 25-80 75z"/><path d="M40 200h160"/>',
 "master": f'<circle cx="120" cy="70" r="40" fill="{INK}"/><path d="M45 215c0-55 35-90 75-90s75 35 75 90" fill="{INK}"/>',
 "phone": f'<rect x="65" y="20" width="110" height="200" rx="22"/><path d="M105 195h30"/><path class="w1" d="M95 95q12 15 0 30" stroke="{RED}"/><path class="w2" d="M115 80q25 30 0 60" stroke="{RED}"/>',
 "ear": '<path d="M80 200c20 10 45 0 50-30c5-30 50-40 50-90a60 60 0 0 0-120 0"/><path d="M95 85a25 25 0 0 1 50 0c0 20-25 25-25 45"/>',
 "ghost": f'<path d="M60 210V110a60 60 0 0 1 120 0v100l-20-18-20 18-20-18-20 18-20-18z"/><circle cx="98" cy="110" r="8" fill="{INK}"/><circle cx="142" cy="110" r="8" fill="{INK}"/>',
 "unease": '<path d="M20 120q25-60 50 0t50 0t50 0t50 0"/>',
 "home": '<path d="M30 115L120 40l90 75"/><path d="M55 100v105h130V100"/><path d="M105 205v-55h30v55"/>',
 "heartbreak": f'<path d="M120 205C40 150 20 110 40 75c18-30 60-30 80 5c20-35 62-35 80-5c20 35 0 75-80 130z"/><path d="M120 80l-15 40 25 15-15 40" stroke="{RED}"/>',
 "heart": f'<path d="M120 205C40 150 20 110 40 75c18-30 60-30 80 5c20-35 62-35 80-5c20 35 0 75-80 130z" fill="{RED}" stroke="{RED}"/>',
 "check": f'<circle cx="120" cy="120" r="95"/><path class="draw" pathLength="1" d="M75 122l32 32 60-68" stroke="{RED}" stroke-width="16"/>',
 "warning": f'<path d="M120 25l100 175H20z"/><path d="M120 90v55" stroke="{RED}" stroke-width="16"/><circle cx="120" cy="172" r="9" fill="{RED}" stroke="{RED}"/>',
 "sun": f'<circle cx="120" cy="120" r="45" fill="{RED}" stroke="{RED}"/><g class="spin"><path d="M120 20v30M120 190v30M20 120h30M190 120h30M49 49l21 21M170 170l21 21M49 191l21-21M170 70l21-21"/></g>',
 "book": f'<path d="M120 60c-30-20-65-25-95-20v150c30-5 65 0 95 20c30-20 65-25 95-20V40c-30-5-65 0-95 20z"/><path d="M120 60v150"/><path d="M50 90h45M50 120h45M145 90h45" stroke="{RED}"/>',
 "people": f'<circle cx="80" cy="80" r="30" fill="{INK}"/><circle cx="165" cy="80" r="30" fill="{INK}"/><path d="M25 200c0-45 25-70 55-70s55 25 55 70M115 200c0-45 20-70 50-70s50 25 50 70"/>',
 "pray": f'<path d="M120 30c-15 30-30 80-30 120l-40 50h70zM120 30c15 30 30 80 30 120l40 50h-70z"/><path class="w1" d="M120 10v-0" stroke="{RED}" stroke-width="20"/>',
 "money": f'<rect x="25" y="65" width="190" height="110" rx="12"/><circle cx="120" cy="120" r="28" stroke="{RED}"/>',
 "clock": f'<circle cx="120" cy="120" r="95"/><g class="spin"><path d="M120 120V60" stroke="{RED}"/></g><path d="M120 120h45"/>',
}
# idle motion per icon (see idle() in the page script)
IDLE = {"sound": "sound", "phone": "sound", "bolt": "bolt", "headphones": "rock", "moon": "moon", "shield": "beat",
        "lotus": "breathe", "master": "bob", "ear": "bob2", "heart": "beat", "sun": "spin", "clock": "spin"}

ARROW = f'<svg width="90" height="60" viewBox="0 0 90 60" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"><path d="M5 30h75M58 8l22 22-22 22"/></svg>'
WAVE_BAD = f'<svg width="300" height="120" viewBox="0 0 300 120" fill="none" stroke="{MUTE}" stroke-width="10" stroke-linecap="round"><path class="draw" pathLength="1" d="M10 60l25-45 25 90 25-80 25 70 25-60 25 85 25-75 25 55 25-40 25 30"/></svg>'
WAVE_OK = f'<svg width="300" height="120" viewBox="0 0 300 120" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round"><path class="draw" pathLength="1" d="M10 60q35-22 70 0t70 0t70 0t70 0"/></svg>'


def svg(name, size):
    if name not in ICONS:
        raise SystemExit(f"unknown icon '{name}'. Known: {', '.join(sorted(ICONS))}")
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 240 240" fill="none" stroke="{INK}" stroke-width="12" '
            f'stroke-linecap="round" stroke-linejoin="round" style="overflow:visible">{ICONS[name]}</svg>')


def icon(name, t, left=72, top=1000, size=240):
    return (f'<div class="a pop ic" data-t="{t}" data-idle="{IDLE.get(name, "")}" '
            f'style="left:{left}px;top:{top}px;transform-origin:50% 50%">{svg(name, size)}</div>')


def words(lines, size, top=990, left=350, lh=.98):
    """lines: [[ [text, t], [text, t, "red"], ...], ...]  one inner list per line."""
    out = []
    for i, line in enumerate(lines):
        if i:
            out.append("<br>")
        for w in line:
            col = RED if len(w) > 2 and w[2] else INK
            out.append(f'<span class="pop w" data-t="{w[1]}" style="color:{col}">{H.escape(w[0])}</span>')
    return (f'<div class="a" style="left:{left}px;right:50px;top:{top}px;font-weight:900;font-size:{size}px;'
            f'line-height:{lh};letter-spacing:-.03em">{"".join(out)}</div>')


def beat_html(b):
    k = b.get("type", "icon_text")
    if k == "icon_text":
        h = icon(b["icon"], b.get("icon_t", b["start"] + 0.15))
        for x in b.get("extra_icons", []):
            h += icon(x["icon"], x["t"], x.get("left", 150), x.get("top", 1270), x.get("size", 130))
        return h + words(b["lines"], b.get("size", 112))
    if k == "list":
        rows = "".join(
            f'<div class="pop row" data-t="{r["t"]}" style="display:flex;align-items:center;gap:36px;height:118px;border-top:2px solid {INK}">'
            f'<div style="width:110px">{svg(r["icon"], 110)}</div><div style="font-weight:800;font-size:64px">{H.escape(r["text"])}</div></div>'
            for r in b["rows"])
        return (f'<div class="a" style="left:72px;right:108px;top:975px"><div class="pop" data-t="{b.get("heading_t", b["start"] + 0.25)}" '
                f'style="font-weight:900;font-size:56px;color:{RED};margin-bottom:14px">{H.escape(b["heading"])}</div>{rows}</div>')
    if k == "flow":
        parts = []
        for i, n in enumerate(b["nodes"]):
            if i:
                parts.append(f'<div class="pop arr" data-t="{b["arrows_t"][i-1]}">{ARROW}</div>')
            parts.append(f'<div class="pop ic" data-t="{n["t"]}" data-idle="{IDLE.get(n["icon"], "")}" style="display:flex;flex-direction:column;align-items:center;gap:14px;width:220px">'
                         f'{svg(n["icon"], 150)}<div style="font-weight:800;font-size:44px">{H.escape(n["label"])}</div></div>')
        h = (f'<div class="a" style="left:72px;right:108px;top:990px;display:flex;align-items:center;justify-content:space-between">{"".join(parts)}</div>'
             f'<div class="a" style="left:72px;right:108px;top:1270px;height:3px;background:{INK}"></div>')
        return h + words(b["lines"], b.get("size", 92), top=1300, left=72, lh=1)
    if k == "before_after":
        bf, af = b["before"], b["after"]
        h = (f'<div class="a" style="left:72px;right:108px;top:985px;display:flex;align-items:flex-start;justify-content:space-between">'
             f'<div class="pop" data-t="{bf["t"]}" data-dur="1.6"><div style="font-weight:800;font-size:44px;color:{MUTE};margin-bottom:10px">{H.escape(bf["label"])}</div>{WAVE_BAD}</div>'
             f'<div class="pop arr" data-t="{b["arrow_t"]}" style="padding-top:70px">{ARROW}</div>'
             f'<div class="pop" data-t="{af["t"]}" data-dur="1.2"><div style="font-weight:800;font-size:44px;color:{RED};margin-bottom:10px">{H.escape(af["label"])}</div>{WAVE_OK}</div></div>')
        h += icon(b.get("icon", "lotus"), b.get("icon_t", b["start"] + 0.4), top=1200, size=200)
        return h + words(b["lines"], b.get("size", 88), top=1190, left=310, lh=1)
    raise SystemExit(f"unknown beat type '{k}'")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("reel"); ap.add_argument("out"); ap.add_argument("--fonts", required=True)
    a = ap.parse_args()
    R = json.load(open(a.reel, encoding="utf-8"))
    fd = next(pathlib.Path(a.fonts).glob("fontsource-inter-tight-*/package"), None)
    if not fd:
        raise SystemExit("fonts missing: run scripts/fonts.sh <dir> first")
    links = "\n".join(f'<link rel="stylesheet" href="file://{fd}/{f}">' for f in ["600.css", "800.css", "900.css"])
    dur = R["duration"]
    beats = R["beats"]
    for i, b in enumerate(beats):
        b.setdefault("end", beats[i + 1]["start"] if i + 1 < len(beats) else dur + 1)
    T = R["title"]
    letters = "".join(f'<span class="L" style="display:inline-block;{"width:.28em" if c == " " else ""}">{"&nbsp;" if c == " " else H.escape(c)}</span>' for c in T["main"])
    segs = "".join(f'<div style="flex:1;height:8px;background:#D3D2CC;position:relative;overflow:hidden"><div class="seg" style="position:absolute;inset:0;width:0;background:{RED}"></div></div>' for _ in beats)
    beat_divs = "".join(f'<div class="beat" data-s="{b["start"]}" data-e="{b["end"]}" data-tag="{H.escape(b["tag"])}">{beat_html(b)}</div>' for b in beats)
    js = (pathlib.Path(__file__).with_name("seek.js").read_text(encoding="utf-8")
          .replace("__DUR__", str(dur)).replace("__FINAL__", str(T.get("final_pop", dur - 2)))
          .replace("__INK__", INK).replace("__RED__", RED))
    page = f"""<!DOCTYPE html><html><head><meta charset="utf-8">{links}
<style>*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:transparent}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:'Inter Tight',sans-serif;color:{INK}}}
.a{{position:absolute}} .w{{display:inline-block;margin-right:.22em;transform-origin:0 85%}}
.pop{{opacity:0}} .beat{{position:absolute;inset:0;display:none}}
</style></head><body>
<div class="a" style="left:0;top:0;width:1080px;height:{BAND_T}px;background:{PAGE}"></div>
<div class="a" style="left:0;top:{BAND_T+BAND_H}px;width:1080px;bottom:0;background:{PAGE}"></div>
<div class="a" style="left:72px;right:108px;top:120px;padding-bottom:16px;font-weight:900;font-size:50px;letter-spacing:-.01em;overflow:hidden"><span id="hd" style="display:inline-block">{H.escape(R["header"])}</span></div>
<div id="rule" class="a" style="left:72px;top:196px;height:3px;width:900px;background:{INK};transform-origin:0 0"></div>
<div class="a" style="left:72px;right:108px;top:212px;display:flex;justify-content:space-between;font-weight:600;font-size:40px">
  <span id="date" style="color:{RED}">{H.escape(R["date"])}</span><span id="tag" style="color:{MUTE};display:inline-block;transform-origin:100% 50%"></span></div>
<div class="a" style="left:72px;right:108px;top:1540px;display:flex;gap:8px">{segs}</div>
{beat_divs}
<div id="title" class="a" style="left:60px;top:{T.get("top", 742)}px;transform-origin:0 100%">
  <div id="kick" style="display:inline-block;background:{INK};color:#fff;font-weight:900;font-size:40px;padding:6px 18px 8px;letter-spacing:.02em">{H.escape(T["kicker"])}</div><br>
  <div id="main" style="display:inline-block;position:relative;overflow:hidden;background:{RED};color:#fff;font-weight:900;font-size:{T.get("size", 112)}px;line-height:1;padding:8px 26px 14px;letter-spacing:-.02em;margin-top:6px;box-shadow:0 14px 30px rgba(0,0,0,.28)">{letters}
    <div id="shine" style="position:absolute;top:0;bottom:0;width:140px;left:-200px;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(255,255,255,.55),rgba(255,255,255,0));transform:skewX(-18deg)"></div></div>
</div>
<script>{js}</script></body></html>"""
    pathlib.Path(a.out).write_text(page, encoding="utf-8")
    print(f"{a.out}: {len(beats)} beats, {dur}s")


if __name__ == "__main__":
    main()
