"""Drawing system of the harbour.
View    straight down, always. Nothing shows a side.
Light   one sun, upper right. Height is told only by the shadow: every shadow is the real projection along D.
Line    none around shapes. Lines are things that are lines (rope, rail, chain).
Angles  0, 90 and the angle of the light (3-4-5). Boats may turn.
Land    is the page itself, filled with GitHub's page colour. Water is one flat colour.
Red     is Jonas and nothing else, and he is round. The shadow tells what the dot is this time. Yellow is agents.
Night   same drawing, other inks: no sun, but lamps, windows and the beam."""
import math, os, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = HERE
sys.path.insert(0, TOOLS)
from outline import outline
D = (-0.8, 0.6); N = (0.6, 0.8)

DAY = dict(name="day", water="#0B9E9B", glint="#58C9C1", deep="#0A8F8E", shadow="#12213F", sw=.42, sl=.19, kerb="#12213F",
  ink="#12213F", ink2="#24406B", white="#FFFFFF", pale="#DDE5EA", red="#F4442A", red2="#C92F1B", yellow="#FFC22B", yellow2="#E39A12",
  peach="#F8B9A2", peach2="#E89680", paint="#12213F", skin="#F2B48F", glass="#12213F", warm="#FFC22B", foam="#FFFFFF", foamo=.75, lamp="#FFFFFF", shade="#0E6870", quay="#FFFFFF", concrete="#E9EDF0", concrete2="#D3DADF")
NIGHT = dict(name="night", water="#14386A", glint="#2C5A94", deep="#102F5B", shadow="#04070E", sw=.5, sl=.6, kerb="#4A6594",
  ink="#0A1730", ink2="#294A7C", white="#B9C9E2", pale="#7F97BC", red="#E8452F", red2="#A62E20", yellow="#D9A133", yellow2="#A87418",
  peach="#9A7F95", peach2="#75607E", paint="#D5E0F1", skin="#C99B86", glass="#0A1730", warm="#FFD25E", foam="#9DB8DC", foamo=.55, lamp="#EAF2FF", shade="#0C1F3D", quay="#D5E0F1", concrete="#1B2740", concrete2="#26365A")

f1 = lambda v: (f"{v:.1f}".rstrip("0").rstrip(".") or "0").replace("-0.", "-.").replace("0.", ".", 1) if abs(v) < 1 else f"{v:.1f}".rstrip("0").rstrip(".")
def f(v):
    s = f1(v); return "0" if s in ("-", "-0", "") else s
def path(pts, close=True):
    out = []; px = py = 0
    for i, (x, y) in enumerate(pts):
        x, y = round(x, 1), round(y, 1)
        if i == 0: out.append(f"M{f(x)} {f(y)}")
        else:
            dx, dy = round(x - px, 1), round(y - py, 1)
            if dx == 0 and dy == 0: continue
            out.append(f"h{f(dx)}" if dy == 0 else f"v{f(dy)}" if dx == 0 else f"l{f(dx)} {f(dy)}")
        px, py = x, y
    return "".join(out) + ("z" if close else "")
def solid(polys):
    """Many shadows as one shape. All turn the same way round, otherwise they cut holes into each other where they overlap."""
    o = []
    for p in polys:
        a = sum(x1*y2 - x2*y1 for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1])); o.append(path(p if a > 0 else p[::-1]))
    return "".join(o)
def convex(p):
    p = sorted(set((round(x, 2), round(y, 2)) for x, y in p))
    if len(p) < 3: return p
    c = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo = []; up = []
    for q in p:
        while len(lo) > 1 and c(lo[-2], lo[-1], q) <= 0: lo.pop()
        lo.append(q)
    for q in reversed(p):
        while len(up) > 1 and c(up[-2], up[-1], q) <= 0: up.pop()
        up.append(q)
    return lo[:-1] + up[:-1]
def cast(poly, h, h0=0):
    """Shadow of a convex prism that reaches from height h0 to h. Heights are measured in shadow length."""
    return convex([(x + D[0]*k, y + D[1]*k) for x, y in poly for k in (h0, h)])
