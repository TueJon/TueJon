"""The things in the harbour. Every one is drawn from above and brings its own shadow."""
from lib import *

def person(t, x, y, coat, face=0, pose="stand", k=1.0, hair=None):
    """face: direction the person looks to, in degrees. The shadow is the silhouette."""
    th = Thing(); m = lambda a, h: (x + (a*N[0] + h*D[0])*k, y + (a*N[1] + h*D[1])*k)
    S = lambda *p: th.shadow([m(a, h) for a, h in p])
    S((-3.4, 0), (-.8, 0), (-.6, 15), (-4, 15)); S((3.4, 0), (.8, 0), (.6, 15), (4, 15))
    S((-4, 13), (4, 13), (5, 25), (3, 27.5), (-3, 27.5), (-5, 25))
    S(*[(3.7*math.cos(i*math.pi/6), 32 + 4.2*math.sin(i*math.pi/6)) for i in range(12)])
    if pose == "wave": S((4, 26), (5, 23), (12, 34), (10, 36)); S((-5, 25), (-3.4, 25), (-5, 13), (-6.6, 13))
    elif pose == "talk": S((4, 26), (4.6, 22.6), (10.4, 26), (9.6, 28.4)); S((9.4, 26), (12, 27), (7.6, 32.4), (5.6, 31)); S((-5, 25), (-3.4, 25), (-5, 13), (-6.6, 13))
    elif pose == "point": S((4, 26), (4, 22.8), (15, 25), (15, 27)); S((-5, 25), (-3.4, 25), (-5, 13), (-6.6, 13))
    else: S((-5, 25), (-3.4, 25), (-5.4, 13), (-7, 13)); S((5, 25), (3.4, 25), (5.4, 13), (7, 13))
    body = turn([(3.7*math.cos(i*math.pi/8)-.4, 6.6*math.sin(i*math.pi/8)) for i in range(16)], face, x, y)
    if k != 1: body = [(x+(a-x)*k, y+(b-y)*k) for a, b in body]
    th.add(P(body, coat))
    if pose in ("wave", "point", "talk"):
        a = turn([(0, -1.5), (8.5, -1.3), (8.5, 1.3), (0, 1.5)], face, *turn([(1, 5)], face, x, y)[0]); th.add(P(a, coat))
    th.add(C(x, y, 2.7*k, hair or t["ink"]))
    return th

def hull(L_, W, blunt=.12, n=7, stern=.86):
    """Plan of a hull, bow to +x, centre at 0."""
    side = []; s0 = L_/2 - L_*(.42 - blunt)
    for i in range(n+1):
        q = i/n; a = (1-q)**2; b = 2*q*(1-q); c = q*q
        side.append((a*s0 + b*(L_/2 - L_*.06) + c*L_/2, a*W/2 + b*W*.5*(.86) + c*0))
    top = [(-L_/2, W/2*stern), (-L_/2 + L_*.1, W/2)] + side
    return top + [(x, -y) for x, y in reversed(top[:-1])]

def wake(t, x, y, a, W, l=70):
    """Two thin strips that open behind the boat, and the churned water between them."""
    th = Thing()
    for s in (1, -1):
        th.under.append(P(turn([(12, s*W*.44), (-l*.5, s*(W*.5 + l*.09)), (-l, s*(W*.5 + l*.13)), (-l*.5, s*(W*.5 + l*.09 + 3)), (4, s*W*.54)], a, x, y), t["foam"], f'opacity="{t["foamo"]}"'))
    for i in range(3):
        u = -7 - i*l*.2; w = W*(.24 - i*.06)
        th.under.append(P(turn([(u, -w), (u - l*.09, -w*.8), (u - l*.09, w*.8), (u, w)], a, x, y), t["foam"], f'opacity="{t["foamo"]}"'))
    return th

def workboat(t, x, y, a, L_=64, W=24, col=None, cargo=None, flag=False, wk=0, night=False):
    """An agent. Yellow, one cabin, does one job."""
    th = Thing(); T = lambda p: turn(p, a, x, y); col = col or t["yellow"]; dark = t["yellow2"]
    if wk: th.join(wake(t, *T([(-L_/2, 0)])[0], a, W, wk))
    h = hull(L_, W); th.shadow(cast(T(h), 9))
    th.add(P(T(h), col)); th.add(P(T([(u*.88 - 1, v*.74) for u, v in h]), dark))
    cx = L_*.1; cab = [(cx-9, -W*.28), (cx+7, -W*.28), (cx+10, 0), (cx+7, W*.28), (cx-9, W*.28)]
    th.shadow(cast(T(cab), 24)); th.add(P(cast(T(cab), 9), t["shadow"], 'opacity=".3"'))
    th.add(P(T(cab), t["white"])); th.add(P(T([(cx+2.5, -W*.2), (cx+5.5, -W*.2), (cx+8, 0), (cx+5.5, W*.2), (cx+2.5, W*.2)]), t["ink"] if not night else t["glass"]))
    if cargo == "crates":
        for i, c in enumerate((t["peach"], t["white"])): th.add(P(T(rect(-L_*.36 + i*9.5, -5, 8, 10)), c))
    elif cargo == "coil":
        q = T([(-L_*.27, 0)])[0]; th.add(ring(*q, 4.6, t["white"], 2), ring(*q, 1.6, t["white"], 1.4))
    elif cargo == "reel":
        th.add(P(T(rect(-L_*.36, -7, 12, 14)), t["ink"]), P(T(rect(-L_*.36+3.5, -5, 5, 10)), t["white"]))
    b = T([(L_*.36, 0)])[0]; th.add(C(*b, 1.7, t["ink"]))
    if flag:
        q = T([(-L_*.1, 0)])[0]; th.shadow(bar(*q, q[0]+D[0]*44, q[1]+D[1]*44, 1.6))
        th.shadow([(q[0]+D[0]*k+N[0]*n, q[1]+D[1]*k+N[1]*n) for k, n in ((44, 0), (30, 0), (30, -20), (44, -20))])
        th.add(P([(q[0], q[1]), (q[0]+4, q[1]-10), (q[0]+27, q[1]-6), (q[0]+24, q[1]+5)], t["red"]), C(*q, 1.8, t["white"]))
    return th

