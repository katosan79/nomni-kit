#!/usr/bin/env python3
"""Nomni Kit tokens, realigned to Nomni Design System v2.6.1 (1 Dec 2026).

Source of truth: Nomni Design System v2.6.1 (share.nomni.ai). Every token here either
mirrors a v2.6.1 token with the SAME CSS name, or is a Kit addition marked
$extensions.ai.nomni.status = "kit-proposed" and kept in kit.tokens.json.

Values were read from the live v2.6.1 docs on 1 Dec 2026 (computed styles), so
color-mix() aliases are stored both as the v2.6.1 expression and as the resolved hex.

Writes W3C DTCG 2025.10 JSON, a resolver, build/nomni-tokens.css and CONTRAST.md.
Run:  python3 build.py
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
EXT = "ai.nomni"
SRC = "nomni-ds-2.6.1"

def hexcol(h, alpha=None):
    h = h.lstrip("#").lower()
    v = {"colorSpace": "srgb", "components": [round(int(h[i:i+2], 16) / 255, 4) for i in (0, 2, 4)], "hex": "#" + h}
    if alpha is not None: v["alpha"] = alpha
    return v

def tok(value, typ=None, desc=None, css=None, expr=None, status=None, source=SRC):
    t = {"$value": value}
    if typ: t["$type"] = typ
    if desc: t["$description"] = desc
    m = {"source": source}
    if css: m["css"] = css
    if expr: m["v261-expression"] = expr
    if status: m["status"] = status
    t["$extensions"] = {EXT: m}
    return t

def px(n): return {"value": n, "unit": "px"}
def ms(n): return {"value": n, "unit": "ms"}

# ------------------------------------------------------------------ primitives (v2.6.1)
PRIM = [  # css name, hex, role (v2.6.1 wording)
 ("nomni-green", "#2AC864", "Spring. Fills only, never text on light (2.2:1)."),
 ("nomni-fern", "#129B41", "Fern. Primary button fill + standalone accent text (3.6:1, button scale)."),
 ("nomni-green-dark", "#076715", "Spinach. Links, strokes, status text on mint."),
 ("nomni-forest", "#0E3727", "Seaweed. Text and deep surfaces."),
 ("nomni-paper", "#FFFFFF", "Porcelain. Cards."),
 ("nomni-cream", "#F5F2EF", "App cream. Product background. (Docs table calls #FAF7E9 'cream'; see DECISIONS.md.)"),
 ("nomni-bone", "#FAF7E9", "Brand cream."),
 ("nomni-mint", "#E2FFE6", "Mint. OK status background."),
 ("nomni-stone", "#BCBCBC", "Stone. Disabled fills, rules. Never text."),
 ("nomni-ink", "#111111", "Ink."),
 ("nomni-charcoal", "#353535", "Charcoal. Persistent nav chrome; does not flip with theme."),
 ("nomni-sun", "#F5C219", "Suite hue."), ("nomni-tangerine", "#F17E36", "Suite hue."),
 ("nomni-rose", "#EE4B87", "Suite hue."), ("nomni-sky", "#3FC3FB", "Suite hue."),
 ("nomni-teal", "#17B3A3", "Suite hue."), ("nomni-blue", "#3F8AFB", "Suite hue."),
 ("nomni-violet", "#7F6AD0", "Suite hue."), ("nomni-magenta", "#B05EC0", "Suite hue."),
 ("nomni-red", "#DE3C3F", "Suite hue."), ("nomni-lime", "#A7CC22", "Suite hue."),
 ("nomni-gold", "#C9AC57", "Suite hue."),
]
AGENTS = [  # css, resolved hex, name, role, v2.6.1 expression
 ("agent-controller", "#0E3727", "Sloan", "Cash & margin", "var(--nomni-forest)"),
 ("agent-procurement", "#874536", "Cyrus", "Procurement", "color-mix(in oklab, var(--nomni-red) 56%, var(--nomni-forest))"),
 ("agent-menu", "#A6964F", "Mara", "Menu & pricing", "color-mix(in oklab, var(--nomni-gold) 82%, var(--nomni-forest))"),
 ("agent-floor", "#276AA1", "Tessa", "Floor", "color-mix(in oklab, var(--nomni-blue) 60%, var(--nomni-forest))"),
 ("agent-workforce", "#6660A8", "Otto", "Workforce", "color-mix(in oklab, var(--nomni-violet) 78%, var(--nomni-forest))"),
 ("agent-closer", "#A46836", "Cassian", "Reconciliation", "color-mix(in oklab, var(--nomni-tangerine) 66%, var(--nomni-forest))"),
 ("agent-promotions", "#A04D62", "Phoebe", "Promos", "color-mix(in oklab, var(--nomni-rose) 64%, var(--nomni-forest))"),
 ("agent-forecaster", "#177F6E", "Faye", "Forecasting", "color-mix(in oklab, var(--nomni-teal) 60%, var(--nomni-forest))"),
 ("agent-reservations", "#278297", "Reza", "Reservations", "color-mix(in oklab, var(--nomni-sky) 56%, var(--nomni-forest))"),
 ("agent-reliability", "#206F7A", "Pax", "Reliability", "color-mix(in oklab, var(--nomni-sky) 42%, var(--nomni-forest))"),
 ("agent-console", "#1A566F", "Wren", "Console & configuration", "color-mix(in oklab, var(--nomni-blue) 36%, var(--nomni-forest))"),
]
CHART = [("chart-1","#0E3727"),("chart-2","#3F8AFB"),("chart-3","#E06E1E"),("chart-4","#7F6AD0"),
         ("chart-5","#129B8C"),("chart-6","#EE4B87"),("chart-bar","#1E9E4E"),("chart-emph","#076715")]

prim = {"color": {"$type": "color"}, "agent": {"$type": "color"}, "chart": {"$type": "color"}}
for css, h, d in PRIM: prim["color"][css.replace("nomni-", "")] = tok(hexcol(h), desc=d, css="--" + css)
for css, h, n, r, e in AGENTS:
    prim["agent"][css.replace("agent-", "")] = tok(hexcol(h), desc=f"{n} · {r}. Hue lives in the avatar, never the glow.", css="--" + css, expr=e)
for css, h in CHART: prim["chart"][css.replace("chart-", "")] = tok(hexcol(h), css="--" + css)

prim["radius"] = {"$type": "dimension", **{k: tok(px(v), css=f"--radius-{k}", desc=d) for k, v, d in [
    ("xs", 2, "chips, ticks"), ("sm", 4, "inputs, avatars"), ("md", 6, "buttons, tables, tiles, rows"),
    ("lg", 8, "cards, panels"), ("xl", 12, "drawers, modals"), ("pill", 999, "status verdicts only")]}}
prim["space"] = {"$type": "dimension", **{str(k): tok(px(v), css=f"--space-{k}") for k, v in
    [(1, 4), (2, 8), (3, 12), (4, 16), (5, 24), (6, 32), (8, 48), (10, 64), (12, 96)]}}
prim["measure"] = {"$type": "dimension", **{k: tok(px(v), css=f"--measure-{k}") for k, v in
    [("narrow", 720), ("prose", 880), ("default", 1080), ("wide", 1280)]}}
prim["shadow"] = {"$type": "shadow", **{k: tok(v, css=f"--shadow-{k}") for k, v in [
    ("sm", {"color": hexcol("#0E3727", .06), "offsetX": px(0), "offsetY": px(1), "blur": px(2), "spread": px(0)}),
    ("md", {"color": hexcol("#0E3727", .08), "offsetX": px(0), "offsetY": px(4), "blur": px(16), "spread": px(0)}),
    ("lg", {"color": hexcol("#0E3727", .12), "offsetX": px(0), "offsetY": px(16), "blur": px(48), "spread": px(0)})]}}
prim["duration"] = {"$type": "duration", **{str(k): tok(ms(v), css=f"--dur-{k}") for k, v in [(1, 80), (2, 140), (3, 220), (4, 360)]}}
prim["ease"] = {"$type": "cubicBezier", **{k: tok(v, css=f"--ease-{k}") for k, v in
    [("standard", [.2, 0, 0, 1]), ("emphasized", [.3, 0, 0, 1]), ("exit", [.4, 0, 1, 1])]}}
prim["font"] = {"family": {"$type": "fontFamily",
    "display": tok(["Hanken Grotesk", "system-ui", "sans-serif"], css="--font-display"),
    "body": tok(["Hanken Grotesk", "system-ui", "sans-serif"], css="--font-body"),
    "accent": tok(["Fraunces", "Times New Roman", "serif"], css="--font-accent", desc="A stat, a pull-quote, a single line. Never body."),
    "mono": tok(["IBM Plex Mono", "ui-monospace", "Menlo", "monospace"], css="--font-mono")},
  "weight": {"$type": "fontWeight", **{k: tok(v, desc=d) for k, v, d in [
    ("light", 300, "Display only"), ("regular", 400, "Body"), ("medium", 500, "UI labels, nav"),
    ("semibold", 600, "Headings, emphasis"), ("bold", 700, "The one thing that leads")]}},
  "size": {"$type": "dimension", **{k: tok(px(v), css=f"--fs-{k}") for k, v in [
    ("h1", 35), ("h2", 24), ("h3", 20), ("h4", 18), ("h5", 16), ("h6", 14), ("body", 18),
    ("small", 14), ("caption", 13), ("overline", 12)]}},
  "display": {"$type": "string", **{k: tok(v, css=f"--fs-display-{k}") for k, v in [
    ("xl", "clamp(72px, 9vw, 160px)"), ("l", "clamp(56px, 7vw, 120px)"),
    ("m", "clamp(40px, 5vw, 80px)"), ("s", "clamp(32px, 3.5vw, 50px)")]}},
  "line-height": {"$type": "number", **{k: tok(v, css=f"--lh-{k}") for k, v in
    [("tight", 1.0), ("snug", 1.15), ("normal", 1.2), ("prose", 1.45)]}},
  "tracking": {"$type": "dimension", **{k: tok({"value": v, "unit": "em"}, css=f"--tracking-{k}") for k, v in
    [("display", -0.03), ("heading", -0.02), ("body", -0.01)]}}}
prim["gradient"] = {"$type": "gradient",
  "hero": tok([{"color": hexcol("#0E3727"), "position": 0}, {"color": hexcol("#2AC864"), "position": 1}], css="--gradient-hero",
              desc="The one sanctioned gradient. 135deg. At most one per screen, for a close/summary moment. Never on chrome, KPIs or money tiles."),
  "ai": tok([{"color": hexcol("#1E9E4E"), "position": 0}, {"color": hexcol("#0E3727"), "position": 1}], css="--gradient-ai", desc="135deg. AI brand panels.")}

# ------------------------------------------------------------------ semantic modes (v2.6.1)
# (css name, light value, dark value, light v2.6.1 expression)
SEM = [
 ("surface", "#FFFFFF", "#1C1C1C", "var(--nomni-paper)"),
 ("surface-soft", "#F5F2EF", "#121212", "var(--nomni-cream)"),
 ("surface-sunken", "#F4F6F5", "#161616", "color-mix(in oklab, var(--nomni-forest) 4%, white)"),
 ("surface-bold", "#2AC864", "#2AC864", "var(--spring)"),
 ("surface-deep", "#0E3727", "#0A0A0A", "var(--nomni-forest)"),
 ("surface-critical", "#A0265B", "#A0265B", None), ("surface-critical-deep", "#7A1530", "#7A1530", None),
 ("chrome-bg", "#353535", "#353535", "var(--nomni-charcoal)"),
 ("chrome-fg", "#F5F2EF", "#F5F2EF", "var(--nomni-cream)"),
 ("chrome-panel", "#3F3F3F", "#3F3F3F", "color-mix(in oklab, var(--nomni-cream) 6%, var(--chrome-bg))"),
 ("shell-rail", "#ECECEC", "#141414", "color-mix(in oklab, var(--nomni-ink) 7%, white)"),
 ("shell-canvas", "#F4F6F5", "#1A1A1A", "color-mix(in oklab, var(--nomni-forest) 4%, var(--nomni-paper))"),
 ("shell-card", "#FFFFFF", "#242424", "var(--nomni-paper)"),
 ("shell-border", "#E1E1E1", "#2E2E2C", "color-mix(in oklab, var(--nomni-ink) 11%, white)"),
 ("shell-soft", "#F1F1F1", "#212121", "color-mix(in oklab, var(--nomni-ink) 5%, white)"),
 ("shell-sunken", "#E6E6E6", "#1A1A1A", "color-mix(in oklab, var(--nomni-ink) 9%, white)"),
 ("text", "#0E3727", "#E8E8E4", "var(--nomni-forest)"),
 ("text-soft", "#536E61", "#A6A6A4", "color-mix(in oklab, var(--nomni-forest) 70%, white)"),
 ("text-muted", "#7D9187", "#7C7C7A", "color-mix(in oklab, var(--nomni-forest) 52%, white)"),
 ("text-on-dark", "#FFFFFF", "#F2F2F0", "var(--nomni-paper)"),
 ("text-on-bold", "#0E3727", "#0E3727", "var(--nomni-forest)"),
 ("text-link", "#076715", "#6FE89B", "var(--nomni-green-dark)"),
 ("text-accent", "#129B41", "#48C57A", "var(--nomni-fern)"),
 ("text-on-danger", "#FFFFFF", "#FFFFFF", None), ("on-critical", "#FFFFFF", "#FFFFFF", None),
 ("accent", "#2AC864", "#2AC864", "var(--spring)"),
 ("accent-deep", "#076715", "#5FE38F", "var(--nomni-green-dark)"),
 ("btn-primary-bg", "#129B41", "#129B41", "var(--nomni-fern)"),
 ("btn-primary-bg-hover", "#138C3E", "#138C3E", "color-mix(in oklab, var(--nomni-fern) 86%, var(--nomni-forest))"),
 ("btn-primary-fg", "#FFFFFF", "#FFFFFF", None),
 ("border", "#DAE0DD", "#2E2E2C", "color-mix(in oklab, var(--nomni-forest) 14%, white)"),
 ("border-strong", "#0E3727", "#4A4A48", "var(--nomni-forest)"),
 ("border-focus", "#076715", "#076715", "var(--nomni-green-dark)"),
 ("status-ok-fg", "#076715", "#6FE89B", "var(--nomni-green-dark)"),
 ("status-ok-bg", "#E2FFE6", "#203224", "var(--nomni-mint)"),
 ("status-warn-fg", "#8A5A12", "#F5C219", None),
 ("status-warn-bg", "#FDF1D4", "#342E1F", "color-mix(in oklab, var(--nomni-sun) 24%, white)"),
 ("status-risk-fg", "#B0264E", "#FF8FB0", None),
 ("status-risk-bg", "#FFE8ED", "#392228", "color-mix(in oklab, var(--nomni-rose) 14%, white)"),
 ("status-info-fg", "#1C6A8F", "#7FD4FF", None),
 ("status-info-bg", "#E5F6FF", "#223139", "color-mix(in oklab, var(--nomni-sky) 16%, white)"),
 ("status-neutral-fg", "#657D71", "#A8B6AF", "color-mix(in oklab, var(--nomni-forest) 62%, white)"),
 ("status-neutral-bg", "#E7EBE9", "#2F2F2F", "color-mix(in oklab, var(--nomni-forest) 9%, white)"),
 ("status-ai-fg", "#0E3727", "#A6ECBE", "var(--nomni-forest)"),
 ("status-ai-edge", "#A2E4B0", "#2B6139", "color-mix(in oklab, var(--spring) 52%, white)"),
]
ALPHA = [  # css, base hex, light alpha, dark (base, alpha)
 ("chrome-fg-soft", "#F5F2EF", .60, ("#F5F2EF", .60)),
 ("chrome-border", "#F5F2EF", .12, ("#F5F2EF", .12)),
 ("chrome-border-strong", "#F5F2EF", .28, ("#F5F2EF", .28)),
 ("chrome-hover", "#F5F2EF", .04, ("#F5F2EF", .04)),
 ("chrome-active", "#F5F2EF", .14, ("#F5F2EF", .14)),
 ("focus-ring-color", "#2AC864", .50, ("#2AC864", .42)),
 ("scrim", "#0D110F", .46, ("#000000", .62)),
]

def mode(dark):
    out = {"color": {"$type": "color"}}
    for css, lv, dv, e in SEM:
        out["color"][css] = tok(hexcol(dv if dark else lv), css="--" + css, expr=None if dark else e)
    for css, base, a, (db, da) in ALPHA:
        out["color"][css] = tok(hexcol(db if dark else base, da if dark else a), css="--" + css)
    return out

DENS = {"comfortable": (40, 52, 11), "compact": (32, 40, 7)}
def density(name):
    c, r, p = DENS[name]
    return {"$type": "dimension", "control-h": tok(px(c), css="--control-h"), "row-h": tok(px(r), css="--row-h"),
            "pad-control-y": tok(px(p), css="--pad-control-y"),
            "$description": "v2.6.1: comfortable is the default; POS and dense manager tables opt into compact."}

PLATFORM = {"$description": "v2.6.1 Platforms & devices matrix: minimum target and base text per surface.",
 "target": {"$type": "dimension",
   "pointer": tok(px(24), css="--target-pointer", desc="Manager web, pointer + keyboard"),
   "touch-guest": tok(px(44), css="--target-touch-guest", desc="Web mobile (QR ordering)"),
   "touch-trained": tok(px(48), css="--target-touch-trained", desc="POS, handheld, floor tablet"),
   "touch-public": tok(px(64), css="--target-touch-public", desc="Self-order kiosk, first-time users")},
 "base-text": {"$type": "dimension",
   "web-mobile": tok(px(15), css="--base-web-mobile"), "pos": tok(px(15), css="--base-pos"),
   "handheld": tok(px(15), css="--base-handheld"), "manager": tok(px(14), css="--base-manager"),
   "kiosk": tok(px(20), css="--base-kiosk", desc="minimum"), "kds": tok(px(22), css="--base-kds", desc="minimum, glance-only")}}

# ------------------------------------------------------------------ Kit layer (proposed, not in v2.6.1)
KP = "kit-proposed"
KIT = {"$description": "Kit additions on top of v2.6.1. Each is a suggestion back to the design system team until adopted.",
 "venue": {"$description": "Merchant theming for guest screens. Venue supplies colour, typeface and three style settings; Kit derives the rest and enforces 4.5:1.",
   "color": tok(hexcol("#2D4BD8"), "color", "Venue brand colour (example: Tilly's).", "--venue-color", status=KP, source="kit"),
   "label": tok(hexcol("#FFFFFF"), "color", "Derived: white or ink, whichever clears 4.5:1 on --venue-color; else the colour is darkened until it does.", "--venue-label", status=KP, source="kit"),
   "accent-text": tok(hexcol("#2D4BD8"), "color", "Derived: --venue-color darkened until 4.5:1 on white.", "--venue-accent-text", status=KP, source="kit"),
   "radius": {"$type": "dimension",
     "sharp": tok(px(2), css="--venue-radius-sharp", status=KP, source="kit"),
     "soft": tok(px(8), css="--venue-radius-soft", status=KP, source="kit"),
     "round": tok(px(24), css="--venue-radius-round", status=KP, source="kit")}},
 "gradient": {"$type": "gradient", "$description": "Conflicts with v2.6.1 'no gradients on chrome'. Proposed for discussion; never behind numbers, keys or tables.",
   "mint": tok([{"color": hexcol("#CFF5DF"), "position": 0}, {"color": hexcol("#E1ECFA"), "position": 1}],
               desc="Soft mint wash for calm moments: greetings, agent work, empty states.", css="--kit-gradient-mint", status=KP, source="kit"),
   "deep": tok([{"color": hexcol("#0E3727"), "position": 0}, {"color": hexcol("#071F17"), "position": 1}],
               desc="Deep forest for operator chrome (POS rail, manager top bar), with a soft teal glow.", css="--kit-gradient-deep", status=KP, source="kit")},
 "btn": {"$type": "color",
   "primary-bg-text-safe": tok(hexcol("#0E7F34"), desc="Fern Deep. White label 5.1:1 at any size; suggested replacement for --btn-primary-bg (3.6:1).", css="--kit-btn-primary-bg", status=KP, source="kit")},
 "agent": {"$type": "color",
   "menu-initials": tok(hexcol("#111111"), desc="Ink initials on --agent-menu (6.4:1); white is 2.96:1.", css="--kit-agent-menu-fg", status=KP, source="kit")},
}

# ------------------------------------------------------------------ write
def w(path, obj):
    p = os.path.join(HERE, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(obj, open(p, "w"), indent=2, ensure_ascii=False); open(p, "a").write("\n")

w("primitives.tokens.json", {"$description": "Nomni Design System v2.6.1 primitives. Components never read these directly.", **prim})
w("modes/light.tokens.json", {"$description": "v2.6.1 semantic aliases, light.", **mode(False)})
w("modes/dark.tokens.json", {"$description": "v2.6.1 semantic aliases, dark (charcoal ladder).", **mode(True)})
w("density/comfortable.tokens.json", density("comfortable"))
w("density/compact.tokens.json", density("compact"))
w("platform.tokens.json", PLATFORM)
w("kit.tokens.json", KIT)
w("nomni.resolver.json", {
  "$schema": "https://www.designtokens.org/schemas/2025.10/resolver.json", "name": "Nomni (Design System v2.6.1 + Kit)", "version": "2.6.1-kit.1",
  "sets": {"base": {"sources": [{"$ref": "primitives.tokens.json"}, {"$ref": "platform.tokens.json"}, {"$ref": "kit.tokens.json"}]}},
  "modifiers": {
    "theme": {"default": "light", "contexts": {"light": [{"$ref": "modes/light.tokens.json"}], "dark": [{"$ref": "modes/dark.tokens.json"}]}},
    "density": {"default": "comfortable", "contexts": {"comfortable": [{"$ref": "density/comfortable.tokens.json"}], "compact": [{"$ref": "density/compact.tokens.json"}]}}},
  "resolutionOrder": [{"$ref": "#/sets/base"}, {"$ref": "#/modifiers/theme"}, {"$ref": "#/modifiers/density"}]})

# ------------------------------------------------------------------ CSS
def cssval(t):
    v = t["$value"]
    if isinstance(v, dict) and "hex" in v:
        if "alpha" in v:
            r, g, b = (round(c * 255) for c in v["components"]); return f"rgba({r},{g},{b},{v['alpha']})"
        return v["hex"].upper()
    if isinstance(v, dict) and "unit" in v: return f"{v['value']}{v['unit']}"
    if isinstance(v, list) and v and isinstance(v[0], dict) and "position" in v[0]:
        return "linear-gradient(135deg, " + ", ".join(f"{s['color']['hex'].upper()} {int(s['position']*100)}%" for s in v) + ")"
    if isinstance(v, list) and all(isinstance(x, (int, float)) for x in v): return "cubic-bezier(" + ", ".join(str(x) for x in v) + ")"
    if isinstance(v, list): return ",".join(f'"{x}"' if " " in x else x for x in v)
    if isinstance(v, dict) and "offsetY" in v:
        c = v["color"]; r, g, b = (round(x * 255) for x in c["components"])
        return f"{v['offsetX']['value']} {v['offsetY']['value']}px {v['blur']['value']}px rgba({r},{g},{b},{c['alpha']})"
    return str(v)

def walk(o):
    for k, v in o.items():
        if k.startswith("$"): continue
        if isinstance(v, dict) and "$value" in v:
            css = v.get("$extensions", {}).get(EXT, {}).get("css")
            if css: yield css, cssval(v)
        elif isinstance(v, dict): yield from walk(v)

def block(sel, objs):
    lines = [f"  {k}: {val};" for o in objs for k, val in walk(o)]
    return sel + " {\n" + "\n".join(lines) + "\n}\n"

css = "/* Nomni tokens: Design System v2.6.1 + Kit (proposed). Generated by build.py. Do not edit. */\n"
css += block(":root", [prim, PLATFORM, KIT, mode(False), density("comfortable")])
css += "\n" + block('[data-theme="dark"]', [mode(True)])
css += "\n" + block('[data-density="compact"]', [density("compact")])
os.makedirs(os.path.join(HERE, "build"), exist_ok=True)
open(os.path.join(HERE, "build/nomni-tokens.css"), "w").write(css)

# ------------------------------------------------------------------ CONTRAST.md
def L(h):
    v = [int(h.lstrip("#")[i:i+2], 16) / 255 for i in (0, 2, 4)]
    v = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]
def cr(a, b): x, y = L(a), L(b); return (max(x, y) + .05) / (min(x, y) + .05)
S = {m: {c: (lv if m == "light" else dv) for c, lv, dv, _ in SEM} for m in ("light", "dark")}
PAIRS = [("text", "surface"), ("text", "surface-soft"), ("text-soft", "surface"), ("text-muted", "surface"),
         ("text-link", "surface"), ("text-accent", "surface"), ("btn-primary-fg", "btn-primary-bg"),
         ("text-on-bold", "surface-bold"), ("text-on-dark", "surface-deep"), ("status-ok-fg", "status-ok-bg"),
         ("status-warn-fg", "status-warn-bg"), ("status-risk-fg", "status-risk-bg"), ("status-info-fg", "status-info-bg"),
         ("status-neutral-fg", "status-neutral-bg"), ("chrome-fg", "chrome-bg")]
md = ["# Contrast: Nomni Design System v2.6.1 tokens", "", "Generated by build.py. AA = 4.5:1 for body text, 3:1 for large (24px, or 18.66px bold).", ""]
for m in ("light", "dark"):
    md += [f"## {m.title()}", "", "| Foreground | Background | Ratio | Result |", "|---|---|---|---|"]
    for f, b in PAIRS:
        r = cr(S[m][f], S[m][b]); res = "AA" if r >= 4.5 else ("AA large only" if r >= 3 else "Fails")
        md.append(f"| --{f} `{S[m][f]}` | --{b} `{S[m][b]}` | {r:.2f}:1 | {res} |")
    md.append("")
md += ["## Agent avatars (white initials)", "", "| Agent | Token | Ratio |", "|---|---|---|"]
for c, h, n, r, _ in AGENTS:
    md.append(f"| {n} · {r} | --{c} `{h}` | {cr('#FFFFFF', h):.2f}:1{' (use ink initials: ' + format(cr('#111111', h), '.2f') + ':1)' if cr('#FFFFFF', h) < 4.5 else ''} |")
md += ["", "## Kit proposals", "", f"- `--kit-btn-primary-bg` #0E7F34 with white: {cr('#FFFFFF', '#0E7F34'):.2f}:1 (AA at any size)",
       f"- `--venue-color` #2D4BD8 (Tilly's) with white: {cr('#FFFFFF', '#2D4BD8'):.2f}:1", ""]
open(os.path.join(HERE, "CONTRAST.md"), "w").write("\n".join(md))
print("built", len(css.splitlines()), "css lines")
