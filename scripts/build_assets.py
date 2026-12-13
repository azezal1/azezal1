#!/usr/bin/env python3
"""Generates every SVG used by the profile README.

    python scripts/build_assets.py

Edit the data near the top (ROLES, CHIPS, PROJECTS, SECTIONS), run it, commit
the assets/ folder. No dependencies beyond the standard library.

GitHub shows README images through <img>, so these SVGs cannot load web fonts
or run scripts. They use system font stacks, CSS keyframes and SMIL, and pin
monospace text with textLength so typed text and the caret line up on any OS.
"""
from __future__ import annotations

import html
import math
import re
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'Cascadia Mono', Consolas, Menlo, 'Liberation Mono', monospace"

BG0, BG1 = "#060912", "#0C1222"
LINE, TEXT, MUTED, DIM = "#1B2440", "#E6EDF7", "#8A97B1", "#4B5878"
CYAN, VIOLET, AMBER = "#22D3EE", "#A78BFA", "#FBBF24"
PINK, GREEN, BLUE = "#F472B6", "#34D399", "#60A5FA"
TEAL = "#2DD4BF"
SLOT_COLORS = [CYAN, VIOLET, AMBER, PINK, GREEN, BLUE, "#F87171", "#FB923C"]

# Darker twins for text on a white background (light-mode section titles).
ON_LIGHT = {CYAN: "#0891B2", VIOLET: "#7C3AED", AMBER: "#B45309",
            PINK: "#DB2777", GREEN: "#059669", BLUE: "#2563EB"}

# ── content ────────────────────────────────────────────────────────────────

NAME_FIRST, NAME_LAST = "Garv", "Kaushik"
TAGLINE = "I ship AI systems and full-stack products."
ROLES = [  # typed one after another in the header
    ("AI that turns manga into motion comics", VIOLET),
    ("RL agents that learn to trade", GREEN),
    ("live bus tracking for Indian cities", AMBER),
    ("ER triage that speaks 4 languages", PINK),
    ("collision-free radio schedules", CYAN),
    ("fixes for Rocket.Chat", BLUE),
]
CHIPS = [("AI / ML", VIOLET), ("FULL-STACK", CYAN), ("FLUTTER", AMBER), ("CIVIC TECH", GREEN)]

PROJECTS = [
    dict(slug="motioncomic-ai", title="MotionComic AI", label="GEN-AI · VISION · VOICE",
         accent=VIOLET, motif="panels", live=False,
         desc="Turns manga, manhwa and storyboards into narrated motion-comic "
              "videos. EasyOCR reads the panels, LLaVA understands each scene, "
              "Llama writes the script and Coqui TTS voices it.",
         stack=["Python", "FastAPI", "Ollama", "EasyOCR", "Coqui TTS"]),
    dict(slug="marketsense-rl", title="MarketSense RL", label="REINFORCEMENT LEARNING",
         accent=GREEN, motif="chart", live=False,
         desc="A Deep Q-Network agent that learns to trade from market data, "
              "explains each decision with SHAP and plugs into Angel One's "
              "broker API, with a React dashboard on top.",
         stack=["PyTorch", "FastAPI", "React", "SHAP"]),
    dict(slug="aagman", title="Aagman", label="MOBILE · CIVIC TECH",
         accent=AMBER, motif="route", live=False,
         desc="Real-time bus tracking for small cities and rural India. A "
              "map-first Flutter app with live GPS on OpenStreetMap, "
              "nearby-bus search and log-in-once sessions.",
         stack=["Flutter", "Dart", "Supabase", "OpenStreetMap"]),
    dict(slug="patientpulse-ai", title="PatientPulse AI", label="HEALTHCARE · AI TRIAGE",
         accent=PINK, motif="ecg", live=False,
         desc="AI triage for Indian emergency rooms. Assesses patients in real "
              "time, takes voice commands and works in English, Hindi, Tamil "
              "and Spanish.",
         stack=["React", "TensorFlow.js", "Node.js", "Express"]),
    dict(slug="govconnect", title="GovConnect", label="CIVIC TECH · FULL-STACK",
         accent=BLUE, motif="pin", live=False,
         desc="Citizens report potholes, garbage and broken streetlights with "
              "photos and map pins. Officials track each complaint from "
              "Pending to Resolved, and valid reports earn reward points.",
         stack=["React", "Express", "Sequelize", "Leaflet", "JWT"]),
    dict(slug="archgreen", title="ArchGreen", label="CLIMATE TECH · LOCAL AI",
         accent=TEAL, motif="building", live=False,
         desc="Helps architects in India design greener buildings. Tracks "
              "green-certification credits, ranks them by ROI and gives advice "
              "from a local Phi-3.5 model, so project data stays on-device.",
         stack=["React", "Tailwind", "Framer Motion", "LM Studio"]),
]

