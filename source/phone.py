"""The narrow page: the same harbour, 360 units wide, its own berths. Same rows as the wide one, because GitHub keeps the width of a picture."""
from scenes import *
Z = 18.5
def hero(S):
    t = S.t; S.water = [rect(-60, 122, 480, 600)]
    say(S, "Jonas Tüchler", 42, 14, 48, wd=98, wg=850); say(S, "AI Feature Coordinator at PlanRadar", Z, 14, 78, wd=80); say(S, "Co-founder of TWB-Digital, Austria", Z, 14, 102, wd=80)
    dx, dy = talk(S, 16, 346, 376, 226, 50, (16, 9, 9, 9, 11), 2.8); dot(S, dx, dy, 24); say(S, "The red dot is me.", Z, 14, 424, t["ink"] if not S.night else t["paint"])
def speak(S):
    t = S.t; S.water = [[(-60, -60), (420, -60), (420, 400), (-60, 400), (-60, 164), (172, 164), (172, 14), (-60, 14)]]
    w = link(S, "Speak", 38, 14, 58, wd=92); cursor(S, 14+w+7, 26, 40, .52); [say(S, l, Z, 14, 95+i*25, wd=82) for i, l in enumerate(("Talk, and the text", "is at your cursor.", "GNOME on Linux."))]
def buddy(S):
    t = S.t; S.water = [rect(-60, -60, 480, 600)]
    b = lambda x, c, W, y=89: [(x + c*(abs(v)/10)**3.2, y+v*W/20) for v in range(10, -11, -1)] + [(430, y-W/2), (430, y+W/2)]
    S.shadow(cast(b(188, 26, 150), 16)); S.add(P(b(188, 26, 150), t["ink"] if not S.night else t["ink2"]), P(b(194, 24, 137), t["peach"])); w = link(S, "Buddy", 35, 212, 58, t["ink"], wd=88); x, y = 212+w, 58
    [say(S, l, Z, 212, 95+i*25, t["ink"], wd=78) for i, l in enumerate(("Say it. It clicks", "and types. Ubuntu", "26.04, OpenAI key."))]; pointer(S, x+8, y-24, 2.1)
def meetingrec(S):
    t = S.t; S.water = [rect(-60, -60, 480, 600)]; x0, y0, w, h = 20, 26, 320, 226; ink = t["ink"]; pg = "#fff" if not S.night else t["white"]; my = y0+152
    S.shadow(cast(rect(x0-6, y0-6, w+12, h+12), 12)); S.add(R(x0-6, y0-6, w+12, h+12, ink if not S.night else t["ink2"]), R(x0, y0, w, h, pg), R(x0, my-5, w, 10, t["shadow"], 'opacity=".2"'), R(x0, my-16, w, 11, t["shadow"], 'opacity=".09"'))
    link(S, "meetingrec", 38, x0+14, y0+42, ink)
    for i, l in enumerate(ROWS): y = y0+77+i*26; S.add(L([(x0+15, y-6), (x0+20, y-1), (x0+29, y-13)], ink, 3)); say(S, l, Z, x0+37, y, ink, wd=78)
    for i, (c, ln) in enumerate(((t["red"], 190), (ink, 128), (t["red"], 236), (t["peach2"], 160))): S.add(C(x0+22, my+18+i*16, 5, c), R(x0+36, my+15.5+i*16, ln, 5, "#C3CED7" if not S.night else "#8096BE"))
def agents(S):
    t = S.t; S.water = [[(-60, -60), (420, -60), (420, 6), (14, 6), (14, 136), (420, 136), (420, 400), (348, 400), (348, 176), (-60, 176)]]
    a = yard(S, "Agents", 26, 101, 322, 76, 760, 4, 5); b = yard(S, "work", 12, 292, 276, 96, 760, 4, 9); shift(S, a, 4, 3, 90); shift(S, b, 4, 5, 90); stream(S, 156, 120, 10, 38, 15); parasol(S, 316, 272, 23)
