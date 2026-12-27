"""Draws all pictures into ../assets.  python build.py [name ...], then python readme.py. Needs fonttools and uharfbuzz."""
import sys, os, re
from lib import *
import scenes as s, phone as p
# name, x and width in percent, height wide, height narrow. Rows are the same in both, a row always adds up to 100
ROWS = [("talk", 0, 100, 580, 456, s.hero, p.hero), ("speak", 0, 50, 226, 176, s.speak, p.speak), ("buddy", 50, 50, 226, 176, s.buddy, p.buddy), ("meetingrec", 0, 100, 270, 274, s.meetingrec, p.meetingrec),
  ("work", 0, 100, 584, 316, s.agents, p.agents), ("agentdock", 0, 50, 304, 232, s.agentdock, p.agentdock), ("webmcpify", 50, 50, 304, 232, s.webmcpify, p.webmcpify), ("tjorch", 0, 100, 524, 374, s.torch, p.torch),
  ("build", 0, 100, 220, 162, s.build_, p.build_), ("assistant", 0, 36, 150, 128, s.room(0), p.room(0)), ("agents", 36, 32, 150, 128, s.room(1), p.room(1)), ("mcp", 68, 32, 150, 128, s.room(2), p.room(2)), ("twb", 0, 100, 110, 130, s.twb, p.twb),
  ("web", 0, 58, 106, 78, s.web, p.web), ("linkedin", 58, 42, 106, 78, s.linkedin, p.linkedin), ("mail", 0, 100, 170, 142, s.mail, p.mail)]
SL = [(n, (x*8.46, 0, w*8.46, h), fn) for n, x, w, h, _, fn, _ in ROWS]
PH = [(n, (x*3.6, 0, w*3.6, h), fn) for n, x, w, _, h, _, fn in ROWS]
OUT = os.path.join(HERE, "..", "assets"); os.makedirs(OUT, exist_ok=True)
def still(d, strip=True):
    """Same picture without motion. A reduced-motion rule inside an SVG has no effect through <img>, so the README serves these."""
    d = d.replace("@media(prefers-reduced-motion:reduce){*{animation:none!important}}", "")
    if not strip: return d
    d = re.sub(r"<animate[^>]*/>", "", d); d = re.sub(r"@keyframes \w+\{(?:[^{}]*\{[^{}]*\})*\}", "", d)
    return re.sub(r"\.a\d+\{\}", "", re.sub(r"animation:[^;}]*", "", d))
if __name__ == "__main__":
    for lst, suf in ((SL, ""), (PH, "-phone")):
        tot = 0
        for nme, box, fn in lst:
            if sys.argv[1:] and nme not in sys.argv[1:]: continue
            for t in (DAY, NIGHT):
                S = Scene(t, box); fn(S); d = S.svg(); open(os.path.join(OUT, f"{nme}{suf}-{t['name']}.svg"), "w").write(d)
                still(d) != still(d, False) and open(os.path.join(OUT, f"{nme}{suf}-{t['name']}-still.svg"), "w").write(still(d))
            tot += len(d); print(f"{nme+suf:18}{len(d)/1024:6.1f} KB")
        print("view", round(tot/1024), "KB")
