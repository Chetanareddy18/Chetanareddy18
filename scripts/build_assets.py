"""Builds the animated SVG assets for the GitHub profile README.

Run:  python scripts/build_assets.py   (writes into assets/)
All text lives in this file, so edit here and re-run instead of hand-editing SVGs.
"""
import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

BG = "#0A0E1A"
PANEL = "#0E1424"
LINE = "#1E2740"
TEXT = "#E6EDF3"
SOFT = "#B4BECD"
MUTED = "#7D8799"
VIOLET = "#A78BFA"
CYAN = "#22D3EE"
PINK = "#F472B6"
AMBER = "#FBBF24"
GREEN = "#34D399"
BLUE = "#60A5FA"
ORANGE = "#FB923C"

SANS = "'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'Fira Code', 'Cascadia Code', Consolas, Menlo, monospace"


def e(s):
    return escape(str(s))


def mono_w(text, size, spacing=0.0):
    return len(text) * (size * 0.6 + spacing)


def save(name, body, w, h, title):
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{e(title)}">\n<title>{e(title)}</title>\n{body}\n</svg>\n'
    )
    (OUT / name).write_text(svg, encoding="utf-8")
    print("wrote", name)


def chip(x, y, label, color, size=12, pad=10, h=26, fill_op=0.12):
    w = mono_w(label, size, 0.6) + pad * 2
    return (
        f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{color}" fill-opacity="{fill_op}" '
        f'stroke="{color}" stroke-opacity="0.45"/>'
        f'<text x="{x + w/2:.1f}" y="{y + h/2 + size*0.36:.1f}" text-anchor="middle" font-family="{MONO}" '
        f'font-size="{size}" letter-spacing="0.6" fill="{color}">{e(label)}</text>'
    ), w


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1280, 420
    random.seed(7)
    p = [f"""<defs>
  <linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{VIOLET}"/><stop offset="0.5" stop-color="{PINK}"/><stop offset="1" stop-color="{CYAN}"/>
  </linearGradient>
  <radialGradient id="glowA"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0.45"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
  <radialGradient id="glowB"><stop offset="0" stop-color="{CYAN}" stop-opacity="0.32"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
  <radialGradient id="glowC"><stop offset="0" stop-color="{PINK}" stop-opacity="0.25"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#18213A" stroke-width="1"/></pattern>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="26"/></clipPath>
  <style>
    .w {{ opacity: 0; animation: cycle 12s infinite; }}
    .w1 {{ animation-delay: 0s; }} .w2 {{ animation-delay: 3s; }} .w3 {{ animation-delay: 6s; }} .w4 {{ animation-delay: 9s; }}
    @keyframes cycle {{ 0% {{opacity:0; transform: translateY(10px);}} 4% {{opacity:1; transform: translateY(0);}}
      22% {{opacity:1; transform: translateY(0);}} 26% {{opacity:0; transform: translateY(-10px);}} 100% {{opacity:0;}} }}
    .rise {{ opacity: 0; animation: rise 0.9s ease-out forwards; }}
    @keyframes rise {{ from {{opacity:0; transform: translateY(14px);}} to {{opacity:1; transform: translateY(0);}} }}
    .blink {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
  </style>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.7"/>
  <circle cx="180" cy="60" r="330" fill="url(#glowA)">
    <animateTransform attributeName="transform" type="translate" values="0 0;70 40;0 0" dur="14s" repeatCount="indefinite"/></circle>
  <circle cx="1120" cy="380" r="330" fill="url(#glowB)">
    <animateTransform attributeName="transform" type="translate" values="0 0;-80 -30;0 0" dur="16s" repeatCount="indefinite"/></circle>
  <circle cx="760" cy="-40" r="240" fill="url(#glowC)">
    <animateTransform attributeName="transform" type="translate" values="0 0;-40 60;0 0" dur="18s" repeatCount="indefinite"/></circle>
"""]
    # neural network
    layers_x = [850, 950, 1050, 1150]
    counts = [4, 6, 6, 3]
    nodes = []
    for lx, c in zip(layers_x, counts):
        span = 250
        top = 210 - span / 2
        nodes.append([(lx, top + span * (i + 0.5) / c) for i in range(c)])
    edges = []
    for a, b in zip(nodes, nodes[1:]):
        for n1 in a:
            for n2 in b:
                edges.append((n1, n2))
    p.append('<g stroke="#2A3557" stroke-width="1">')
    for (x1, y1), (x2, y2) in edges:
        p.append(f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}"/>')
    p.append("</g>")
    colors = [VIOLET, PINK, CYAN, AMBER]
    for k, ((x1, y1), (x2, y2)) in enumerate(random.sample(edges, 26)):
        col = random.choice(colors)
        dur = random.uniform(1.6, 3.2)
        beg = random.uniform(0, 3)
        p.append(
            f'<circle r="2.8" fill="{col}" opacity="0"><animateMotion dur="{dur:.2f}s" begin="{beg:.2f}s" '
            f'repeatCount="indefinite" path="M{x1},{y1:.1f} L{x2},{y2:.1f}"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" dur="{dur:.2f}s" begin="{beg:.2f}s" repeatCount="indefinite"/></circle>'
        )
    for li, layer in enumerate(nodes):
        for ni, (x, y) in enumerate(layer):
            col = colors[li]
            d = (li * 0.4 + ni * 0.23) % 2.4
            p.append(
                f'<circle cx="{x}" cy="{y:.1f}" r="11" fill="{col}" opacity="0.12">'
                f'<animate attributeName="r" values="9;15;9" dur="2.4s" begin="{d:.2f}s" repeatCount="indefinite"/></circle>'
                f'<circle cx="{x}" cy="{y:.1f}" r="6.5" fill="{BG}" stroke="{col}" stroke-width="2.2"/>'
            )
    p.append(f'<text x="1000" y="372" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}" letter-spacing="3">INPUT → REASON → ACT → EXPLAIN</text>')

    # text block
    p.append(f"""
  <g class="rise" style="animation-delay:0.1s"><text x="64" y="104" font-family="{MONO}" font-size="16" letter-spacing="4" fill="{CYAN}">// HELLO WORLD, I'M</text></g>
  <g class="rise" style="animation-delay:0.3s"><text x="60" y="176" font-family="{SANS}" font-size="66" font-weight="800" fill="{TEXT}" letter-spacing="-1">Palla Chetana Reddy</text></g>
  <rect x="64" y="196" height="5" rx="2.5" fill="url(#g)" width="0"><animate attributeName="width" from="0" to="380" dur="1.2s" begin="0.6s" fill="freeze"/></rect>
  <g class="rise" style="animation-delay:0.7s"><text x="64" y="254" font-family="{SANS}" font-size="27" fill="{SOFT}">I build</text></g>
  <g font-family="{SANS}" font-size="27" font-weight="700" fill="url(#g)">
    <text class="w w1" x="168" y="254">agents that explain their decisions</text>
    <text class="w w2" x="168" y="254">causal ML that finds the root cause</text>
    <text class="w w3" x="168" y="254">AI for incident response</text>
    <text class="w w4" x="168" y="254">data pipelines end to end</text>
  </g>
""")
    x = 64
    chips = [("AI / ML ENGINEER", VIOLET), ("DATA SCIENTIST", PINK), ("GENAI ENGINEER", CYAN), ("FOUNDER · ORONZO LLP", AMBER)]
    p.append('<g class="rise" style="animation-delay:1.0s">')
    for label, col in chips:
        s, w = chip(x, 290, label, col, size=13, pad=14, h=32)
        p.append(s)
        x += w + 12
    p.append("</g>")
    p.append(
        f'<g class="rise" style="animation-delay:1.3s"><text x="64" y="364" font-family="{MONO}" font-size="14" fill="{MUTED}">'
        f'B.Tech CSE (Data Science) · Woxsen University \'27  ·  Hyderabad, India'
        f'<tspan class="blink" fill="{CYAN}"> ▌</tspan></text></g>'
    )
    p.append(f'</g><rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="26" fill="none" stroke="{LINE}"/>')
    save("hero.svg", "\n".join(p), W, H,
         "Palla Chetana Reddy: AI/ML Engineer, Data Scientist, GenAI Engineer, Founder of Oronzo LLP")