def agentdock(S):
    t = S.t; S.water = [[(420, -60), (348, -60), (348, 6), (8, 6), (8, 22), (152, 22), (152, 66), (8, 66), (8, 82), (152, 82), (152, 140), (8, 140), (8, 156), (152, 156), (152, 214), (8, 214), (8, 400), (196, 400), (196, 24), (420, 24)]]
    link(S, "agentdock", 23, 14, 50, wd=92)
    for i, l in enumerate(("One agent,", "several docks.", "The closed one", "stays closed.")): say(S, l, Z, 14, 106+(i%2)*23+(i//2)*74, wd=80)
    for i in range(6): S.add(R(142, 158+i*9.6, 6, 5, t["paint"]))
    S.moving(workboat(t, 172, 46, 90, 38, 15, cargo="crates"), S.kf("0%,28%,100%{transform:none}46%,82%{transform:translateY(66px)}", "14s ease-in-out infinite"))
def webmcpify(S):
    t = S.t; S.water = [[(420, -60), (348, -60), (348, 6), (8, 6), (8, 400), (196, 400), (196, 24), (348, 24), (348, 400), (420, 400)]]
    link(S, "webmcpify", 22.5, 205, 50, wd=90); [say(S, l, Z, 205, 84+i*23, wd=78) for i, l in enumerate(("Web apps get", "functions agents", "can call. WebMCP", "is early."))]; crate(S, 208, 174, 128, 40, "add_to_cart()", 18, 160)
def torch(S):
    link(S, "TJorch", 40, 14, 48); say(S, "runs many coding agents and calls", Z, 14, 84, wd=82); say(S, "me only when a decision is mine.", Z, 14, 109, wd=82)
    decide(S, 14, 304, 276, 142, 46, (324, 362), 348, 60, 38, chan=14)
def build_(S):
    t = S.t; S.water = [rect(-60, -60, 74, 700)]; walls_word(S, "We build", 28, 72, 230, 48, hh=14); c = crew(t)
    for i, (x, y) in enumerate(((290, 58), (308, 32), (325, 62), (342, 36))): helmet(S, x, y, 9.5, t["red"] if i == 1 else c[(i*3+1) % 4], i*37)
    say(S, "At PlanRadar: software for", Z, 28, 106, wd=84); say(S, "construction and real estate.", Z, 28, 131, wd=84)
    wall(S, [(25, 180), (25, 152), (110, 152)], 6); wall(S, [(134, 152), (228, 152)], 6); wall(S, [(252, 152), (350, 152), (350, 180)], 6)
def room(i):
    ls = (("architecture", "and code of", "its tool loop"), ("V1: web frontend", "V2: coordination,", "QA"), ("tools, external", "AI apps,", "evaluations"))[i]
    def fn(S):
        S.water = [rect(-60, -60, 74, 700)]; x = (35, 143, 258)[i]
        wall(S, [(25, -20), (25, 116), (350, 116), (350, -20)], 6)
        for q in (134, 249): wall(S, [(q, -20), (q, 22)], 6); wall(S, [(q, 96), (q, 116)], 6)
        link(S, ("AI Assistant", "AI Agents", "MCP")[i], 18.5, x, 20, wd=(61, 80, 100)[i]); [say(S, l, Z, x, 49+j*22.5, wd=(64, 62, 64)[i]) for j, l in enumerate(ls)]
    return fn
def twb(S):
    S.water = [rect(-60, -60, 74, 700)]; link(S, "TWB-Digital", 35, 28, 50); say(S, "My other building site: agents,", Z, 28, 86, wd=84); say(S, "automation, software, websites.", Z, 28, 111, wd=84); c = crew(S.t)
    for i, (x, y) in enumerate(((316, 24), (340, 44))): helmet(S, x, y, 9.5, c[i+1], i*50)
def web(S): S.water = [[(-60, -60), (14, -60), (14, 8), (420, 8), (420, 600), (-60, 600)]]; pontoon(S, 14, 26, 188, 46, "jonastuechler.at", 20, 82)
def linkedin(S): S.water = [rect(-60, 8, 480, 600)]; pontoon(S, 218, 26, 128, 46, "LinkedIn", 20, 82)
def mail(S):
    S.water = [rect(-60, -60, 480, 600)]; stripes(S, 104, 11, 2.4); pontoon(S, 14, 8, 332, 46, "contact@jonastuechler.at", 21, 84); say(S, "German or English.", Z, 16, 86, S.t["ink"] if not S.night else S.t["paint"], wd=84); afloat(S, 300, 80, 11)
