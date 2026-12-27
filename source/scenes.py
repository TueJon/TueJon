"""The page from top to bottom, drawn for the wide column (846). phone.py has the narrow one."""
import random
from parts import *
import letters as A
W0 = 846
def say(S, s, size, x, y, col=None, wd=88, wg=600, anchor="start", track=0):
    d, w = A.text(s, size, x, y, wdth=wd, wght=wg, anchor=anchor, track=track); S.add(f'<path d="{d}" fill="{col or S.t["paint"]}"/>'); return w
def link(S, s, size, x, y, col=None, wd=100, wg=850, anchor="start"):
    """A name one can go to: underlined, like every link in this harbour."""
    w = say(S, s, size, x, y, col, wd, wg, anchor); x0 = {"start": x, "middle": x-w/2, "end": x-w}[anchor]
    S.add(R(x0, y+size*.17, w, max(3, size*.085), col or S.t["paint"])); return w

def man(t, x, y, k, brim=11.5, pose="talk"):
    """The shadow of the dot, when the dot is a man with a big hat."""
    m = lambda a, h: (x + (a*N[0] + h*D[0])*k, y + (a*N[1] + h*D[1])*k); P_ = lambda *p: [m(a, h) for a, h in p]
    L_ = [P_((-4.2, 0), (-1, 0), (-.7, 13), (-4.6, 13)), P_((4.2, 0), (1, 0), (.7, 13), (4.6, 13)), P_((-4.6, 11), (4.6, 11), (6, 22), (3.4, 24.6), (-3.4, 24.6), (-6, 22)),
          P_(*[(3.8*math.cos(i*math.pi/8), 28 + 4.4*math.sin(i*math.pi/8)) for i in range(16)]),
          P_((-brim, 30.4), (brim, 30.4), (brim, 31.8), (-brim, 31.8)), P_((-4.6, 31), (4.6, 31), (3.8, 36), (-3.8, 36)), P_((-6, 22), (-4.2, 22.4), (-6, 10.6), (-7.8, 10.6))]
    if pose == "talk": L_ += [P_((5, 23), (5.4, 19.6), (12.4, 25), (11, 27.4)), P_((5.4, 26.2), (5.4, 28.6), (19, 33.4), (19, 21.4)), P_((19.6, 20.4), (21.4, 20.4), (21.4, 34.4), (19.6, 34.4))]
    else: L_ += [P_((6, 22), (4.2, 22.4), (6, 10.6), (7.8, 10.6))]
    return L_
def dot(S, x, y, r, sh=None, extra=""):
    if sh: S.add(f'<path d="{solid(sh)}" fill="{S.t["shadow"]}" opacity="{S.t["sw"]*.8:.2f}"/>')
    S.add(C(x, y, r, S.t["red"]), extra)

TALK = [(0.0, (.35, .55, 1.0, .74, .32)), (0.5, (.30, .45, .80, .55, .40)), (1.1, (.95, .42, .40, .36, .30)), (1.5, (.45, 1.0, .50, .40, .30)),
    (1.9, (.30, .55, 1.0, .50, .32)), (2.7, (.28, .40, .96, .62, .36)), (3.1, (.26, .34, .55, 1.0, .55)), (3.55, (.25, .30, .42, .55, 1.0)),
    (4.3, (.32, .42, .52, .50, .74)), (5.0, (.34, .60, .66, .92, .60)), (5.5, (.50, .85, .60, .62, .48)), (6.2, (.36, .50, .90, .60, .36)), (8.0, None)]