def rect(x, y, w, h): return [(x, y), (x+w, y), (x+w, y+h), (x, y+h)]
def circ(x, y, r, n=22): return [(x + r*math.cos(2*math.pi*i/n), y + r*math.sin(2*math.pi*i/n)) for i in range(n)]
def turn(poly, a, x=0, y=0):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    return [(x + u*c - v*s, y + u*s + v*c) for u, v in poly]
def bar(x1, y1, x2, y2, w):
    l = math.hypot(x2-x1, y2-y1) or 1; nx, ny = -(y2-y1)/l*w/2, (x2-x1)/l*w/2
    return [(x1+nx, y1+ny), (x2+nx, y2+ny), (x2-nx, y2-ny), (x1-nx, y1-ny)]

def P(poly, fill, extra=""): return f'<path d="{path(poly)}" fill="{fill}"{(" " + extra) if extra else ""}/>'
def C(x, y, r, fill, extra=""): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{(" " + extra) if extra else ""}/>'
def R(x, y, w, h, fill, extra=""): return f'<path d="M{f(x)} {f(y)}h{f(w)}v{f(h)}h{f(-w)}z" fill="{fill}"{(" " + extra) if extra else ""}/>'
def L(pts, col, w=1.5, extra=""): return f'<path d="{path(pts, False)}" fill="none" stroke="{col}" stroke-width="{f(w)}"{(" " + extra) if extra else ""}/>'
def ring(x, y, r, col, w=1.5, extra=""): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="none" stroke="{col}" stroke-width="{f(w)}"{(" " + extra) if extra else ""}/>'

def lettering(font, size, text, x, y, fill, track=0, anchor="start", axes=None, extra="", angle=0):
    o = outline(os.path.join(TOOLS, "fonts", font + ".woff2"), size, text, track, axes, anchor)
    r = f" rotate({angle})" if angle else ""
    return f'<path transform="translate({f(x)} {f(y)}){r}" d="{o["d"]}" fill="{fill}"{(" " + extra) if extra else ""}/>', o["width"]

class Thing:
    """A drawing with its own shadow, so that it can stand still or move as one."""
    def __init__(s): s.sh = []; s.o = []; s.under = []
    def shadow(s, poly): s.sh.append(poly); return s
    def add(s, *svg): s.o.extend(svg); return s
    def join(s, t): s.sh += t.sh; s.o += t.o; s.under += t.under; return s

