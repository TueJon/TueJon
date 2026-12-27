#!/usr/bin/env python3
"""Text to SVG path, with kerning. outline.py FONT SIZE "Text" [--track EM] [--axes wght=900,wdth=75] [--anchor start|middle|end]
Prints JSON: d (path data, baseline at y=0, x from 0), width, ascent, descent. Import: outline(font, size, text, ...)."""
import argparse, json, io
import uharfbuzz as hb
from fontTools.ttLib import TTFont
_cache = {}
def _load(path):
    if path not in _cache:
        f = TTFont(path)
        if f.flavor: f.flavor = None
        b = io.BytesIO(); f.save(b); _cache[path] = hb.Face(b.getvalue())
    return _cache[path]
def outline(path, size, text, track=0.0, axes=None, anchor="start", features=None):
    face = _load(path); font = hb.Font(face)
    if axes: font.set_variations({k: float(v) for k, v in axes.items()})
    s = size / face.upem
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties(); hb.shape(font, buf, features or {})
    n = len(buf.glyph_infos)
    width = sum(p.x_advance for p in buf.glyph_positions) * s + track * size * max(0, n - 1)
    x = {"start": 0, "middle": -width / 2, "end": -width}[anchor]
    out = []; r = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        if info.codepoint == 0: raise SystemExit(f"glyph missing in {path} for text {text!r}")
        ox, oy = x + pos.x_offset * s, -pos.y_offset * s
        P = lambda a, b: f"{r(ox + a * s)} {r(oy - b * s)}"
        f = hb.DrawFuncs()
        f.set_move_to_func(lambda a, b, c: out.append("M" + P(a, b)))
        f.set_line_to_func(lambda a, b, c: out.append("L" + P(a, b)))
        f.set_quadratic_to_func(lambda a, b, c, d, e: out.append("Q" + P(a, b) + " " + P(c, d)))
        f.set_cubic_to_func(lambda a, b, c, d, e, g, h: out.append("C" + P(a, b) + " " + P(c, d) + " " + P(e, g)))
        f.set_close_path_func(lambda c: out.append("Z"))
        font.draw_glyph(info.codepoint, f)
        x += pos.x_advance * s + track * size
    e = font.get_font_extents("ltr")
    return dict(d="".join(out), width=round(width, 2), ascent=round(e.ascender * s, 2), descent=round(-e.descender * s, 2))
if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("font"); a.add_argument("size", type=float); a.add_argument("text")
    a.add_argument("--track", type=float, default=0); a.add_argument("--axes", default=""); a.add_argument("--anchor", default="start")
    o = a.parse_args(); ax = dict(p.split("=") for p in o.axes.split(",") if p)
    print(json.dumps(outline(o.font, o.size, o.text, o.track, ax, o.anchor)))