# ---------------------------------------------------------------- section header
def header(slug, num, title, sub, color):
    W, H = 1280, 76
    body = f"""<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>
<style>.sweep {{ animation: sw 3.5s ease-in-out infinite; }} @keyframes sw {{ 0% {{ transform: translateX(-200px); opacity:0 }} 30% {{opacity:1}} 100% {{ transform: translateX(1280px); opacity:0 }} }}</style></defs>
<text x="2" y="44" font-family="{MONO}" font-size="20" font-weight="700" fill="{color}">{e(num)}</text>
<text x="52" y="44" font-family="{SANS}" font-size="30" font-weight="800" fill="#8B95A7" letter-spacing="0.5">{e(title)}</text>
<text x="1278" y="44" text-anchor="end" font-family="{MONO}" font-size="13" fill="#8B95A7" letter-spacing="2">{e(sub)}</text>
<rect x="2" y="62" width="1276" height="2" fill="url(#l)" opacity="0.8"/>
<rect class="sweep" x="0" y="61" width="160" height="4" rx="2" fill="{color}"/>"""
    save(f"h-{slug}.svg", body, W, H, f"{num} {title}")


# ---------------------------------------------------------------- about terminal
def about():
    W = 1280
    K, S, N, C, P = PINK, GREEN, AMBER, MUTED, SOFT
    lines = [
        [("{", P)],
        [('  "name"', K), (": ", P), ('"Palla Chetana Reddy"', S), (",", P)],
        [('  "roles"', K), (": [", P), ('"AI/ML Engineer"', S), (", ", P), ('"Data Scientist"', S), (", ", P), ('"GenAI Engineer"', S), ("],", P)],
        [('  "education"', K), (": ", P), ('"B.Tech CSE (Data Science), Woxsen University, 2023-27"', S), (",", P)],
        [('  "cgpa"', K), (": ", P), ("9.63", N), (",", P), ("   // Gold Medal for Academic Performance", C)],
        [('  "now"', K), (": ", P), ('"Founder, Oronzo LLP  +  Product & Systems Engineering Intern"', S), (",", P)],
        [('  "i_build"', K), (": ", P), ('"agents that cite their sources, show their reasoning,"', S)],
        [("             ", P), ('" and hand off to a human when they are not sure"', S), (",", P)],
        [('  "deep_into"', K), (": [", P), ('"causal inference"', S), (", ", P), ('"agentic RAG"', S), (", ", P), ('"LLM security"', S), (", ", P), ('"MLOps"', S), ("],", P)],
        [('  "domains"', K), (": [", P), ('"healthcare"', S), (", ", P), ('"fintech"', S), (", ", P), ('"incident ops"', S), (", ", P), ('"supply chain"', S), ("],", P)],
        [('  "operating_system"', K), (": ", P), ('"Curiosity → Clarity → Confidence → Consistency"', S)],
        [("}", P)],
    ]
    top = 64
    lh = 29
    H = top + 40 + lh * (len(lines) + 1) + 30
    p = [f"""<defs><style>
  .ln {{ opacity: 0; animation: show 0.35s ease-out forwards; }}
  @keyframes show {{ from {{opacity:0; transform: translateX(-8px);}} to {{opacity:1; transform: translateX(0);}} }}
  .cur {{ animation: blink 1s steps(1) infinite; }} @keyframes blink {{ 50% {{ opacity: 0; }} }}
  .typed {{ animation: type 1.1s steps(22) forwards; }} @keyframes type {{ from {{ width: 0 }} to {{ width: 330px }} }}
</style>
<clipPath id="typeclip"><rect class="typed" x="88" y="{top+14}" height="30" width="0"/></clipPath></defs>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="{PANEL}" stroke="{LINE}"/>
<rect x="0.5" y="0.5" width="{W-1}" height="44" rx="18" fill="#121A2E"/><rect x="0.5" y="30" width="{W-1}" height="15" fill="#121A2E"/>
<circle cx="28" cy="22" r="6.5" fill="#FF5F57"/><circle cx="50" cy="22" r="6.5" fill="#FEBC2E"/><circle cx="72" cy="22" r="6.5" fill="#28C840"/>
<text x="{W/2}" y="27" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">chetana@oronzo: ~/about</text>
<g font-family="{MONO}" font-size="17">
<text x="36" y="{top+36}" fill="{GREEN}">➜</text><text x="58" y="{top+36}" fill="{CYAN}">~</text>
<text x="88" y="{top+36}" fill="{TEXT}" clip-path="url(#typeclip)">cat about_me.json</text>
"""]
    for i, segs in enumerate(lines):
        y = top + 36 + lh * (i + 1) + 8
        delay = 1.2 + i * 0.16
        tsp = "".join(f'<tspan fill="{c}">{e(t)}</tspan>' for t, c in segs)
        p.append(f'<text class="ln" style="animation-delay:{delay:.2f}s" x="36" y="{y}" xml:space="preserve">{tsp}</text>')
    y = top + 36 + lh * (len(lines) + 1) + 8
    d = 1.2 + len(lines) * 0.16
    p.append(f'<g class="ln" style="animation-delay:{d:.2f}s"><text x="36" y="{y}" fill="{GREEN}">➜</text><text x="58" y="{y}" fill="{CYAN}">~</text>'
             f'<rect class="cur" x="88" y="{y-15}" width="10" height="19" fill="{CYAN}"/></g>')
    p.append("</g>")
    save("about.svg", "\n".join(p), W, H, "About Palla Chetana Reddy")