# The About card: a code editor (tokens are coloured by highlight()) and stat tiles.
ABOUT_CODE = [
    'class Garv(Engineer):',
    '    """Engineering student from India who turns everyday problems',
    '    (ER queues, untracked buses, lost civic complaints) into software."""',
    '',
    '    based_in    = "India"',
    '    languages   = ["Python", "TypeScript", "Dart", "Java", "Kotlin"]',
    '    builds      = ["AI pipelines", "full-stack apps", "Flutter apps"]',
    '    open_source = {"contributing": "Rocket.Chat", "exploring": ["Oppia", "Supabase"]}',
    '',
    '    def currently(self) -> str:',
    '        return "studying, shipping side projects, sending PRs upstream"',
]
ABOUT_STATS = [("15+", "projects built", CYAN), ("4", "live demos", GREEN),
               ("2", "PRs to Rocket.Chat", VIOLET), ("6", "languages", AMBER)]

SECTIONS = [  # (file stem, label, accent)
    ("01-about", "ABOUT", CYAN),
    ("02-builds", "FEATURED BUILDS", VIOLET),
    ("03-open-source", "OPEN SOURCE", GREEN),
    ("04-more", "MORE BUILDS", AMBER),
    ("05-toolkit", "TOOLKIT", PINK),
]

# ── helpers ────────────────────────────────────────────────────────────────


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def f(x: float) -> str:
    """Short number formatting for SVG attributes."""
    return f"{x:.2f}".rstrip("0").rstrip(".")


def mono(x, y, s, size, fill, anchor="start", weight=400, extra=""):
    """Monospace text pinned to exactly 0.6em per character."""
    width = len(s) * size * 0.6
    return (f'<text x="{f(x)}" y="{f(y)}" class="m" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" '
            f'textLength="{f(width)}" lengthAdjust="spacingAndGlyphs" {extra}>{esc(s)}</text>')


def svg(w, h, body, style="", title=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title>'
            f'<style>.s{{font-family:{SANS}}}.m{{font-family:{MONO}}}{style}</style>'
            f'{body}</svg>\n')


def write(rel: str, content: str):
    path = ASSETS / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"  wrote assets/{rel}  ({len(content.encode()) / 1024:.1f} KB)")


# ── the network motif: distance-2 DSATUR on a little radio topology ────────

NODES = [(800, 92), (884, 60), (966, 108), (1052, 70), (1128, 126), (826, 184),
         (920, 196), (1012, 178), (1104, 222), (864, 280), (966, 284), (1064, 300)]
RANGE = 112  # radios closer than this interfere, like the 500 m rule


def topology():
    n = len(NODES)
    adj = {i: set() for i in range(n)}
    for i in range(n):
        for j in range(i + 1, n):
            if math.dist(NODES[i], NODES[j]) <= RANGE:
                adj[i].add(j)
                adj[j].add(i)
    return adj


def dsatur_distance2(adj):
    """Colour G² with DSATUR: neighbours and neighbours-of-neighbours differ."""
    g2 = {u: set(adj[u]) for u in adj}
    for u in adj:
        for v in adj[u]:
            g2[u] |= adj[v]
        g2[u].discard(u)
    colour: dict[int, int] = {}
    while len(colour) < len(adj):
        def key(u):
            sat = len({colour[v] for v in g2[u] if v in colour})
            return (sat, len(g2[u]), -u)
        u = max((u for u in adj if u not in colour), key=key)
        used = {colour[v] for v in g2[u] if v in colour}
        colour[u] = next(c for c in range(len(adj)) if c not in used)
    for u in g2:  # prove the schedule is collision-free
        assert all(colour[u] != colour[v] for v in g2[u])
    return colour


# ── header ─────────────────────────────────────────────────────────────────


def typing_timeline(roles, start_x, size):
    """Discrete keyframes for typing each role, plus where the caret sits."""
    cw = size * 0.6
    t_type, t_hold, t_del, t_gap = 0.055, 1.9, 0.022, 0.35
    windows, t = [], 0.0
    for text, _ in roles:
        n = len(text)
        windows.append((t, n))
        t += n * t_type + t_hold + n * t_del + t_gap
    total = t

    lines, caret_events = [], [(0.0, start_x)]
    for (t0, n) in windows:
        events = [(0.0, 0.0)]
        for c in range(1, n + 1):
            events.append((t0 + c * t_type, c * cw))
        t1 = t0 + n * t_type + t_hold
        for d in range(1, n + 1):
            events.append((t1 + d * t_del, (n - d) * cw))
        lines.append(events)
        caret_events += [(et, start_x + w) for et, w in events[1:]]
    caret_events.sort()
    return total, lines, caret_events


