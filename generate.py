#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generates the plektaro brand kit: master SVGs, PNG exports, favicon.ico and the website's head icons.

The mark is a fibre bundle drawn with straight lines only: fourteen fibres run from left to right, cross in a narrow
waist and branch twice towards both edges – the possibilities of a work. An ice-white clamp holds the waist: the
state that counts, signed off. Three steps of blue on near-black; on light grounds darker blues and ink.

The wordmark is set in Oxanium Light (fonts/, SIL OFL 1.1, the variable font instanced at weight 300) and converted to
outlines, so it needs no font where it is shown.

Needs rsvg-convert (Homebrew: librsvg) and fontTools (pip install fonttools). Run from anywhere:
    python3 generate.py
Edit this file, not the exports.
"""
import math
import os
import tomllib

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

from brandkit import export, svg

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "plektaro"
TAGLINE = "Where every work comes together"

with open(os.path.join(HERE, "palette.toml"), "rb") as _f:
    P = tomllib.load(_f)["palette"]  # palette.toml: the one source of the brand's colours

NIGHT = P["night"]        # near-black – backgrounds
PAPER = P["paper"]        # text on dark
ICE = P["ice"]            # the clamp on dark
INK = P["ink"]            # text and the clamp on light
BLUES = (P["blue_deep"], P["blue"], P["blue_ice"])      # fibres on dark: deep, the accent, ice blue
BLUES_LIGHT = (P["navy"], P["blue_deep"], P["blue_soft"])  # fibres on light
ACCENT = P["blue"]        # the one accent, on dark
ACCENT_DARK = P["blue_deep"]  # the accent on light backgrounds
REED = P["reed"]          # muted text
GRID = P["grid"]          # faint grid on dark
MONO = "ui-monospace, 'SF Mono', Menlo, 'DejaVu Sans Mono', Consolas, monospace"

DARK = dict(fibres=BLUES, clamp=ICE, text=PAPER)
LIGHT = dict(fibres=BLUES_LIGHT, clamp=INK, text=INK)

# --- mark (drawn in a 100×100 box) -----------------------------------------------------------------------------------

MARK_BOX = "0 0 100 100"
X0, X1 = 6, 94            # where the fibres end
TWIST = 140               # degrees each fibre turns between its two ends – narrows the waist
SPREAD = 28               # half the height of the fan at the edges
CLAMP_GAP = 5             # how far the clamp's bars stand off the waist


def _y(x, xa, ya, xb, yb):
    return ya + (yb - ya) * (x - xa) / (xb - xa)


def _branch(x, y, x_end, y_end, levels, spread, segs, at=0.3):
    """A fibre from (x, y) towards the edge; it forks `levels` times, each fork `spread` apart (halving)."""
    if levels == 0:
        segs.append(f"M{x:.2f},{y:.2f} L{x_end:.2f},{y_end:.2f}")
        return
    xm = x + (x_end - x) * at
    ym = _y(xm, x, y, x_end, y_end)
    segs.append(f"M{x:.2f},{y:.2f} L{xm:.2f},{ym:.2f}")
    for s in (-1, 1):
        _branch(xm, ym, x_end, y_end + s * spread, levels - 1, spread / 2, segs, at)


def _clamp(bar):
    h = SPREAD * abs(math.cos(math.radians(TWIST) / 2)) + CLAMP_GAP
    return f"M{50 - bar},{50 - h:.2f} H{50 + bar} M{50 - bar},{50 + h:.2f} H{50 + bar} M50,{50 - h:.2f} V{50 + h:.2f}"


def bundle(p=DARK, uid="m", fibres=14, levels=2, stroke=1.0, clamp=3.0, bar=6, inner=(38, 62), spread=9):
    """The mark. A mask keeps the fibres clear of the clamp, so it works on any ground."""
    tones = p["fibres"]
    paths = {c: [] for c in tones}
    for k in range(fibres):
        a = 2 * math.pi * k / fibres
        y_left, y_right = 50 + SPREAD * math.cos(a), 50 + SPREAD * math.cos(a + math.radians(TWIST))
        segs = paths[tones[k % len(tones)]]
        xa, xb = inner
        ya, yb = _y(xa, X0, y_left, X1, y_right), _y(xb, X0, y_left, X1, y_right)
        segs.append(f"M{xa},{ya:.2f} L{xb},{yb:.2f}")
        _branch(xa, ya, X0, y_left, levels, spread, segs)
        _branch(xb, yb, X1, y_right, levels, spread, segs)
    d = _clamp(bar)
    fib = "".join(f'<path d="{" ".join(s)}" stroke="{c}" stroke-width="{stroke}" fill="none" stroke-linecap="square"/>'
                  for c, s in paths.items())
    return (f'<defs><mask id="{uid}-clear"><rect x="-10" y="-10" width="120" height="120" fill="#fff"/>'
            f'<path d="{d}" stroke="#000" stroke-width="{clamp * 2.4:.2f}" fill="none"/></mask></defs>'
            f'<g mask="url(#{uid}-clear)">{fib}</g>'
            f'<path d="{d}" stroke="{p["clamp"]}" stroke-width="{clamp}" fill="none" stroke-linecap="square"/>')


def mark(p=DARK, uid="m"):
    return bundle(p, uid)


def flat_mark(color, uid="m"):
    return bundle(dict(fibres=(color,), clamp=color), uid)


def small_mark(p=DARK, uid="s"):
    """16–48 px: four heavy fibres that fork once, a heavier clamp."""
    return bundle(p, uid, fibres=4, levels=1, stroke=7, clamp=8, bar=11, inner=(32, 68), spread=14)


def placed(body, cx, cy, width, box=100):
    k = width / box
    return f'<g transform="translate({cx} {cy}) scale({k:.4f}) translate({-box / 2} {-box / 2})">{body}</g>'


def icon(rounded=True, small=False):
    r = 160 if rounded else 0
    body = small_mark() if small else mark()
    return svg("0 0 1024 1024", f'<rect width="1024" height="1024" rx="{r}" fill="{NIGHT}"/>'
               + placed(body, 512, 512, 860 if small else 820))


# --- wordmark (Oxanium Light as outlines; baseline at y=80, x-height 44) ---------------------------------------------

FONT = os.path.join(HERE, "fonts", "Oxanium[wght].ttf")
WEIGHT = 300
BASELINE, XH = 80.0, 44.0
_FONT = None


def font():
    global _FONT
    if _FONT is None:
        f = instancer.instantiateVariableFont(TTFont(FONT), {"wght": WEIGHT})
        _FONT = (f.getGlyphSet(), f.getBestCmap(), f["hmtx"], XH / f["OS/2"].sxHeight)
    return _FONT


def wordmark_body(p=DARK):
    """The name as outlines. Returns the body and its bounds (x0, y0, x1, y1)."""
    gs, cmap, hmtx, k = font()
    x, d, bp = 0.0, [], BoundsPen(gs)
    for ch in NAME:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, BASELINE)))
        gs[g].draw(TransformPen(bp, (k, 0, 0, -k, x, BASELINE)))
        d.append(pen.getCommands())
        x += hmtx[g][0] * k
    return f'<path d="{" ".join(d)}" fill="{p["text"]}"/>', bp.bounds


def wordmark(p=DARK):
    body, (x0, y0, x1, y1) = wordmark_body(p)
    pad = 8
    return svg(f"{x0 - pad:.1f} {y0 - pad:.1f} {x1 - x0 + 2 * pad:.1f} {y1 - y0 + 2 * pad:.1f}", body)


def lockup(p=DARK, uid="l"):
    """Mark and name side by side; the mark's waist sits on the middle of the x-height."""
    body, (x0, y0, x1, y1) = wordmark_body(p)
    size, gap = 104, 20
    cy = BASELINE - XH / 2
    left, top = -size / 2 - 2, min(cy - size / 2, y0) - 4
    bottom = max(cy + size / 2, y1) + 4
    shift = size / 2 + gap - x0
    return svg(f"{left:.1f} {top:.1f} {shift + x1 - left + 4:.1f} {bottom - top:.1f}",
               placed(mark(p, uid), 0, cy, size) + f'<g transform="translate({shift:.1f} 0)">{body}</g>')