# ---------------------------------------------------------------- highlight tiles
def highlights():
    W, H = 1280, 200
    tiles = [
        ("1st", "Nasiko Build-A-Thon 2026", "Online Edition · Team Compact", AMBER),
        ("Top 49", "Secure AI Hackathon", "IIT Madras × BITS Goa (MeitY)", PINK),
        ("9.63", "CGPA · Gold Medal", "for Academic Performance, Woxsen", VIOLET),
        ("Top 2%", "NPTEL Elite", "IIT Guwahati · scored 87%", CYAN),
    ]
    tw, gap = 308, 16
    p = ["""<defs><style>
  .t { opacity: 0; animation: up 0.8s cubic-bezier(.2,.8,.2,1) forwards; }
  @keyframes up { from { opacity:0; transform: translateY(18px);} to { opacity:1; transform: translateY(0);} }
  .shine { animation: shine 4.5s ease-in-out infinite; }
  @keyframes shine { 0% { transform: translateX(-120px);} 60%,100% { transform: translateX(440px);} }
</style>
<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.07"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>"""]
    for i, (_, _, _, col) in enumerate(tiles):
        p.append(f'<linearGradient id="n{i}" x1="0" x2="1"><stop offset="0" stop-color="{col}"/><stop offset="1" stop-color="{TEXT}"/></linearGradient>'
                 f'<clipPath id="c{i}"><rect x="{i*(tw+gap)}" y="0" width="{tw}" height="{H}" rx="18"/></clipPath>')
    p.append("</defs>")
    for i, (big, label, sub, col) in enumerate(tiles):
        x = i * (tw + gap)
        p.append(f"""<g class="t" style="animation-delay:{0.15*i:.2f}s">
  <rect x="{x+0.5}" y="0.5" width="{tw-1}" height="{H-1}" rx="18" fill="{PANEL}" stroke="{col}" stroke-opacity="0.35"/>
  <rect x="{x}" y="0" width="{tw}" height="4" rx="2" fill="{col}" clip-path="url(#c{i})"/>
  <g clip-path="url(#c{i})"><rect class="shine" style="animation-delay:{0.6*i:.1f}s" x="{x-120}" y="0" width="120" height="{H}" fill="url(#sh)"/></g>
  <text x="{x+28}" y="92" font-family="{SANS}" font-size="58" font-weight="800" fill="url(#n{i})">{e(big)}</text>
  <text x="{x+28}" y="136" font-family="{SANS}" font-size="18" font-weight="700" fill="{TEXT}">{e(label)}</text>
  <text x="{x+28}" y="164" font-family="{MONO}" font-size="12.5" fill="{MUTED}">{e(sub)}</text>
</g>""")
    save("highlights.svg", "\n".join(p), W, H, "Highlights: 1st place Nasiko Build-A-Thon 2026, Top 49 Secure AI Hackathon, CGPA 9.63 Gold Medal, NPTEL Elite Top 2%")