class Scene:
    def __init__(s, t, box, water=None):
        s.t = t; s.box = box; s.night = t["name"] == "night"; s.water = water or []
        s.fx = []; s.pools = []; s.sh = []; s.gsh = []; s.o = []; s.over = []; s.css = []; s.clip = ""; s.raw = ""; s.kerb = 7; s.basin = None; s.defs = []; s.n = 0
    def put(s, th): s.fx += th.under; s.sh += th.sh; s.o += th.o; return s
    def shadow(s, poly): s.sh.append(poly)
    def add(s, *svg): s.o.extend(svg)
    def kf(s, body, prop, base=""):
        s.n += 1; n = f"a{s.n}"; s.css.append(f"@keyframes {n}{{{body}}}.{n}{{{base}animation:{n} {prop}}}"); return n
    def moving(s, th, cls, layer="o", op=None, inner=""):
        d = solid(th.sh)
        sh = f'<path d="{d}" fill="{s.t["shadow"]}" opacity="{op or s.t["sw"]}"/>' if d else ""
        getattr(s, layer).append(f'<g class="{cls}">' + "".join(th.under) + sh + "".join(th.o) + inner + "</g>")
    def shade(s, th):
        """A thing that stands on another thing: its shadow falls on what is drawn already."""
        s.o.append(f'<path d="{solid(th.sh)}" fill="{s.t["shadow"]}" opacity="{s.t["sw"]*.55:.2f}"/>' + "".join(th.o)); return s
    def lamp(s, x, y, r=60, post=True):
        t = s.t
        if s.night:
            s.pools.append(C(x, y, r, "#7FA9E6", 'opacity=".13"') + C(x, y, r*.55, "#7FA9E6", 'opacity=".2"'))
        if post:
            m = lambda a, h: (x + a*N[0] + h*D[0], y + a*N[1] + h*D[1])
            s.sh.append(bar(x, y, *m(0, 56), 2)); s.sh.append([m(-11, 55), m(11, 55), m(11, 57), m(-11, 57)])
            for q in (-1, 1): s.sh.append([m(q*6, 53), m(q*13, 53), m(q*13, 57), m(q*6, 57)])
            s.o.append(L([(x-7*N[0], y-7*N[1]), (x+7*N[0], y+7*N[1])], t["ink"] if not s.night else t["pale"], 1.6) + "".join(C(x+q*7*N[0], y+q*7*N[1], 2.6, t["lamp"], f'stroke="{t["ink"] if not s.night else t["pale"]}" stroke-width="1.4"') for q in (-1, 1)))
    def glints(s, spots, seed=1):
        rnd = random.Random(seed); gs = ["", ""]
        for i, (x, y) in enumerate(spots):
            for k in range(rnd.choice((2, 3, 3))):
                w = rnd.choice((9, 14, 22, 30)); dx = rnd.randint(-12, 12)
                gs[i % 2] += f"M{f(x+dx)} {f(y+k*6)}h{w}"
        a = s.kf("50%{transform:translateX(9px)}", "9s ease-in-out infinite")
        b = s.kf("50%{transform:translateX(-8px)}", "11s ease-in-out infinite")
        for d, c in zip(gs, (a, b)):
            if d: s.fx.append(f'<path class="{c}" d="{d}" stroke="{s.t["glint"]}" stroke-width="2"/>')
    def svg(s, size=1):
        t = s.t; x, y, w, h = s.box; W = "".join(path(p) if isinstance(p, list) else p for p in s.water); o = []
        o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{f(w*size)}" height="{f(h*size)}" viewBox="{f(x)} {f(y)} {f(w)} {f(h)}">')
        o.append("<style>" + "".join(s.css) + "g,path,circle{transform-box:view-box}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>")
        o.append(f'<defs><path id="W" d="{W}"/><clipPath id="w"><use href="#W"/></clipPath><clipPath id="v"><use href="#W" transform="translate(-12 9)"/></clipPath><g id="s"><path d="{solid(s.sh)}"/>{s.raw}</g>{"".join(s.defs)}</defs>')
        # GitHub's page colour, so that nothing gets unreadable when its theme differs from the system's
        o.append(f'<path d="M{f(x)} {f(y)}h{f(w)}v{f(h)}h{f(-w)}z" fill="{"#0d1117" if s.night else "#fff"}"/>')
        if s.clip: o.append(f'<clipPath id="c"><path d="{s.clip}"/></clipPath><g clip-path="url(#c)">')
        o.append("".join(s.pools))
        o.append(f'<use href="#s" fill="{t["shadow"]}" opacity="{t["sl"]}"/>')
        if W: o.append(f'<use href="#W" fill="none" stroke="{t["kerb"]}" stroke-width="{s.kerb}"/><use href="#W" fill="{t["shade"]}"/><g clip-path="url(#w)"><use href="#W" transform="translate(-12 9)" fill="{t["water"]}"/>' + "".join(s.fx) + f'<g clip-path="url(#v)"><use href="#s" fill="{t["shadow"]}" opacity="{t["sw"]}"/></g></g>')
        if s.basin:
            d, (dx, dy), col, w = s.basin
            o.append(f'<defs><path id="B" d="{d}"/><clipPath id="b"><use href="#B"/></clipPath><clipPath id="e"><use href="#B" transform="translate({dx} {dy})"/></clipPath></defs><use href="#B" fill="none" stroke="{col}" stroke-width="{f(w)}"/><use href="#B" fill="{t["shade"]}"/>'
                f'<g clip-path="url(#b)"><use href="#B" transform="translate({dx} {dy})" fill="{t["water"]}"/><g clip-path="url(#e)"><use href="#s" fill="{t["shadow"]}" opacity="{t["sw"]}"/></g></g>')
        o.append("".join(s.o)); o.append("".join(s.over)); o.append("</g></svg>" if s.clip else "</svg>")
        return "".join(o)