def talk(S, x0, x1, base, hmax, D_, gaps, mk, rel=(.42, .80, 1.50, .50, 1.32)):
    """I talk. Five quays that get loud and quiet; the water carries the voice on."""
    t = S.t; keys = [k if k[1] else (k[0], TALK[0][1]) for k in TALK]; fr = [[] for _ in range(5)]
    for _, L_ in keys:
        ws = [r*(.45 + l) for r, l in zip(rel, L_)]; k = (x1-x0-D_-sum(gaps))/sum(ws); x = x0
        for i, c in enumerate("Italk"):
            fr[i].append(A.emit(A.letter(c, x, base, ws[i]*k, hmax*(.26 + .74*L_[i])))); x += ws[i]*k + gaps[i]
    dur = 8.0; kt = ";".join(f"{q/dur:.4g}" for q, _ in keys); sp = ";".join([".4 0 .2 1"]*(len(keys)-1))
    S.defs.append('<g id="q">' + "".join(f'<path d="{q[0]}"><animate attributeName="d" dur="8s" repeatCount="indefinite" calcMode="spline" keyTimes="{kt}" keySplines="{sp}" values="{";".join(q)}"/></path>' for q in fr) + "</g>")
    dx, dy = x1-D_/2, base-D_/2; rings = ""; pad = D_*.045
    for i in range(5):
        c = S.kf("0%{transform:scale(.06);opacity:0}6%{opacity:1}100%{transform:none;opacity:0}", f"8s linear {-i*1.6-.7}s infinite", f"transform-origin:{f(dx)}px {f(dy)}px;transform:scale({.2+i*.19:.2f});opacity:{.9-i*.17:.2f};")
        rings += f'<circle class="{c}" cx="{f(dx)}" cy="{f(dy)}" r="{f((x1-x0)*1.02)}" fill="none" stroke="{t["foam"]}" stroke-width="{(16, 8, 22, 10, 14)[i]}"/>'
    x_, y_, w_, h_ = S.box  # the rings run out before the picture ends, the next one has none
    S.defs.append(f'<linearGradient id="rg" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{f(y_+h_-110)}" y2="{f(y_+h_-6)}"><stop stop-color="#fff"/><stop offset="1"/></linearGradient><mask id="rm" maskUnits="userSpaceOnUse" x="{f(x_)}" y="{f(y_)}" width="{f(w_)}" height="{f(h_)}"><path d="M{f(x_)} {f(y_)}h{f(w_)}v{f(h_)}h{f(-w_)}z" fill="url(#rg)"/></mask>')
    S.fx.append(f'<g opacity="{t["foamo"]*.6:.2f}" mask="url(#rm)">{rings}</g>')
    S.add(f'<path d="{solid(man(t, dx, dy, mk))}" fill="{t["shade"]}"/>')
    S.add(f'<use href="#q" transform="translate(-13 10)" fill="{t["shade"]}" stroke="{t["shade"]}" stroke-width="7"/><use href="#q" fill="{t["kerb"] if not S.night else "#0A1730"}" stroke="{t["ink"]}" stroke-width="8"/><use href="#q" fill="{t["quay"]}"/>')
    S.add(C(dx, dy, D_*.585, t["ink"]), C(dx, dy, D_*.545, t["quay"])); return dx, dy

def stroll(S, th, dx, dy, dur): S.moving(th, S.kf(f"50%{{transform:translate({dx}px,{dy}px)}}", f"{dur}s ease-in-out infinite"))
def hero(S):
    t = S.t; S.water = [rect(-60, 100, 966, 600)]
    say(S, "Jonas Tüchler", 47, 28, 64, wd=100, wg=850)
    say(S, "AI Feature Coordinator at PlanRadar", 21, 818, 41, wd=84, anchor="end"); say(S, "Co-founder of TWB-Digital, Austria", 21, 818, 69, wd=84, anchor="end")
    dx, dy = talk(S, 28, 818, 458, 326, 86, (36, 15, 15, 15, 20), 4.4); dot(S, dx, dy, 41)
    say(S, "The red dot is me.", 21, 606, 524, t["ink"] if not S.night else t["paint"], anchor="end")
    stroll(S, workboat(t, 790, 236, 90, 60, 23, cargo="crates"), 1, 6, 7)

def cursor(S, x, y, h, k=1.0):
    t = S.t; c = S.kf("0%,54%{opacity:1}60%,94%{opacity:.12}100%{opacity:1}", "1.9s linear infinite")
    S.add(f'<g class="{c}">' + R(x, y, 34*k, 7*k, t["paint"]) + R(x+13*k, y, 8*k, h, t["paint"]) + R(x, y+h-7*k, 34*k, 7*k, t["paint"]) + "</g>")
def speak(S):
    t = S.t; S.water = [[(-60, -60), (906, -60), (906, 400), (-60, 400), (-60, 216), (410, 216), (410, 22), (-60, 22)]]
    w = link(S, "Speak", 72, 28, 104); cursor(S, 28+w+16, 42, 76)
    say(S, "Talk, and the text is at your cursor.", 21, 28, 164); say(S, "Dictation for GNOME on Linux.", 21, 28, 194)
    for y in (60, 170): S.put(bollard(t, 398, y))