def rowboat(t, x, y, a, col, L_=26, W=11):
    th = Thing(); T = lambda p: turn(p, a, x, y); h = hull(L_, W, .02)
    th.shadow(cast(T(h), 4)); th.add(P(T(h), col), P(T([(u*.8, v*.68) for u, v in h]), t["ink"]))
    for u in (-6, 1): th.add(P(T(rect(u, -W*.36, 3, W*.72)), col))
    return th

def sailboat(t, x, y, a, L_=74, W=20, wk=0, sail=None):
    th = Thing(); T = lambda p: turn(p, a, x, y); h = hull(L_, W, -.02)
    if wk: th.join(wake(t, *T([(-L_/2, 0)])[0], a, W*.8, wk))
    th.shadow(cast(T(h), 6)); th.add(P(T(h), t["white"]), P(T([(u*.84-2, v*.7) for u, v in h]), t["peach"]), P(T(rect(-L_*.36, -4, 18, 8)), t["ink"]))
    m = T([(L_*.08, 0)])[0]; bow = T([(L_*.48, 0)])[0]; e = T([(-L_*.42, 9)])[0]; H = 118
    top = (m[0]+D[0]*H, m[1]+D[1]*H); lo = lambda q, k: (q[0]+D[0]*k, q[1]+D[1]*k)
    th.shadow(bar(*m, *top, 2)); th.shadow(convex([lo(m, 12), lo(e, 12), lo(top, -4)])); th.shadow(convex([lo(m, 14), lo(bow, 6), lo(top, -26)]))
    b = T([(L_*.02, 14)])[0]
    q = lambda a_, c_, d_, n=8: [((1-i/n)**2*a_[0]+2*i/n*(1-i/n)*c_[0]+(i/n)**2*d_[0], (1-i/n)**2*a_[1]+2*i/n*(1-i/n)*c_[1]+(i/n)**2*d_[1]) for i in range(n+1)]
    th.add(P(q(m, T([(-L_*.14, 17)])[0], e) , sail or t["white"]))
    th.add(P(q(bow, T([(L_*.26, 14)])[0], T([(L_*.06, 8)])[0]), sail or t["white"]))
    th.add(L([m, e], t["ink"], 1.4), C(*m, 1.8, t["ink"]))
    return th

def container(t, x, y, w, h, col, line, hgt=16, sh=True):
    th = Thing()
    if sh: th.shadow(cast(rect(x, y, w, h), hgt))
    th.add(R(x, y, w, h, col)); d = ""
    if w > h:
        for i in range(1, int(w//5)): d += f"M{f(x+i*w/(w//5))} {f(y+2)}v{f(h-4)}"
    else:
        for i in range(1, int(h//5)): d += f"M{f(x+2)} {f(y+i*h/(h//5))}h{f(w-4)}"
    th.add(f'<path d="{d}" stroke="{line}" stroke-width="1"/>'); return th

def tank(t, x, y, r, col, h=34):
    th = Thing(); th.shadow(cast(circ(x, y, r, 28), h))
    th.add(C(x, y, r, col))
    return th

def bollard(t, x, y):
    th = Thing(); th.shadow(cast(circ(x, y, 3.4, 10), 9)); th.add(C(x, y, 3.4, t["ink"] if t["name"] == "day" else t["ink2"]), C(x, y, 1.4, t["pale"])); return th

def gull(t, x, y, a, k=1, h=46):
    th = Thing(); w = [(3, 0), (1, 3), (-1, 9), (-5, 16), (-3, 8), (-4, 2), (-9, 2.4), (-9, -2.4), (-4, -2), (-3, -8), (-5, -16), (-1, -9), (1, -3)]
    p = turn([(u*k, v*k) for u, v in w], a, x, y); th.shadow([(u+D[0]*h, v+D[1]*h) for u, v in p])
    th.add(P(p, "#fff" if t["name"] == "day" else t["white"])); return th

def buoy(t, x, y, col, r=7):
    th = Thing(); th.shadow(cast(circ(x, y, r*.45, 12), 30)); th.shadow(cast(circ(x, y, r, 16), 5))
    th.add(C(x, y, r, col), C(x, y, r*.45, t["white"])); return th