def smil_discrete(attr, events, total):
    kt = ";".join(f"{e[0] / total:.4f}" for e in events)
    vals = ";".join(f(e[1]) for e in events)
    return (f'<animate attributeName="{attr}" dur="{f(total)}s" repeatCount="indefinite" '
            f'calcMode="discrete" keyTimes="{kt}" values="{vals}"/>')


def header():
    W, H = 1200, 420
    adj = topology()
    colour = dsatur_distance2(adj)
    slots = max(colour.values()) + 1
    slot_t = 0.85
    period = slots * slot_t
    win = 1 / slots

    style = f"""
@keyframes halo{{0%{{opacity:0;transform:scale(.6)}}6%{{opacity:.95;transform:scale(1)}}
{f(win * 100)}%{{opacity:0;transform:scale(1.5)}}100%{{opacity:0}}}}
@keyframes core{{0%{{opacity:.45}}6%{{opacity:1}}{f(win * 100)}%{{opacity:.45}}100%{{opacity:.45}}}}
@keyframes seg{{0%{{opacity:.15}}4%{{opacity:.95}}{f(win * 100)}%{{opacity:.15}}100%{{opacity:.15}}}}
@keyframes sweep{{from{{transform:translateX(0)}}to{{transform:translateX(360px)}}}}
@keyframes breathe{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}
.halo,.core{{transform-box:fill-box;transform-origin:center}}
.halo{{opacity:0;animation:halo {f(period)}s linear infinite}}
.core{{animation:core {f(period)}s linear infinite}}
.seg{{opacity:.15;animation:seg {f(period)}s linear infinite}}
.ph{{animation:sweep {f(period)}s linear infinite}}
.glow{{animation:breathe 9s ease-in-out infinite}}
.caret{{animation:blink 1.05s step-end infinite}}
""" + "".join(f".d{k}{{animation-delay:{f(k * slot_t)}s}}" for k in range(slots))

    defs = f"""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG0}"/></linearGradient>
<radialGradient id="g1" cx="0.8" cy="0.25" r="0.55"><stop offset="0" stop-color="{CYAN}" stop-opacity=".16"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx="0.12" cy="1" r="0.6"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".16"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0.35" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>
<mask id="gridmask"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#24314F"/></pattern>
<clipPath id="card"><rect width="{W}" height="{H}" rx="24"/></clipPath>
</defs>"""

    out = [defs, '<g clip-path="url(#card)">',
           f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
           f'<rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#gridmask)"/>',
           f'<rect class="glow" width="{W}" height="{H}" fill="url(#g1)"/>',
           f'<rect class="glow" style="animation-delay:-4.5s" width="{W}" height="{H}" fill="url(#g2)"/>',
           '</g>',
           f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="24" fill="none" stroke="{LINE}"/>']

    # left column
    x0 = 64
    out.append(mono(x0, 86, "~/azezal1", 15, DIM) +
               mono(x0 + 10 * 9, 86, "$", 15, CYAN) +
               mono(x0 + 12 * 9, 86, "whoami", 15, MUTED))
    out.append(f'<text x="{x0 - 4}" y="166" class="s" font-size="80" font-weight="800" '
               f'letter-spacing="-2" fill="{TEXT}">{NAME_FIRST} '
               f'<tspan fill="url(#name)">{NAME_LAST}</tspan></text>')
    out.append(f'<text x="{x0}" y="214" class="s" font-size="23" fill="{MUTED}">{esc(TAGLINE)}</text>')

    size, prefix = 20, "> building"
    ty = 278
    start_x = x0 + (len(prefix) + 1) * size * 0.6  # +1: SVG drops trailing spaces
    out.append(mono(x0, ty, prefix, size, DIM))
    total, lines, caret = typing_timeline(ROLES, start_x, size)
    for i, ((text, col), events) in enumerate(zip(ROLES, lines)):
        out.append(f'<clipPath id="t{i}"><rect x="{f(start_x)}" y="{ty - 24}" height="34" width="0">'
                   f'{smil_discrete("width", events, total)}</rect></clipPath>')
        out.append(mono(start_x, ty, text, size, col, extra=f'clip-path="url(#t{i})"'))
    out.append(f'<rect class="caret" x="{f(start_x)}" y="{ty - 17}" width="11" height="22" rx="1.5" '
               f'fill="{TEXT}" opacity=".9">{smil_discrete("x", caret, total)}</rect>')

    cx = x0
    for text, col in CHIPS:
        w = len(text) * 13 * 0.6 + 30
        out.append(f'<rect x="{f(cx)}" y="342" width="{f(w)}" height="32" rx="16" fill="{col}" '
                   f'fill-opacity=".08" stroke="{col}" stroke-opacity=".45"/>')
        out.append(mono(cx + w / 2, 362.5, text, 13, col, anchor="middle", weight=600))
        cx += w + 10

    # right column: the network, coloured into collision-free TDMA slots
    for u in adj:
        for v in adj[u]:
            if u < v:
                (x1, y1), (x2, y2) = NODES[u], NODES[v]
                out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#22304F" stroke-width="1.4"/>')
    for u in adj:  # packets: each radio transmits to its neighbours in its own slot
        k = colour[u]
        a, b = k * win + 0.01, k * win + win * 0.85
        for v in adj[u]:
            (x1, y1), (x2, y2) = NODES[u], NODES[v]
            out.append(
                f'<circle r="2.6" fill="{SLOT_COLORS[k]}" opacity="0">'
                f'<animateMotion dur="{f(period)}s" repeatCount="indefinite" path="M{x1},{y1}L{x2},{y2}" '
                f'calcMode="linear" keyPoints="0;0;1;1" keyTimes="0;{a:.4f};{b:.4f};1"/>'
                f'<animate attributeName="opacity" dur="{f(period)}s" repeatCount="indefinite" '
                f'calcMode="discrete" keyTimes="0;{a:.4f};{b:.4f}" values="0;1;0"/></circle>')
    for u, (x, y) in enumerate(NODES):
        col = SLOT_COLORS[colour[u]]
        out.append(f'<circle class="halo d{colour[u]}" cx="{x}" cy="{y}" r="17" fill="{col}" fill-opacity=".18" '
                   f'stroke="{col}" stroke-opacity=".7"/>')
        out.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{BG0}" stroke="{col}" stroke-opacity=".5"/>')
        out.append(f'<circle class="core d{colour[u]}" cx="{x}" cy="{y}" r="5" fill="{col}"/>')

    fx, fw, gap = 780, 360, 5
    sw = (fw - gap * (slots - 1)) / slots
    for k in range(slots):
        sx = fx + k * (sw + gap)
        out.append(f'<rect x="{f(sx)}" y="344" width="{f(sw)}" height="12" rx="3" fill="{SLOT_COLORS[k]}" opacity=".15"/>')
        out.append(f'<rect class="seg d{k}" x="{f(sx)}" y="344" width="{f(sw)}" height="12" rx="3" fill="{SLOT_COLORS[k]}"/>')
    out.append(f'<rect class="ph" x="{fx - 1}" y="338" width="2" height="24" rx="1" fill="{TEXT}"/>')
    out.append(mono(fx, 384, f"TDMA FRAME · {slots} SLOTS · 0 COLLISIONS", 11.5, DIM))
    out.append(mono(fx + fw, 384, "DSATUR(G²)", 11.5, DIM, anchor="end"))

    return svg(W, H, "".join(out), style,
               f"{NAME_FIRST} {NAME_LAST}. {TAGLINE} Building: " + "; ".join(r for r, _ in ROLES) + ".")


# ── project cards ──────────────────────────────────────────────────────────


def motif(kind, col):
    line = f'stroke="{col}" stroke-linecap="round" stroke-linejoin="round"'
    s = f'{line} fill="none" stroke-width="2"'
    if kind == "panels":
        return (f'<g opacity=".7"><rect x="452" y="76" width="46" height="58" rx="5" {s}/>'
                f'<rect x="506" y="76" width="62" height="25" rx="5" {s}/>'
                f'<rect x="506" y="109" width="62" height="25" rx="5" {s}/>'
                f'<path d="M468 95l16 10-16 10z" fill="{col}"/>'
                f'<path d="M514 89h30M514 122h20" {s} stroke-opacity=".6"/></g>')
    if kind == "chart":
        pts = "448,130 466,118 482,124 500,102 516,108 534,86 550,92 568,70"
        bars = "".join(f'<rect x="{448 + i * 18 - 3}" y="{136 - h}" width="6" height="{h}" rx="1.5" fill="{col}" opacity=".22"/>'
                       for i, h in enumerate([10, 18, 13, 26, 21, 34, 28, 44]))
        return (f'<g>{bars}<polyline points="{pts}" {s} opacity=".85"/>'
                f'<circle cx="568" cy="70" r="4.5" fill="{col}">'
                f'<animate attributeName="r" values="4.5;7;4.5" dur="2.2s" repeatCount="indefinite"/></circle></g>')
    if kind == "route":
        d = "M448 128 C 478 128, 478 92, 508 92 S 540 64, 568 70"
        stops = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{BG0}" stroke-width="2" {line}/>'
                        for x, y in [(448, 128), (508, 92), (568, 70)])
        return (f'<g><path d="{d}" {s} stroke-dasharray="3 7" opacity=".7"/>{stops}'
                f'<rect x="-8" y="-5.5" width="16" height="11" rx="3" fill="{col}">'
                f'<animateMotion dur="5s" repeatCount="indefinite" rotate="auto" path="{d}"/></rect></g>')
    if kind == "ecg":
        pts = "446,104 476,104 486,90 496,118 508,64 520,134 530,104 568,104"
        return (f'<polyline points="{pts}" {s} opacity=".25"/>'
                f'<polyline points="{pts}" {line} fill="none" stroke-width="2.4" stroke-dasharray="70 260">'
                f'<animate attributeName="stroke-dashoffset" values="330;0" dur="2.4s" repeatCount="indefinite"/></polyline>')
    if kind == "bubbles":
        out = []
        marked = {(0, 1), (1, 3), (2, 0), (3, 2), (4, 4), (5, 1)}
        for c in range(6):
            for r in range(5):
                cx, cy = 456 + c * 22, 72 + r * 15
                if (c, r) in marked:
                    out.append(f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="{col}"/>')
                else:
                    out.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="none" stroke="{col}" stroke-opacity=".35" stroke-width="1.4"/>')
        return "<g>" + "".join(out) + "</g>"
    if kind == "slots":
        rows = [[1, 0, 0, 1, 0, 0], [0, 1, 0, 0, 1, 0], [0, 0, 1, 0, 0, 1]]
        out = []
        for r, row in enumerate(rows):
            for c, on in enumerate(row):
                x, y = 452 + c * 20, 76 + r * 20
                op = ".9" if on else ".14"
                out.append(f'<rect x="{x}" y="{y}" width="16" height="14" rx="3" fill="{SLOT_COLORS[r * 2 % 6] if on else col}" opacity="{op}"/>')
        return "<g>" + "".join(out) + "</g>"
    if kind == "pin":  # a complaint dropped on a street map
        streets = (f'<path d="M446 82H570M446 116H570M474 64V136M540 64V136" stroke="{col}" '
                   f'stroke-opacity=".18" stroke-width="6" stroke-linecap="round"/>')
        others = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{col}" opacity=".45"/>'
                         for x, y in [(474, 116), (566, 82), (500, 82)])
        pin = (f'<path d="M540 110C534 102 526 94 526 84A14 14 0 1 1 554 84C554 94 546 102 540 110Z" fill="{col}"/>'
               f'<circle cx="540" cy="84" r="5" fill="{BG0}"/>')
        ripple = (f'<ellipse cx="540" cy="112" rx="4" ry="1.6" fill="none" stroke="{col}" stroke-width="1.6">'
                  f'<animate attributeName="rx" values="4;22" dur="2s" repeatCount="indefinite"/>'
                  f'<animate attributeName="ry" values="1.6;7" dur="2s" repeatCount="indefinite"/>'
                  f'<animate attributeName="opacity" values=".8;0" dur="2s" repeatCount="indefinite"/></ellipse>')
        return f"<g>{streets}{others}{ripple}{pin}</g>"
    if kind == "building":  # two towers and a leaf
        win = "".join(f'<rect x="{x}" y="{y}" width="8" height="7" rx="1.5" fill="{col}" opacity=".35"/>'
                      for x in (470, 484) for y in (84, 98, 112))
        win += "".join(f'<rect x="{x}" y="{y}" width="7" height="7" rx="1.5" fill="{col}" opacity=".35"/>'
                       for x in (506, 518) for y in (102, 116))
        leaf = (f'<g><path d="M536 100C536 80 552 68 570 66C570 84 558 100 536 100Z" fill="{col}" opacity=".9"/>'
                f'<path d="M538 98L562 74" stroke="{BG0}" stroke-width="1.6" stroke-linecap="round"/>'
                f'<animateTransform attributeName="transform" type="rotate" values="-5 536 100;5 536 100;-5 536 100" '
                f'dur="4s" repeatCount="indefinite"/></g>')
        return (f'<g><path d="M446 134H570" {s} stroke-opacity=".5"/>'
                f'<rect x="462" y="74" width="38" height="60" rx="4" {s}/>'
                f'<rect x="500" y="94" width="32" height="40" rx="4" {s}/>{win}{leaf}</g>')
    return ""


