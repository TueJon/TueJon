"""Type as harbour material. The fitting functions come from variant A: one variable face (Anybody, OFL), width and weight are axes."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from outline import outline
ANY = os.path.join(HERE, "fonts", "anybody.ttf")
def n(v): return f"{v:.1f}".rstrip("0").rstrip(".") if v % 1 else str(int(v))
def nn(v): return f"{v:.2f}".rstrip("0").rstrip(".")
TOK = re.compile(r'([MLQCZ])([^MLQCZ]*)')
def parse(d): return [(c, [float(x) for x in a.split()]) for c, a in TOK.findall(d)]
def emit(cmds, prec=1):
    f = n if prec == 1 else (nn if prec == 2 else lambda v: str(round(v)))
    return ''.join(c + ' '.join(f(x) for x in a) for c, a in cmds)
def bbox(cmds):
    xs = [v for _, a in cmds for v in a[0::2]]; ys = [v for _, a in cmds for v in a[1::2]]
    return min(xs), min(ys), max(xs), max(ys)
def affine(cmds, sx, sy, tx, ty):
    return [(c, [v * sx + tx if i % 2 == 0 else v * sy + ty for i, v in enumerate(a)]) for c, a in cmds]

def text(s, size, x=0, y=0, wdth=100, wght=500, anchor='start', track=0, prec=1):
    """Path data for a line of text with its baseline at x, y. Returns (d, width)."""
    r = outline(ANY, size, s, track=track, axes=dict(wdth=wdth, wght=wght), anchor=anchor)
    return emit(affine(parse(r['d']), 1, 1, x, y), prec), r['width']

def natural(ch, wdth, wght):
    c = parse(outline(ANY, 1000, ch, axes=dict(wdth=wdth, wght=wght))['d']); return c, bbox(c)

def letter(ch, x, base, w, h, wght=900, ref=None):
    """One glyph drawn into a box: left x, baseline base, ink width w, height h. The width axis does the stretching, so that
    stems stay stems. Only what lies outside the axis is scaled. ref: the letter whose height is h (default: itself)."""
    lo, hi = 50.0, 150.0
    def asp(wd):
        c, b = natural(ch, wd, wght); rb = natural(ref, wd, wght)[1] if ref else b
        return (b[2] - b[0]) / -rb[1]
    t = w / h
    for _ in range(18):
        m = (lo + hi) / 2
        if asp(m) < t: lo = m
        else: hi = m
    wd = (lo + hi) / 2; c, b = natural(ch, wd, wght); rb = natural(ref, wd, wght)[1] if ref else b
    sx = w / (b[2] - b[0]); sy = h / -rb[1]
    return affine(c, sx, sy, x - b[0] * sx, base)

def flatten(cmds, k=8):
    segs = []; cur = st = (0, 0)
    for c, a in cmds:
        if c == 'M': cur = st = (a[0], a[1])
        elif c == 'L': p = (a[0], a[1]); segs.append((cur, p)); cur = p
        elif c == 'Z':
            if cur != st: segs.append((cur, st))
            cur = st
        else:
            pts = [cur] + [(a[i], a[i + 1]) for i in range(0, len(a), 2)]; prev = cur
            for i in range(1, k + 1):
                t = i / k; q = pts
                while len(q) > 1: q = [((1 - t) * u[0] + t * v[0], (1 - t) * u[1] + t * v[1]) for u, v in zip(q, q[1:])]
                segs.append((prev, q[0])); prev = q[0]
            cur = pts[-1]
    return segs

def raster(cmds, x0, y0, cols, rows, u, ss=3):
    """Coverage 0..1 of each u by u cell (nonzero winding)."""
    segs = flatten(cmds); g = [[0.0] * cols for _ in range(rows)]
    for r in range(rows):
        for s in range(ss):
            y = y0 + (r + (s + .5) / ss) * u
            xs = sorted((a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]), 1 if b[1] > a[1] else -1)
                        for a, b in segs if (a[1] <= y) != (b[1] <= y))
            w = 0; i = 0; spans = []
            for x, d in xs:
                if w == 0: start = x
                w += d
                if w == 0: spans.append((start, x))
            for c in range(cols):
                for q in range(ss):
                    x = x0 + (c + (q + .5) / ss) * u
                    if any(p <= x < e for p, e in spans): g[r][c] += 1 / ss / ss
    return g

def squares(g, sizes, thr=.5, pick=None):
    """Fill the covered cells with squares, largest first. sizes in cells. Returns [(col,row,size)]."""
    R, C = len(g), len(g[0]); free = [[g[r][c] >= thr for c in range(C)] for r in range(R)]; out = []
    for s in sizes:
        for r in range(R - s + 1):
            for c in range(C - s + 1):
                if pick and s > 1 and not pick(c, r, s): continue
                if all(free[r + i][c + j] for i in range(s) for j in range(s)):
                    out.append((c, r, s))
                    for i in range(s):
                        for j in range(s): free[r + i][c + j] = False
    return out

def word(s, x, base, w, h, wght=900, track=0.0):
    """A word drawn into a box: ink width w, height h over the baseline. Returns path commands."""
    lo, hi = 50.0, 150.0
    def at(wd):
        c = parse(outline(ANY, 1000, s, track=track, axes=dict(wdth=wd, wght=wght))['d']); return c, bbox(c)
    top = lambda b: -b[1]
    for _ in range(16):
        m = (lo + hi) / 2; b = at(m)[1]
        if (b[2] - b[0]) / top(b) < w / h: lo = m
        else: hi = m
    c, b = at((lo + hi) / 2); sx = w / (b[2] - b[0]); sy = h / top(b)
    return affine(c, sx, sy, x - b[0] * sx, base)

def contours(cmds):
    out = []; cur = []
    for q in cmds:
        cur.append(q)
        if q[0] == 'Z': out.append(cur); cur = []
    return out


def settle(g, k=2):
    """Straight stems get straight edges: a half covered block of k by k cells between equal neighbours is rounded to full or empty."""
    R, C = len(g) // k, len(g[0]) // k
    cov = [[sum(g[r * k + i][c * k + j] for i in range(k) for j in range(k)) / k / k for c in range(C)] for r in range(R)]
    out = [row[:] for row in g]; at = lambda r, c: cov[r][c] if 0 <= r < R and 0 <= c < C else 0
    for r in range(R):
        for c in range(C):
            v = cov[r][c]
            if v >= .8 or v <= .12: z = round(v)
            elif min(abs(v - at(r - 1, c)), abs(v - at(r + 1, c)), abs(v - at(r, c - 1)), abs(v - at(r, c + 1))) < .05: z = 1 if v >= .42 else 0
            else: continue
            for i in range(k):
                for j in range(k): out[r * k + i][c * k + j] = z
    return out

def sweep(cmds, h, D):
    """Shadow of upright walls: the outline, moved, and everything in between, all wound the same way."""
    segs = flatten(cmds, 5); area = lambda c: sum(a[0]*b[1]-b[0]*a[1] for a, b in flatten(c, 4)); out = []
    big = max(contours(cmds), key=lambda c: abs(area(c))); sg = 1 if area(big) > 0 else -1; dx, dy = D[0]*h, D[1]*h
    for a, b in segs:
        q = [a, b, (b[0]+dx, b[1]+dy), (a[0]+dx, a[1]+dy)]; ar = sum(p[0]*r[1]-r[0]*p[1] for p, r in zip(q, q[1:]+q[:1]))
        if abs(ar) < .5: continue
        if ar*sg < 0: q = q[::-1]
        out.append("M" + "L".join(f"{n(x)} {n(y)}" for x, y in q) + "Z")
    return emit(cmds) + emit(affine(cmds, 1, 1, dx, dy)) + "".join(out)

SHAPES = [(6, 2), (2, 6), (5, 2), (2, 5), (4, 2), (2, 4), (3, 2), (2, 3), (2, 2), (3, 1), (1, 3), (2, 1), (1, 2), (1, 1)]
def stow(g, rnd, lying=.55, thr=.5):
    """Load covered cells with containers, big ones first. Returns [(col, row, w, h)]."""
    R, C = len(g), len(g[0]); free = [[g[r][c] >= thr for c in range(C)] for r in range(R)]; out = []
    fit = lambda r, c, w, h: r+h <= R and c+w <= C and all(free[r+i][c+j] for i in range(h) for j in range(w))
    for r in range(R):
        for c in range(C):
            if not free[r][c]: continue
            opts = [s for s in SHAPES if fit(r, c, *s)]; top = max(w*h for w, h in opts)
            best = [s for s in opts if s[0]*s[1] >= top*.62] ; w, h = rnd.choice(best); out.append((c, r, w, h))
            for i in range(h):
                for j in range(w): free[r+i][c+j] = False
    return out