# ---------------------------------------------------------------- project cards
PROJECTS = [
    dict(slug="triagex", color=CYAN, cat="INCIDENT MANAGEMENT · FULL STACK + ML", title="TriageX",
         tag=["Incident desk that suggests priority while you type, escalates",
              "before an SLA breach, and hash-chains every change (SHA-256)."],
         stats=[("0.786 AUC", "SLA-breach model, 24,918 real incidents"),
                ("0.378 F1", "priority model vs 0.244 baseline"),
                ("89 tests", "65 server + 24 ML, CI green")],
         chips=["React", "TypeScript", "MongoDB", "Socket.IO", "FastAPI"], foot="view repo →"),
    dict(slug="kairos", color=VIOLET, cat="AUTONOMOUS CAUSAL BI AGENT", title="KAIROS",
         tag=["Five agents watch business metrics every 15 minutes, find the",
              "causal root of an anomaly and explain it in plain English."],
         stats=[("11 / 12", "true causal edges found, 0 false (F1 0.96)"),
                ("6 sources", "SQL, SFTP/FTP, files, REST, Sheets, push"),
                ("verified", "every number in the LLM report is checked")],
         chips=["DYNOTEARS", "Prophet", "DuckDB", "LLM", "React"], foot="view repo →"),
    dict(slug="precedent", color=GREEN, cat="AGENT MEMORY · ACCOUNTS PAYABLE", title="Precedent",
         tag=["Invoice-exception agent that resolves repeats the way your AP",
              "team did last time, and cites that precedent."],
         stats=[("3-way match", "rules engine measures every exception"),
                ("≥ 0.75", "confidence + same-vendor precedent to act alone"),
                ("fraud stop", "bank-detail changes always go to a human")],
         chips=["Hindsight memory", "FastAPI", "OpenAI API", "pytest"], foot="view repo →"),
    dict(slug="lextrace", color=BLUE, cat="AGENTIC RAG · LEGAL DOCUMENTS", title="LexTrace",
         tag=["Ask questions of legal PDFs and get a cited answer, with the",
              "full reasoning trace from three cooperating agents."],
         stats=[("3 agents", "Planner → Researcher → Reviewer"),
                ("cited", "answers grounded in retrieved passages"),
                ("1 env var", "swap FAISS for Pinecone")],
         chips=["LangGraph", "FastAPI", "Streamlit", "FAISS", "Docker"], foot="view repo →"),
    dict(slug="compact", color=AMBER, cat="LLM TOOLING · OPEN SOURCE", title="Compact Tool Schemas", award="1ST PLACE",
         tag=["Compact encoding of LLM tool definitions for the Nasiko agent",
              "runtime: fewer prompt tokens, same tool-call accuracy."],
         stats=[("57% fewer", "tokens on tool definitions"),
                ("15 / 15", "clean decodes across 5 open models"),
                ("Team Compact", "1st, Nasiko Build-A-Thon 2026 (online)")],
         chips=["LLM tool calling", "token budgets", "PR #232"], foot="view PR →"),
    dict(slug="shadowai", color=PINK, cat="LLM SECURITY GATEWAY", title="Shadow AI",
         tag=["Sits between users and any LLM: blocks prompt injection, scans",
              "for PII and secrets, and enforces per-organisation policy."],
         stats=[("20+ rules", "+ TF-IDF/LogReg semantic injection model"),
                ("anomaly", "IsolationForest per-user behaviour baseline"),
                ("live feed", "React 19 admin portal over SSE")],
         chips=["FastAPI", "scikit-learn", "React", "PostgreSQL"], foot="view repo →"),
    dict(slug="incidentops", color=ORANGE, cat="OPENENV BENCHMARK · AI AGENTS", title="IncidentOps",
         tag=["A benchmark where AI agents triage, diagnose and fix simulated",
              "fintech production outages, scored by deterministic graders."],
         stats=[("5 scenarios", "13 typed actions per episode"),
                ("11 endpoints", "plug in any LLM or RL agent over REST"),
                ("90 tests", "all passing, Dockerised")],
         chips=["OpenEnv", "FastAPI", "Pydantic", "Docker"], foot="view repo →"),
    dict(slug="drift", color=GREEN, cat="RESEARCH · DEEP REINFORCEMENT LEARNING", title="DRIFT",
         tag=["A regime-informed, friction-aware reward for deep RL trading",
              "agents, built to neither overtrade nor freeze."],
         stats=[("test once", "held-out set touched a single time, logged"),
                ("IQM + CI", "results reported across seeds"),
                ("3 papers", "project report, IEEE and APA drafts")],
         chips=["Gymnasium", "Stable-Baselines3", "HMM regimes"], foot="private research repo"),
]