def deckship(S, bow, y, W, end, x, name, lines, size, ts, lead):
    t = S.t; L_ = (end-bow)+120; h = hull(L_, W, .24, 10); T = lambda p: turn(p, 180, bow+L_/2, y)
    S.shadow(cast(T(h), 26)); S.add(P(T(h), t["ink"] if not S.night else t["ink2"]), P(T([(u*.978-1, v*.9) for u, v in h]), t["peach"]))
    y0 = y-W*.5+size*1.12+6; w = link(S, name, size, x, y0, t["ink"])
    for i, l in enumerate(lines): say(S, l, ts, x, y0+size*.3+lead*(i+1)-2, t["ink"], wd=82)
    S.add(C(bow+24, y, 4, t["ink"])); return x+w, y0
def pointer(S, px, py, k):
    t = S.t; pt = [(0, 0), (0, 17), (4, 13.2), (6.6, 19.4), (9.4, 18.2), (6.8, 12), (12, 12)]; th = Thing()
    out = [(px+u*k, py+v*k) for u, v in pt]; inn = [(px+(u*.8+.95)*k, py+(v*.8+2.05)*k) for u, v in pt]
    for q in ([0, 1, 2, 5, 6], [2, 3, 4, 5]): th.shadow(cast(convex([out[i] for i in q]), 10))
    th.add(P(out, t["ink"]), P(inn, t["yellow"])); cx, cy = px+3.9*k, py+9.4*k; z = k/4.2
    th.add(P(turn(rect(-5*z, -6*z, 11*z, 12*z), 66-180, cx, cy), t["white"]), P(turn(rect(2*z, -4.4*z, 3*z, 8.8*z), 66-180, cx, cy), t["ink"]))
    for i in range(2):
        q = S.kf("0%,32%{transform:scale(.2);opacity:0}38%{opacity:.9}60%,100%{transform:scale(1.4);opacity:0}", f"9s ease-out {i*.35}s infinite", f"transform-origin:{px}px {py}px;")
        S.add(f'<circle class="{q}" cx="{px}" cy="{py}" r="{f((10+i*7)*z)}" fill="none" stroke="{t["ink"]}" stroke-width="3" opacity=".8"/>')
    S.moving(th, S.kf(f"0%,100%{{transform:translate({2 if k < 3 else 9}px,14px)}}30%,62%{{transform:none}}", "9s ease-in-out infinite"), "over")
def buddy(S):
    S.water = [[(-60, -60), (906, -60), (906, 400), (410, 400), (410, 22), (-60, 22)]]
    x, y = deckship(S, 436, 122, 188, 906, 512, "Buddy", ("Say it. It clicks and types.", "Ubuntu 26.04, OpenAI key."), 62, 21, 29); pointer(S, x+26, y-34, 4.3)

def book(S, x0, y0, w, h, split, size, ts, lead, rows):
    """The logbook that needs its own berth. The left page is the text, the right page the evidence: who spoke, a dot for everyone."""
    t = S.t; n = S.night; mx = x0+w*split; pg = "#fff" if not n else t["white"]; ink = t["ink"]
    S.shadow(cast(rect(x0-10, y0-10, w+20, h+20), 14)); S.add(R(x0-10, y0-10, w+20, h+20, t["ink"] if not n else t["ink2"]), R(x0, y0, w, h, pg), R(mx-6, y0, 12, h, t["shadow"], 'opacity=".2"'), R(mx-20, y0, 14, h, t["shadow"], 'opacity=".09"'))
    link(S, "meetingrec", size, x0+18, y0+size*1.05, ink); y = y0+size*1.05+lead*1.4
    for i, l in enumerate(rows):
        S.add(L([(x0+19, y-7*ts/21), (x0+25, y-1), (x0+35, y-15*ts/21)], ink, 3.2)); say(S, l, ts, x0+45, y, ink, wd=84); y += lead
    rnd = random.Random(4); y = y0+20; i = 0; gone = S.kf("0%{transform:scaleX(0)}12%,94%{transform:none;opacity:1}100%{transform:none;opacity:0}", "14s ease-out infinite", f"transform-origin:{mx+42}px 0;")
    while y < y0+h-10:
        who = (0, 1, 0, 2, 0, 3, 1, 0, 2)[i % 9]; col = (t["red"], t["ink"], t["peach2"], t["ink2"])[who]; ln = rnd.uniform(.45, 1)*(x0+w-mx-58); last = y+21 >= y0+h-10
        S.add(C(mx+26, y, 6.4, col)); b = R(mx+42, y-3, ln, 6, "#C3CED7" if not n else "#8096BE") if ln > 0 else ""; S.add(f'<g class="{gone}">{b}</g>' if last else b); y += 21; i += 1