# ── about card: an editor window with highlighted Python, then stat tiles ──

KEYWORDS = {"class", "def", "return"}
SYNTAX = dict(kw=VIOLET, cls=CYAN, fn=BLUE, self=PINK, str="#86EFAC", doc="#62719A",
              attr=TEXT, punct=MUTED, op=PINK)


def highlight(lines):
    """Turn the About code into (column, text, kind) tokens, one list per line."""
    out, in_doc = [], False
    for line in lines:
        stripped = line.lstrip()
        starts_doc = stripped.startswith('"""')
        if in_doc or starts_doc:
            out.append([(len(line) - len(stripped), stripped, "doc")] if stripped else [])
            in_doc = (in_doc or starts_doc) and not (stripped.endswith('"""') and (in_doc or len(stripped) > 3))
        else:
            out.append(highlight_code(line))
    return out


def highlight_code(line):
    tokens, col, prev = [], 0, ""
    for m in re.finditer(r'"[^"]*"|\w+|->|\s+|.', line):
        t = m.group()
        if not t.isspace():
            if t.startswith('"'):
                kind = "str"
            elif t in KEYWORDS:
                kind = "kw"
            elif t == "self":
                kind = "self"
            elif prev == "class" or t in ("Engineer", "str"):
                kind = "cls"
            elif prev == "def":
                kind = "fn"
            elif t in ("=", "->"):
                kind = "op"
            elif t[0].isalpha() or t[0] == "_":
                kind = "attr"
            else:
                kind = "punct"
            tokens.append((col, t, kind))
            prev = t
        col += len(t)
    return tokens