def card(pr):
    W, H = 620, 330
    col = pr["color"]
    p = [f"""<defs>
  <radialGradient id="gl" cx="1" cy="0" r="1"><stop offset="0" stop-color="{col}" stop-opacity="0.22"/><stop offset="0.6" stop-color="{col}" stop-opacity="0"/></radialGradient>
  <linearGradient id="tg" x1="0" x2="1"><stop offset="0" stop-color="{TEXT}"/><stop offset="1" stop-color="{col}"/></linearGradient>
  <clipPath id="cc"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <style>.run {{ stroke-dasharray: 140 1760; animation: run 6s linear infinite; }} @keyframes run {{ to {{ stroke-dashoffset: -1900; }} }}
  .pulse {{ animation: pulse 2s ease-in-out infinite; }} @keyframes pulse {{ 50% {{ opacity: .35; }} }}</style>
</defs>
<g clip-path="url(#cc)"><rect width="{W}" height="{H}" fill="{PANEL}"/><rect width="{W}" height="{H}" fill="url(#gl)"/></g>
<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="20" fill="none" stroke="{LINE}" stroke-width="1.5"/>
<rect class="run" x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="20" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round"/>
<circle class="pulse" cx="34" cy="40" r="5" fill="{col}"/>
<text x="48" y="45" font-family="{MONO}" font-size="12" letter-spacing="1.6" fill="{col}">{e(pr['cat'])}</text>
<text x="28" y="92" font-family="{SANS}" font-size="32" font-weight="800" fill="url(#tg)">{e(pr['title'])}</text>
"""]
    if pr.get("award"):
        s, w = chip(W - 28 - (mono_w(pr["award"], 12, 0.6) + 24), 25, pr["award"], AMBER, size=12, pad=12, h=26, fill_op=0.2)
        p.append(s)
    for i, line in enumerate(pr["tag"]):
        p.append(f'<text x="28" y="{124 + i*22}" font-family="{SANS}" font-size="15.5" fill="{SOFT}">{e(line)}</text>')
    for i, (big, small) in enumerate(pr["stats"]):
        y = 190 + i * 30
        p.append(f'<rect x="28" y="{y-14}" width="3" height="18" rx="1.5" fill="{col}"/>'
                 f'<text x="42" y="{y}" font-family="{MONO}" font-size="15" font-weight="700" fill="{col}">{e(big)}</text>'
                 f'<text x="{42 + mono_w(big, 15) + 12:.0f}" y="{y}" font-family="{SANS}" font-size="14.5" fill="{SOFT}">{e(small)}</text>')
    x = 28
    for c in pr["chips"]:
        s, w = chip(x, 280, c, MUTED, size=11.5, pad=9, h=24, fill_op=0.08)
        p.append(s.replace(f'fill="{MUTED}" fill-opacity', f'fill="#9AA4B5" fill-opacity').replace(f'fill="{MUTED}">', 'fill="#AEB7C6">'))
        x += w + 8
    p.append(f'<text x="{W-28}" y="297" text-anchor="end" font-family="{MONO}" font-size="12" fill="{col}">{e(pr["foot"])}</text>')
    save(f"card-{pr['slug']}.svg", "\n".join(p), W, H, f"{pr['title']}: {' '.join(pr['tag'])}")