def social():
    """1280×640: GitHub social preview, link previews."""
    body, (x0, y0, x1, y1) = wordmark_body(DARK)
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="640" stroke="{GRID}"/>' for x in range(0, 1281, 64)) + \
           "".join(f'<line x1="0" y1="{y}" x2="1280" y2="{y}" stroke="{GRID}"/>' for y in range(0, 641, 64))
    k = 1.6
    return svg("0 0 1280 640", f'<rect width="1280" height="640" fill="{NIGHT}"/>{grid}'
               + placed(mark(DARK, "so"), 250, 300, 380) +
               f'<g transform="translate({480 - x0 * k:.1f} {290 - BASELINE * k:.1f}) scale({k})">{body}</g>'
               f'<text x="480" y="400" font-family="{MONO}" font-size="24" fill="{PAPER}">{TAGLINE}</text>'
               f'<text x="480" y="434" font-family="{MONO}" font-size="24" fill="{REED}">branches · merges · signed approvals</text>'
               f'<text x="480" y="490" font-family="{MONO}" font-size="22" fill="{REED}">// free software · a falkOSS project</text>',
               (1280, 640))


def favicon():
    """The small mark, transparent: light fibres and an ice clamp on dark tabs, dark ones on light tabs."""
    css = "".join(f".f{i}{{stroke:{c}}}" for i, c in enumerate(BLUES)) + f".c{{stroke:{ICE}}}"
    css_light = "".join(f".f{i}{{stroke:{c}}}" for i, c in enumerate(BLUES_LIGHT)) + f".c{{stroke:{INK}}}"
    body = small_mark(DARK, "fav")
    for i, c in enumerate(BLUES):
        body = body.replace(f'stroke="{c}"', f'class="f{i}"')
    body = body.replace(f'stroke="{ICE}"', 'class="c"')
    return svg(MARK_BOX, f"<style>{css}@media (prefers-color-scheme: light){{{css_light}}}</style>" + body)


def main():
    kit = {
        "icon": icon(),
        "icon-square": icon(rounded=False),
        "icon-small": icon(small=True),
        "mark-on-dark": svg(MARK_BOX, mark(DARK)),
        "mark-on-light": svg(MARK_BOX, mark(LIGHT)),
        "mark-black": svg(MARK_BOX, flat_mark("#000000")),
        "mark-white": svg(MARK_BOX, flat_mark("#FFFFFF")),
        "wordmark-on-dark": wordmark(DARK),
        "wordmark-on-light": wordmark(LIGHT),
        "lockup-on-dark": lockup(DARK),
        "lockup-on-light": lockup(LIGHT),
        "social": social(),
        "favicon": favicon(),
    }
    export(HERE, NAME, kit, NIGHT)


if __name__ == "__main__":
    main()