ROWS = ("records meetings on Linux", "writes the minutes", "checks them against the transcript")
def meetingrec(S):
    t = S.t; S.water = [rect(-60, -60, 966, 500)]; book(S, 40, 36, 680, 196, .585, 48, 21, 31, ROWS)
    stroll(S, workboat(t, 786, 120, 90, 72, 27, cargo="reel", wk=50), 0, 9, 9)

def yard(S, s, x, base, w, h, wg, u, seed, thr=.5):
    """A word stowed from containers, seen from above: big ones first, each with its own height."""
    t = S.t; n = S.night; rnd = random.Random(seed); cm = A.word(s, x, base, w, h, wg, .02); C_, R_ = int(w/u)+4, int(h*1.6/u)+4; x0 = x-u; y0 = base-round(h/u)*u-(3 if s == "Agents" else 2)*u
    g = A.settle(A.raster(cm, x0, y0, C_//2*2, R_//2*2, u)); cols = [t["ink"] if not n else "#5F86C2", t["ink2"] if not n else t["white"], t["peach2"], t["yellow"]]; out = []
    for c, r, cw, ch in A.stow(g, rnd, thr=thr):
        col = rnd.choices(range(4), (34, 34, 12, 20) if cw*ch > 2 else (50, 50, 0, 0))[0]; q = (x0+c*u+.5, y0+r*u+.5, cw*u-1, ch*u-1); S.shadow(cast(rect(*q), u*1.2+(rnd.randrange(3)*u*.7 if cw*ch > 4 else 0)))
        out.append((col, *q, cw, ch))
    for k in range(4):
        d = "".join(f"M{f(X)} {f(Y)}h{f(a)}v{f(b)}h{f(-a)}z" for c, X, Y, a, b, _, _ in out if c == k); S.add(f'<path d="{d}" fill="{cols[k]}"/>')
        d = "".join("".join((f"M{f(X+q)} {f(Y+1.6)}v{f(b-3.2)}" for q in range(4, int(a)-1, 4)) if cw > ch else (f"M{f(X+1.6)} {f(Y+q)}h{f(a-3.2)}" for q in range(4, int(b)-1, 4))) for c, X, Y, a, b, cw, ch in out if c == k and cw*ch >= 6)
        S.add(f'<path d="{d}" stroke="{("#3A5786", "#12213F", "#C97862", "#E39A12")[k] if not n else ("#365A92", "#7F97BC", "#5C4B66", "#A87418")[k]}" stroke-width="1"/>')
    return [q for q in out if q[5]*q[6] >= 8]
def shift(S, spots, u, seed, far):
    """Containers in the air: the light one leaves its place, stands on another one, comes back. The word stays whole."""
    t = S.t; rnd = random.Random(seed); rnd.shuffle(spots); k = 0
    for c, X, Y, w, h, cw, ch in spots:
        to = [q for q in spots if (q[5], q[6]) == (cw, ch) and 40 < math.hypot(q[1]-X, q[2]-Y) < far]
        if c != 3 or not to or k > 4: continue
        q = rnd.choice(to); g = Thing(); g.shadow([(a+D[0]*14, b+D[1]*14) for a, b in rect(X, Y, w, h)]); g.join(container(t, X, Y, w, h, t["yellow"], t["yellow2"], sh=False))
        S.moving(g, S.kf(f"0%,18%,100%{{transform:none}}44%,70%{{transform:translate({f(q[1]-X)}px,{f(q[2]-Y)}px)}}", f"{9+k*1.7:.1f}s cubic-bezier(.6,0,.3,1) {-k*2.3:.1f}s infinite"), "o", S.t["sl"]*1.3); k += 1
def stream(S, y, period, dur, L_=62, W=24, kf=None):
    """Agents that never stop: all boats are alike, so one period further it is the same picture. kf: they wait, and only then go."""
    t = S.t; g = Thing(); x = -period*(1 if not kf else 4)
    while x < S.box[2]+period: g.join(workboat(t, x+S.box[0], y, 0, L_, W, cargo="crates", wk=L_*.9)); x += period
    if kf: w_ = S.kf("0%,46%{opacity:0}52%,76%{opacity:1}84%,100%{opacity:0}", "12s linear infinite", "opacity:0;"); g.under = [f'<g class="{w_}">'] + g.under + ["</g>"]
    S.moving(g, S.kf(*kf) if kf else S.kf(f"100%{{transform:translateX({period}px)}}", f"{dur}s linear infinite"), "o")
def parasol(S, dx, dy, r, a=112):
    t = S.t; k = r/43; h = 66*k; T = lambda p: turn([(u*k, v*k) for u, v in p], a, dx, dy)
    ch = T(rect(-34, -15, 104, 30)); S.shadow(cast(ch, 9*k)); S.add(P(ch, t["white"]), "".join(P(T(rect(-34+i*21, -15, 10, 30)), t["ink2"]) for i in range(5)))
    for v in (-7, 6): S.add(P(T(rect(20, v-4, 40, 8)), t["skin"]), P(T(rect(57, v-4.6, 12, 9.4)), t["ink"]))
    S.add(f'<path d="{path(cast(circ(dx, dy, r, 30), h, h-1))}" fill="{t["shadow"]}" opacity="{t["sl"]}"/>'); S.add(C(dx, dy, r, t["red"]))
    for i in range(4): S.add(L(turn([(-r, 0), (r, 0)], i*45+11, dx, dy), t["red2"], 1.8*k))
    S.add(C(dx, dy, 4*k, t["white"]))
def agents(S):
    t = S.t; S.water = [[(-60, -60), (906, -60), (906, 8), (40, 8), (40, 270), (906, 270), (906, 700), (820, 700), (820, 334), (-60, 334)]]
    a = yard(S, "Agents", 66, 204, 752, 148, 760, 7, 5); b = yard(S, "work", 28, 540, 656, 178, 760, 7, 9); shift(S, a, 7, 3, 150); shift(S, b, 7, 5, 170)
    stream(S, 302, 282, 15); parasol(S, 756, 497, 43)

def agentdock(S):
    t = S.t; S.water = [[(906, -60), (820, -60), (820, 6), (20, 6), (20, 30), (374, 30), (374, 104), (20, 104), (20, 128), (374, 128), (374, 188), (20, 188), (20, 212), (374, 212), (374, 272), (20, 272), (20, 400), (500, 400), (500, 44), (906, 44)]]
    link(S, "agentdock", 46, 30, 82); say(S, "One agent, several docks.", 21, 30, 165); say(S, "The closed one stays closed.", 21, 30, 249)
    for i in range(6): S.add(R(352, 213+i*10, 8, 5.4, t["paint"]))
    S.shadow(cast(rect(352, 212, 8, 60), 16)); pts = [(374, 200), (396, 206), (404, 242), (396, 278), (374, 284)]; S.add(L([(300, 200)]+pts+[(300, 284)], t["white"], 1.4))
    for q in [(300, 200), (337, 200)]+pts[1:4]+[(337, 284), (300, 284)]: S.shadow(cast(circ(*q, 4, 10), 5)); S.add(C(*q, 4.6, t["white"]), C(*q, 2, t["ink"]))
    S.moving(workboat(t, 398, 68, 90, 62, 24, cargo="crates"), S.kf("0%,28%,100%{transform:none}46%,82%{transform:translateY(90px)}", "14s ease-in-out infinite"))
def crate(S, x, y, w, h, word, size, go):
    """The closed container. The crane takes the lid off, and there are the functions."""
    t = S.t; S.shadow(cast(rect(x, y, w, h), 16)); S.add(R(x, y, w, h, t["yellow"]), R(x+5, y+5, w-10, h-10, t["ink"])); say(S, word, size, x+w/2, y+h/2+size*.34, "#FFFFFF", wd=84, wg=700, anchor="middle")
    lid = Thing(); lid.add(R(x, y, w, h, t["yellow"]), f'<path d="{"".join(f"M{f(x+i*10)} {f(y+4)}v{f(h-8)}" for i in range(1, int(w//10)))}" stroke="{t["yellow2"]}" stroke-width="2.4"/>')
    lid.add(R(x+w/2-15, y-12, 30, h+24, t["white"]), R(x+w/2-9, y+h/2-13, 18, 26, t["ink"])); lid.shadow([(a+D[0]*34, b+D[1]*34) for a, b in rect(x, y, w, h)])
    k = S.kf(f"0%,5%,95%,100%{{transform:none}}20%,80%{{transform:translateX({go}px)}}", "18s ease-in-out -6s infinite", f"transform:translateX({go}px);")
    S.over.append("".join(R(x+min(go, 0)-(30 if go < 0 else 14), yy, w+abs(go)+44, 7, t["ink"] if not S.night else t["ink2"]) for yy in (y-12, y+h+5))); S.moving(lid, k, "over", t["sw"]*.7)
    for yy in (y-15, y+h+2) if go < 0 else (): S.over.append(R(x+w+4, yy, 14, 13, t["ink"]))
def webmcpify(S):
    t = S.t; S.water = [[(906, -60), (820, -60), (820, 6), (20, 6), (20, 400), (500, 400), (500, 44), (820, 44), (820, 400), (906, 400)]]
    link(S, "webmcpify", 43.5, 520, 96); say(S, "Web apps get functions agents", 21, 520, 146, wd=80); say(S, "can call. WebMCP is early.", 21, 520, 174, wd=80); crate(S, 638, 214, 166, 62, "add_to_cart()", 21, -178)

def decide(S, X=30, base=420, w=678, h=226, D_=84, canal=(448, 512), side=820, per=94, bl=62, cm=None, gap=9, chan=28):
    """I decide. The letters are basins. The dot is the cap of the lighthouse: when it is off, the light is on and the boats go."""
    t = S.t; n = S.night; W_ = S.box[2]; cm = cm or A.word("I decide", X, base, w, h, 800, .012); cs = A.contours(cm); r = D_/2; k = r/42
    tit = min(cs, key=lambda c: A.bbox(c)[3]); b = A.bbox(tit); cs.remove(tit); x = (b[0]+b[2])/2; top = min(A.bbox(c)[1] for c in cs if A.bbox(c)[0] <= x <= A.bbox(c)[2])
    S.basin = (A.emit(sum(cs, [])), (f(-7*k**.6), f(6*k**.6)), t["white"] if n else t["kerb"], 7*k**.4); S.water = [[(W_+60, -60), (side, -60), (side, canal[0]), (-60, canal[0]), (-60, canal[1]+60), (chan, canal[1]+60), (chan, canal[1]), (W_+60, canal[1])]]; y = top-r-gap*k-3
    m = lambda a, h_: (x + (a*N[0] + h_*D[0])*k, y + (a*N[1] + h_*D[1])*k); quad = lambda h0, r0, h1, r1: [m(-r0, h0), m(r0, h0), m(r1, h1), m(-r1, h1)]
    for q in ((0, 42, 214, 25), (210, 37, 222, 37), (222, 32, 225, 32), (222, 18, 258, 18), (256, 26, 262, 26), (262, 24, 276, 15), (276, 15, 287, 3), (287, 1.6, 312, 1.6)): S.shadow(quad(*q))
    for a in (-31, 31): S.shadow([m(a-1, 222), m(a+1, 222), m(a+1, 235), m(a-1, 235)])
    ex, ey = X+w+(W_-X-X-w)-r if side > W_ else side-X*.5-r, base-r
    if side <= W_: ex = min(side-r-14*k, X+w+26*k+r)
    S.add(C(ex, ey, r+1, "none", f'stroke="{t["paint"]}" stroke-width="{f(3*k)}" stroke-dasharray="{f(8*k)} {f(7*k)}"'))
    stream(S, sum(canal)/2, per, 0, bl, bl*.39, (f"0%,45%{{transform:none}}84%,100%{{transform:translateX({per*3}px)}}", "12s cubic-bezier(.45,0,.4,1) infinite"))
    S.add(C(x, y, r*1.2, t["ink"]), C(x, y, r*1.12, t["white"]))
    beam = "".join(P([(x, y)] + [(x+l*math.cos(math.radians(q)), y+l*math.sin(math.radians(q))) for q in range(-12, 13, 3)], t["warm"], f'opacity="{o}"') for l, o in ((316*k, .3), (230*k, .3), (140*k, .35)))
    on = S.kf("0%,43%{opacity:0}47%,82%{opacity:1}86%,100%{opacity:0}", "12s linear infinite", "opacity:0;"); ro = S.kf("0%,43%{transform:rotate(150deg)}86%,100%{transform:rotate(30deg)}", "12s cubic-bezier(.4,0,.5,1) infinite", f"transform-origin:{f(x)}px {f(y)}px;")
    S.add(f'<g class="{on}"><g class="{ro}">{beam}</g></g>', C(x, y, r*1.0, t["ink"]), C(x, y, r*.9, t["warm"]), C(x, y, r*.5, "#FFF3C4"), "".join(L(turn([(r*.5, 0), (r*.9, 0)], a, x, y), t["yellow2"], 2*k) for a in range(0, 360, 45)))
    gx, gy = f(ex-x), f(ey-y); sx, sy = D[0]*255*k, D[1]*255*k
    fl = S.kf(f"0%,34%{{transform:translate({f(sx)}px,{f(sy)}px);opacity:0}}37%{{opacity:1}}44%,84%{{transform:translate({f(ex-x+D[0]*7*k)}px,{f(ey-y+D[1]*7*k)}px);opacity:1}}91%{{opacity:1}}94%,100%{{transform:translate({f(sx)}px,{f(sy)}px);opacity:0}}", "12s cubic-bezier(.5,0,.5,1) infinite", "opacity:0;")
    S.add(f'<g class="{fl}">{C(x, y, r, t["shadow"], f"""opacity="{t["sw"]*.7:.2f}" """)}</g>')
    ax = S.kf(f"0%,34%,94%,100%{{transform:none}}44%,84%{{transform:translateX({gx}px)}}", "12s cubic-bezier(.5,0,.5,1) infinite")
    up = f(y-r*1.25-6-S.box[1]) if y-r*1.25-6 < 60*k else f(min(58*k, 22) if W_ < 400 else 58*k)  # on the phone the text is right above
    ay = S.kf(f"0%,34%{{transform:none;animation-timing-function:cubic-bezier(.2,.6,.5,1)}}38%{{transform:translateY(-{up}px);animation-timing-function:cubic-bezier(.5,0,.9,.6)}}44%,84%{{transform:translateY({gy}px);animation-timing-function:cubic-bezier(.1,.5,.4,1)}}90%{{transform:translateY(-{up}px);animation-timing-function:cubic-bezier(.6,0,.9,.6)}}94%,100%{{transform:none}}", "12s infinite")
    az = S.kf("0%,34%,44%,84%,94%,100%{transform:none}39%,89%{transform:scale(1.18)}", "12s ease-in-out infinite", f"transform-origin:{f(x)}px {f(y)}px;")
    S.over.append(f'<g class="{ax}"><g class="{ay}"><g class="{az}">{C(x, y, r, t["red"])}</g></g></g>')
def torch(S):
    t = S.t; link(S, "TJorch", 58, 30, 72); say(S, "runs many coding agents and calls me", 21.5, 300, 44); say(S, "only when a decision is mine.", 21.5, 300, 74); decide(S)

def helmet(S, x, y, r, col, a=0):
    """One of the many who build. Everybody is a dot here; one of them is red."""
    t = S.t; S.sh += man(t, x, y, r/6.4, 6.4, "stand")[:4]; S.add(C(x, y, r, col))
    S.add(P(turn(rect(-r*.62, -r*.16, r*1.24, r*.32), a, x, y), t["shadow"], 'opacity=".22"'))
def wall(S, pts, w=9):
    t = S.t
    for a, b in zip(pts, pts[1:]):
        q = bar(*a, *b, w); l = math.hypot(b[0]-a[0], b[1]-a[1]) or 1; ux, uy = (b[0]-a[0])/l*w/2, (b[1]-a[1])/l*w/2
        q = [(q[0][0]-ux, q[0][1]-uy), (q[1][0]+ux, q[1][1]+uy), (q[2][0]+ux, q[2][1]+uy), (q[3][0]-ux, q[3][1]-uy)]; S.shadow(cast(q, 16)); S.add(P(q, t["paint"]))
def crew(t): return (t["peach2"], t["ink2"] if t["name"] == "day" else "#3E66A3", t["water"] if t["name"] == "day" else "#5F86C2", t["pale"])
def walls_word(S, s, x, base, w, h, wg=800, hh=24):
    t = S.t; cm = A.word(s, x, base, w, h, wg, .01); dx, dy = D[0]*hh, D[1]*hh; d = A.emit(cm); segs = A.flatten(cm, 3)
    S.raw += f'<path d="{solid([[a, b, (b[0]+dx, b[1]+dy), (a[0]+dx, a[1]+dy)] for a, b in segs if a != b])}"/><path d="{A.emit(A.affine(cm, 1, 1, dx, dy))}"/>'; S.add(f'<path d="{d}" fill="{t["paint"]}"/>')
def build_(S):
    t = S.t; S.water = [rect(-60, -60, 88, 700)]
    walls_word(S, "We build", 60, 132, 500, 92); c = crew(t)
    for i, (x, y) in enumerate(((612, 104), (652, 58), (668, 112), (706, 78), (742, 40), (757, 104), (798, 70))): helmet(S, x, y, 17, t["red"] if i == 3 else c[(i*3+1) % 4], i*37)
    say(S, "At PlanRadar: software for construction and real estate.", 21, 60, 178)
    wall(S, [(56, 240), (56, 208), (300, 208)]); wall(S, [(352, 208), (560, 208)]); wall(S, [(612, 208), (822, 208), (822, 240)])
def room(i):
    a, b, c = (("AI Assistant", "architecture and code", "of its tool loop"), ("AI Agents", "V1: web frontend", "V2: coordination, QA"), ("MCP", "tools, external AI", "apps, evaluations"))[i]
    def fn(S):
        t = S.t; x = (78, 338, 604)[i]; S.water = [rect(-60, -60, 88, 700)]
        wall(S, [(56, -20), (56, 134), (822, 134), (822, -20)]); wall(S, [(56+255, -20), (56+255, 40)]); wall(S, [(311, 96), (311, 134)]); wall(S, [(581, -20), (581, 40)]); wall(S, [(581, 96), (581, 134)])
        link(S, a, 28, x, 32); say(S, b, 21, x, 76, wd=78); say(S, c, 21, x, 104, wd=78)
    return fn
def twb(S):
    t = S.t; S.water = [rect(-60, -60, 88, 700)]; link(S, "TWB-Digital", 46, 60, 76); say(S, "My other building site: agents,", 21, 400, 50, wd=84); say(S, "automation, software, websites.", 21, 400, 78, wd=84); c = crew(t)
    for i, (x, y) in enumerate(((772, 34), (812, 58))): helmet(S, x, y, 15, c[i+1], i*50)
def stripes(S, base, hs=15, gap=3):
    y = base; S.clip = f"M-60 -60H906V{base}H-60z"
    while hs > 1: y += gap; S.clip += f"M-60 {y:.1f}H906v{hs}H-60z"; y += hs; hs -= 2; gap += 1.3
def afloat(S, x, y, r):
    """Off duty."""
    t = S.t; k = r/15
    for a, b in (((8, 8), (30, 14)), ((4, 11), (22, 24))): S.shadow(cast(bar(x+a[0]*k, y+a[1]*k, x+b[0]*k, y+b[1]*k, 5*k), 4)); S.add(L([(x+a[0]*k, y+a[1]*k), (x+b[0]*k, y+b[1]*k)], t["skin"], 5*k))
    S.shadow(cast(circ(x, y, r+4*k, 24), 7*k)); S.add(ring(x, y, r, t["red"], 9*k), C(x-1.5*k, y-1.5*k, 8.4*k, t["skin"]), C(x-4*k, y-3.6*k, 6*k, t["ink"]))
def pontoon(S, x, y, w, h, text, size, wd=100):
    t = S.t; q = rect(x, y, w, h); S.shadow(cast(q, 10)); S.add(P(q, t["ink"]), P(rect(x+3.5, y+3.5, w-7, h-7), t["quay"])); link(S, text, size, x+w*.5, y+h*.5+size*.27, t["ink"], wd=wd, wg=820, anchor="middle")
def web(S): S.water = [[(-60, -60), (28, -60), (28, 8), (906, 8), (906, 600), (-60, 600)]]; pontoon(S, 28, 32, 440, 68, "jonastuechler.at", 34)
def linkedin(S): S.water = [rect(-60, 8, 966, 600)]; pontoon(S, 506, 32, 312, 68, "LinkedIn", 34)
def mail(S):
    S.water = [rect(-60, -60, 966, 600)]; stripes(S, 120); pontoon(S, 28, 12, 560, 68, "contact@jonastuechler.at", 34)
    say(S, "German or English.", 21, 626, 53, S.t["ink"] if not S.night else S.t["paint"]); afloat(S, 756, 90, 17)