# ---------------------------------------------------------------- experience timeline
def timeline():
    W = 1280
    items = [
        ("APR 2026 — NOW", "Product Management & Systems Engineering Intern", "Oronzo LLP", VIOLET,
         ["Reviewed and merged 308 pull requests across the product repositories.",
          "Owned functional, unit, white-box and black-box testing before releases."]),
        ("20 AUG 2026", "Invited Speaker, Initium 2026", "Apollo Institute of Hospital Administration", PINK,
         ["45-minute guest session."]),
        ("APR — JUN 2026", "AI/ML & Data Engineering Intern", "Apollo Hospitals, Hyderabad", CYAN,
         ["Published a simulated ICU vitals dataset on Kaggle: 383,540 records, 500 patients, 170+ downloads.",
          "Built an InfluxDB pipeline (61,930 rows, 19 SQL queries); causal ML recovered the true effect (-0.46 vs -0.51 days)."]),
        ("APR — MAY 2025", "AI Development Intern", "Quad One", AMBER,
         ["Built an AI chatbot and supported AI-agent and healthcare-analytics dashboard work."]),
        ("2023 — 2027", "B.Tech CSE (Data Science)", "Woxsen University", GREEN,
         ["CGPA 9.63 · Gold Medal for Academic Performance."]),
    ]
    y0 = 30
    heights = [70 + 26 * len(it[4]) for it in items]
    H = y0 + sum(heights) + 10
    p = [f"""<defs><linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{VIOLET}"/><stop offset="0.5" stop-color="{CYAN}"/><stop offset="1" stop-color="{GREEN}"/></linearGradient>
<style>.it {{ opacity:0; animation: in .7s ease-out forwards; }} @keyframes in {{ from {{opacity:0; transform: translateX(-16px);}} to {{opacity:1; transform: translateX(0);}} }}
.ring {{ animation: ring 2.4s ease-out infinite; transform-box: fill-box; transform-origin: center; }} @keyframes ring {{ 0% {{ transform: scale(.6); opacity:.9 }} 100% {{ transform: scale(2.2); opacity:0 }} }}</style></defs>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="{PANEL}" stroke="{LINE}"/>
<line x1="236" y1="{y0+10}" x2="236" y2="{H-40}" stroke="url(#v)" stroke-width="2.5"/>"""]
    y = y0
    for i, (date, role, org, col, lines) in enumerate(items):
        cy = y + 30
        p.append(f'<g class="it" style="animation-delay:{0.2*i:.1f}s">'
                 f'<text x="208" y="{cy+5}" text-anchor="end" font-family="{MONO}" font-size="13" letter-spacing="1" fill="{col}">{e(date)}</text>'
                 f'<circle class="ring" cx="236" cy="{cy}" r="8" fill="none" stroke="{col}" stroke-width="2" style="animation-delay:{0.4*i:.1f}s"/>'
                 f'<circle cx="236" cy="{cy}" r="7" fill="{BG}" stroke="{col}" stroke-width="3"/>'
                 f'<text x="268" y="{cy+7}" font-family="{SANS}" font-size="21" font-weight="700" fill="{TEXT}">{e(role)}'
                 f'<tspan font-weight="400" fill="{col}">  @ {e(org)}</tspan></text>')
        for j, ln in enumerate(lines):
            p.append(f'<text x="268" y="{cy + 38 + 26*j}" font-family="{SANS}" font-size="15.5" fill="{SOFT}">{e(ln)}</text>')
        p.append("</g>")
        y += heights[i]
    save("experience.svg", "\n".join(p), W, H, "Experience: Oronzo LLP, Apollo Hospitals, Initium 2026 speaker, Quad One, Woxsen University")


