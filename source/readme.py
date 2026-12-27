"""Writes ../README.md from the slices in build.py."""
import os
from build import ROWS
G = "https://github.com/TueJon/"; H = "https://help.planradar.com/en/"
MAIL = "mailto:contact@jonastuechler.at"
L = {"talk": ("https://jonastuechler.at", "Jonas Tüchler, AI Feature Coordinator at PlanRadar, co-founder of TWB-Digital, Austria. A harbour seen from straight above, with the words: I talk. The letters are quays that get loud and quiet. The full stop is a red dot, and its shadow is a man with a hat and a megaphone. The red dot is me."),
 "speak": (G+"speak", "Speak. Talk, and the text is at your cursor. Dictation for GNOME on Linux."),
 "buddy": (G+"buddy", "Buddy. Say it, and it clicks and types. For Ubuntu 26.04, with an OpenAI key."),
 "meetingrec": (G+"meetingrec", "meetingrec records meetings on Linux, writes the minutes and checks them against the transcript."),
 "work": ("https://github.com/TueJon?tab=repositories", "Agents work. The letters are stacked from containers, and yellow boats never stop between them. The full stop is a red parasol with somebody in a deck chair under it."),
 "agentdock": (G+"agentdock", "agentdock. One agent, several docks. The closed one stays closed."),
 "webmcpify": (G+"webmcpify", "webmcpify. Web apps get functions that agents can call, such as add_to_cart(). WebMCP is early."),
 "tjorch": (G+"tjorch", "I decide. The dot on the i is a red lighthouse, and the yellow boats wait. The dot moves to the end of the sentence, the light comes on, the boats go. TJorch runs many coding agents and calls me only when a decision is mine."),
 "build": ("https://www.planradar.com", "We build. At PlanRadar: software for construction and real estate. Many helmets, one of them is red."),
 "assistant": (H+"use-the-ai-assistant/", "AI Assistant: architecture and implementation of its multi-step tool loop."),
 "agents": (H+"create-manage-your-ai-agents/", "AI Agents: web frontend and release integration for V1, coordination, review and QA for V2."),
 "mcp": (H+"connect-your-ai-app-to-planradar/", "MCP: tool development, integration with external AI apps, end-to-end evaluations."),
 "twb": ("https://twb-digital.at", "TWB-Digital, my other building site: AI agents, workflow automation, custom software, websites."),
 "web": ("https://jonastuechler.at", "Website: jonastuechler.at"), "linkedin": ("https://linkedin.com/in/jonas-tuechler", "LinkedIn: jonas-tuechler"), "mail": (MAIL, "Mail: contact@jonastuechler.at, in German or English.")}
# phones, and the narrow column beside the sidebar; in between the column is wide again
P, D, R = ("(max-width: 767px)", "(min-width: 1012px) and (max-width: 1099px)"), "(prefers-color-scheme: dark)", "(prefers-reduced-motion: reduce)"
def pic(n, w):
    has = lambda f: os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f)); href, alt = L[n]; s = ""
    for ph in (1, 0):
        for dk in (1, 0):
            for st in (1, 0):
                m = [q for q, on in ((P, ph), (D, dk), (R, st)) if on]
                f = f'assets/{n}{"-phone" if ph else ""}-{"night" if dk else "day"}{"-still" if st else ""}.svg'
                if m and has(f): s += f'<source media="{", ".join(" and ".join([q] + [z for z in m if z != P]) for q in P) if ph else " and ".join(m)}" srcset="{f}">'
    return f'<a href="{href}"><picture>{s}<img align="top" width="{w}%" alt="{alt}" src="assets/{n}-day.svg"></picture></a>'
a = lambda u, t: f'<a href="{u}">{t}</a>'
TEXT = f"""<details>
<summary>Plain text</summary>

**I talk. Agents work. I decide.** I am Jonas Tüchler, a developer from Austria. I work with Claude Code and Codex every day.

**I talk**
- [Speak]({G}speak): talk, and the text is at your cursor. Dictation for GNOME on Linux.
- [Buddy]({G}buddy): say it, and it clicks and types. It asks before it sends, buys or deletes something, but it can miss one. For Ubuntu 26.04, with an OpenAI key.
- [meetingrec]({G}meetingrec): records meetings on Linux, writes the minutes and checks them against the transcript.

**Agents work**
- [agentdock]({G}agentdock): lets one agent move between workspaces. I choose which ones a session can attach. It is not a sandbox.
- [webmcpify]({G}webmcpify): gives web apps functions that agents can call. WebMCP is early. More at [webmcpify.at](https://webmcpify.at).

**I decide**
- [TJorch]({G}tjorch): runs many coding agents and calls me only when a decision is mine.

**We build**
- AI Feature Coordinator at [PlanRadar](https://www.planradar.com), software for construction and real estate. My part in the public features:
  - [AI Assistant]({L["assistant"][0]}): architecture and implementation of the assistant's multi-step tool loop
  - [AI Agents]({L["agents"][0]}): web frontend and release integration for V1; coordination, review and QA for V2
  - [MCP]({L["mcp"][0]}): MCP tool development, integration with external AI apps, end-to-end evaluations
- Co-founder of [TWB-Digital](https://twb-digital.at): AI agents, workflow automation, custom software, websites.

**Write to me** in German or English: [jonastuechler.at](https://jonastuechler.at), [LinkedIn](https://linkedin.com/in/jonas-tuechler), [contact@jonastuechler.at]({MAIL})

</details>
"""
if __name__ == "__main__":
    o = "<p>" + "".join(pic(n, w) for n, x, w, *_ in ROWS) + "</p>\n\n" + TEXT
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "README.md"), "w").write(o); print(len(o))