def about():
    W, size, lh = 1200, 18, 30
    cw = size * 0.6
    bar, code_x, top = 46, 84, 46 + 36
    n = len(ABOUT_CODE)
    status_y = top + (n - 1) * lh + 30
    E = status_y + 30                      # editor height
    tile_y, tile_h, gap = E + 22, 120, 20
    H = tile_y + tile_h

    style = ("@keyframes in{from{opacity:0;transform:translateX(-10px)}to{opacity:1;transform:none}}"
             ".ln{animation:in .45s ease-out both}"
             "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
             ".cur{animation:blink 1.05s step-end infinite}"
             ".doc{font-style:italic}")
    out = [f"""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG0}"/></linearGradient>
<radialGradient id="glow" cx="1" cy="0" r="0.6"><stop offset="0" stop-color="{CYAN}" stop-opacity=".1"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<clipPath id="ed"><rect width="{W}" height="{E}" rx="18"/></clipPath></defs>""",
           '<g clip-path="url(#ed)">',
           f'<rect width="{W}" height="{E}" fill="url(#bg)"/>',
           f'<rect width="{W}" height="{E}" fill="url(#glow)"/>',
           f'<rect width="{W}" height="{bar}" fill="#0A0F1D"/>',
           f'<rect y="{bar}" width="{W}" height="1" fill="{LINE}"/>',
           f'<rect y="{status_y}" width="{W}" height="{E - status_y}" fill="#0A0F1D"/>',
           f'<rect y="{status_y}" width="{W}" height="1" fill="{LINE}"/>',
           '</g>',
           f'<rect x=".5" y=".5" width="{W - 1}" height="{E - 1}" rx="18" fill="none" stroke="{LINE}"/>']

    # title bar: window dots, the open tab, file info
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        out.append(f'<circle cx="{26 + i * 20}" cy="23" r="6" fill="{c}" opacity=".85"/>')
    out.append(f'<rect x="96" y="8" width="128" height="38" rx="8" fill="{BG1}"/>'
               f'<rect x="96" y="44" width="128" height="2" fill="{BG1}"/>'
               f'<rect x="108" y="8" width="104" height="2" rx="1" fill="{CYAN}"/>'
               f'<circle cx="116" cy="28" r="4" fill="{AMBER}"/>' + mono(128, 32.5, "garv.py", 14, TEXT))
    out.append(mono(W - 24, 31, "Python 3  ·  UTF-8", 12.5, DIM, anchor="end"))

    # code, revealed line by line
    tokens = highlight(ABOUT_CODE)
    last = n - 1
    out.append(f'<rect x="1" y="{top + last * lh - 22}" width="{W - 2}" height="{lh}" fill="#FFFFFF" opacity=".035"/>')
    for i, line in enumerate(ABOUT_CODE):
        y = top + i * lh
        num_col = CYAN if i == last else "#33405E"
        parts = [mono(58, y, str(i + 1), 14, num_col, anchor="end")]
        for col, text, kind in tokens[i]:
            cls = ' class="m doc"' if kind == "doc" else ""
            t = mono(code_x + col * cw, y, text, size, SYNTAX[kind])
            parts.append(t.replace(' class="m"', cls, 1) if cls else t)
        out.append(f'<g class="ln" style="animation-delay:{f(0.15 + i * 0.08)}s">{"".join(parts)}</g>')
    end_x = code_x + len(ABOUT_CODE[last]) * cw + 3
    out.append(f'<rect class="cur" x="{f(end_x)}" y="{top + last * lh - 17}" width="2.5" height="22" fill="{TEXT}"/>')

    # minimap down the right edge
    for i, line_tokens in enumerate(tokens):
        for col, text, kind in line_tokens:
            out.append(f'<rect x="{f(1120 + col * 0.55)}" y="{top - 20 + i * 6}" width="{f(max(len(text) * 0.55, 1.5))}" '
                       f'height="3" rx="1" fill="{SYNTAX[kind]}" opacity=".45"/>')

    # status bar
    sy = status_y + 20
    out.append(f'<circle cx="26" cy="{sy - 4}" r="4" fill="{GREEN}"/>' + mono(38, sy, "main", 12.5, MUTED) +
               mono(96, sy, "0 problems", 12.5, DIM) +
               mono(W - 24, sy, f"Ln {n}, Col {len(ABOUT_CODE[last]) + 1}   ·   spaces: 4", 12.5, DIM, anchor="end"))

    # stat tiles
    tw = (W - gap * (len(ABOUT_STATS) - 1)) / len(ABOUT_STATS)
    for i, (num, label, col) in enumerate(ABOUT_STATS):
        x = i * (tw + gap)
        out.append(f'<defs><linearGradient id="tg{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{col}"/>'
                   f'<stop offset=".7" stop-color="{col}" stop-opacity="0"/></linearGradient>'
                   f'<radialGradient id="tr{i}" cx="1" cy="0" r="0.9"><stop offset="0" stop-color="{col}" stop-opacity=".16"/>'
                   f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>')
        out.append(f'<rect x="{f(x)}" y="{tile_y}" width="{f(tw)}" height="{tile_h}" rx="16" fill="url(#bg)"/>'
                   f'<rect x="{f(x)}" y="{tile_y}" width="{f(tw)}" height="{tile_h}" rx="16" fill="url(#tr{i})"/>'
                   f'<rect x="{f(x + 16)}" y="{tile_y}" width="{f(tw - 32)}" height="2" fill="url(#tg{i})"/>'
                   f'<rect x="{f(x + .5)}" y="{tile_y + .5}" width="{f(tw - 1)}" height="{tile_h - 1}" rx="16" '
                   f'fill="none" stroke="{LINE}"/>')
        out.append(f'<text x="{f(x + 26)}" y="{tile_y + 66}" class="s" font-size="50" font-weight="800" '
                   f'letter-spacing="-1" fill="{col}">{esc(num)}</text>')
        out.append(f'<text x="{f(x + 27)}" y="{tile_y + 96}" class="s" font-size="18" fill="{MUTED}">{esc(label)}</text>')

    alt = ("About Garv: an engineering student from India who turns everyday problems, like ER queues, "
           "untracked buses and lost civic complaints, into software. Languages: Python, TypeScript, Dart, "
           "Java, Kotlin. Builds AI pipelines, full-stack apps and Flutter apps. Contributing to Rocket.Chat, "
           "exploring Oppia and Supabase. " + ", ".join(f"{n} {l}" for n, l, _ in ABOUT_STATS) + ".")
    return svg(W, H, "".join(out), style, alt)


def card(p, idx):
    W, H, pad = 600, 330, 36
    col = p["accent"]
    out = [f"""<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG0}"/></linearGradient>
<radialGradient id="glow" cx="1" cy="0" r="0.75"><stop offset="0" stop-color="{col}" stop-opacity=".22"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>
<linearGradient id="top" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{col}"/><stop offset=".6" stop-color="{col}" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>""",
           '<g clip-path="url(#c)">',
           f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
           f'<rect width="{W}" height="{H}" fill="url(#glow)"/>',
           f'<rect width="{W}" height="3" fill="url(#top)"/>',
           '</g>',
           f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" stroke="{LINE}"/>']

    out.append(mono(pad, 56, f"{idx:02d}", 13, DIM, weight=600) +
               mono(pad + 34, 56, p["label"], 13, col, weight=600))
    if p["live"]:
        out.append(f'<rect x="{W - pad - 74}" y="38" width="74" height="26" rx="13" fill="{GREEN}" fill-opacity=".1" '
                   f'stroke="{GREEN}" stroke-opacity=".5"/>'
                   f'<circle cx="{W - pad - 58}" cy="51" r="4" fill="{GREEN}">'
                   f'<animate attributeName="opacity" values="1;.25;1" dur="1.6s" repeatCount="indefinite"/></circle>'
                   + mono(W - pad - 45, 55.5, "LIVE", 12, GREEN, weight=700))
    out.append(motif(p["motif"], col))
    out.append(f'<text x="{pad - 1}" y="112" class="s" font-size="34" font-weight="700" letter-spacing="-.5" '
               f'fill="{TEXT}">{esc(p["title"])}</text>')

    lines = textwrap.wrap(p["desc"], 52)
    assert len(lines) <= 4, f"{p['slug']}: description wraps to {len(lines)} lines"
    for i, ln in enumerate(lines):
        out.append(f'<text x="{pad}" y="{152 + i * 28}" class="s" font-size="18.5" fill="{MUTED}">{esc(ln)}</text>')

    px = pad
    for tech in p["stack"]:
        w = len(tech) * 13 * 0.6 + 22
        assert px + w <= W - pad, f"{p['slug']}: stack pills overflow at {tech!r}"
        out.append(f'<rect x="{f(px)}" y="270" width="{f(w)}" height="28" rx="7" fill="#131B33" stroke="{LINE}"/>')
        out.append(mono(px + w / 2, 288.5, tech, 13, "#B4C0D8", anchor="middle"))
        px += w + 8

    alt = f"{p['title']}: {p['desc']} Built with {', '.join(p['stack'])}."
    return svg(W, H, "".join(out), "", alt)


# ── section titles (a dark and a light version of each) ────────────────────


def section(num_label, accent, dark):
    W, H = 1200, 64
    num, label = num_label
    text = TEXT if dark else "#0F172A"
    acc = accent if dark else ON_LIGHT[accent]
    rule = "#1F2A44" if dark else "#D8DEE9"
    size = 22
    lx = 64
    lw = len(label) * size * 0.6 * 1.18  # widened by the letter spacing below
    out = [f'<defs><linearGradient id="r" x1="0" y1="0" x2="1" y2="0">'
           f'<stop offset="0" stop-color="{acc}"/><stop offset=".35" stop-color="{rule}"/>'
           f'<stop offset="1" stop-color="{rule}" stop-opacity="0"/></linearGradient></defs>',
           mono(4, 41, num, size, acc, weight=700),
           f'<text x="{lx}" y="41" class="m" font-size="{size}" font-weight="700" fill="{text}" '
           f'textLength="{f(lw)}" lengthAdjust="spacing">{esc(label)}</text>',
           f'<rect x="{f(lx + lw + 26)}" y="33" width="{f(W - (lx + lw + 26) - 4)}" height="2" fill="url(#r)"/>']
    return svg(W, H, "".join(out), "", f"{num} {label.title()}")


# ── footer ─────────────────────────────────────────────────────────────────


def footer():
    W, H = 1200, 132
    n, slot_t = 6, 0.7
    period = n * slot_t
    win = 100 / n
    style = (f"@keyframes seg{{0%{{opacity:.14}}5%{{opacity:.95}}{f(win)}%{{opacity:.14}}100%{{opacity:.14}}}}"
             f".seg{{opacity:.14;animation:seg {f(period)}s linear infinite}}"
             + "".join(f".d{k}{{animation-delay:{f(k * slot_t)}s}}" for k in range(n)))
    out = [f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG1}"/>'
           f'<stop offset="1" stop-color="{BG0}"/></linearGradient></defs>',
           f'<rect width="{W}" height="{H}" rx="20" fill="url(#bg)"/>',
           f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="{LINE}"/>']
    fw, gap = 420, 6
    sw = (fw - gap * (n - 1)) / n
    fx = (W - fw) / 2
    for k in range(n):
        sx = fx + k * (sw + gap)
        out.append(f'<rect class="seg d{k}" x="{f(sx)}" y="38" width="{f(sw)}" height="12" rx="3" fill="{SLOT_COLORS[k]}"/>')
    out.append(mono(W / 2, 96, "thanks for stopping by · building one time-slot at a time", 19, MUTED, anchor="middle"))
    return svg(W, H, "".join(out), style, "Thanks for stopping by.")


def main():
    print("building assets/")
    write("header.svg", header())
    write("about.svg", about())
    write("footer.svg", footer())
    for i, p in enumerate(PROJECTS, 1):
        write(f"cards/{p['slug']}.svg", card(p, i))
    for stem, label, accent in SECTIONS:
        num = stem.split("-")[0]
        write(f"sections/{stem}-dark.svg", section((num, label), accent, dark=True))
        write(f"sections/{stem}-light.svg", section((num, label), accent, dark=False))


if __name__ == "__main__":
    main()