# ---------------------------------------------------------------- toolbox
def toolbox():
    W = 1280
    groups = [
        ("ML & DATA SCIENCE", VIOLET, ["scikit-learn", "XGBoost", "Causal ML", "Prophet", "OpenCV", "SHAP", "pandas", "NumPy", "hypothesis testing"]),
        ("GENAI & AGENTS", PINK, ["LangGraph", "LangChain", "RAG", "FAISS", "Pinecone", "Hugging Face", "Ollama", "agent memory", "LLM evals"]),
        ("DATA ENGINEERING", CYAN, ["SQL", "PostgreSQL", "MongoDB", "DuckDB", "InfluxDB", "ETL", "star schemas", "Power BI", "Streamlit"]),
        ("SOFTWARE & OPS", AMBER, ["Python", "Java", "TypeScript", "React", "Node.js", "FastAPI", "Flask", "Docker", "GitHub Actions", "Linux"]),
    ]
    lab_w = 230
    row_h = 38
    rows = []
    for name, col, items in groups:
        lines, x = [[]], 0
        for it in items:
            w = mono_w(it, 13, 0.6) + 24
            if x + w > W - lab_w - 40:
                lines.append([])
                x = 0
            lines[-1].append(it)
            x += w + 10
        rows.append((name, col, lines))
    H = 28 + sum(len(r[2]) * row_h + 22 for r in rows) + 10
    p = [f"""<defs><style>.g {{ opacity:0; animation: in .6s ease-out forwards; }} @keyframes in {{ from {{opacity:0; transform: translateY(10px);}} to {{opacity:1; transform: translateY(0);}} }}</style></defs>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="{PANEL}" stroke="{LINE}"/>"""]
    y = 28
    for gi, (name, col, lines) in enumerate(rows):
        p.append(f'<g class="g" style="animation-delay:{0.15*gi:.2f}s">')
        p.append(f'<circle cx="34" cy="{y+15}" r="5" fill="{col}"/><text x="48" y="{y+20}" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="1.5" fill="{col}">{e(name)}</text>')
        for li, ln in enumerate(lines):
            x = lab_w
            for it in ln:
                s, w = chip(x, y + li * row_h, it, col, size=13, pad=12, h=30, fill_op=0.1)
                p.append(s)
                x += w + 10
        p.append("</g>")
        y += len(lines) * row_h + 22
    save("toolbox.svg", "\n".join(p), W, H, "Toolbox: ML and data science, GenAI and agents, data engineering, software and ops")


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1280, 190
    def wave(amp, base, phase):
        pts = []
        for i in range(0, 2 * W + 1, 20):
            pts.append(f"{i},{base + amp * math.sin(i / W * 4 * math.pi + phase):.1f}")
        return "M0," + str(H) + " L" + " L".join(pts) + f" L{2*W},{H} Z"
    body = f"""<defs><linearGradient id="f" x1="0" x2="1"><stop offset="0" stop-color="{VIOLET}"/><stop offset="0.5" stop-color="{PINK}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{BG}"/>
<path d="{wave(14, 120, 0)}" fill="url(#f)" opacity="0.18"><animateTransform attributeName="transform" type="translate" from="0 0" to="-{W} 0" dur="14s" repeatCount="indefinite"/></path>
<path d="{wave(10, 140, 1.7)}" fill="url(#f)" opacity="0.28"><animateTransform attributeName="transform" type="translate" from="-{W} 0" to="0 0" dur="10s" repeatCount="indefinite"/></path>
<path d="{wave(8, 160, 3.1)}" fill="url(#f)" opacity="0.5"><animateTransform attributeName="transform" type="translate" from="0 0" to="-{W} 0" dur="7s" repeatCount="indefinite"/></path></g>
<text x="{W/2}" y="64" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="700" fill="{TEXT}">Curiosity → Clarity → Confidence → Consistency</text>
<text x="{W/2}" y="96" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{MUTED}">THANKS FOR SCROLLING · LET'S BUILD SOMETHING THAT MATTERS</text>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="22" fill="none" stroke="{LINE}"/>"""
    save("footer.svg", body, W, H, "Curiosity, Clarity, Confidence, Consistency. Thanks for scrolling.")


if __name__ == "__main__":
    hero()
    about()
    highlights()
    for pr in PROJECTS:
        card(pr)
    timeline()
    toolbox()
    footer()
    for slug, num, title, sub, col in [
        ("about", "01", "About", "WHO I AM", VIOLET),
        ("wins", "02", "Highlights", "THE SHORT VERSION", AMBER),
        ("work", "03", "Featured Work", "CLICK A CARD TO OPEN IT", PINK),
        ("more", "04", "More Builds", "ML · DATA · SECURITY · VISION", CYAN),
        ("exp", "05", "Experience", "WHERE I'VE WORKED", GREEN),
        ("tools", "06", "Toolbox", "WHAT I WORK WITH", BLUE),
        ("certs", "07", "Certifications & Awards", "KEEP LEARNING", ORANGE),
        ("connect", "08", "Let's Connect", "OPEN TO AI/ML & DATA ROLES", VIOLET),
    ]:
        header(slug, num, title, sub, col)
