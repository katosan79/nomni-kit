#!/usr/bin/env python3
"""Nomni Kit — token build (proposed, 1 Dec 2026).

Source order (decided 1 Dec 2026): the Figma-derived Nomni Design System (v2.3 + v2.4
proposal) is the foundation; nomni.ai site values fill gaps only. Anything new is marked
"proposed" in $extensions.

Writes W3C DTCG 2025.10 token files, a resolver, CSS, and CONTRAST.md.
Run:  python3 build.py
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
EXT = "ai.nomni"

# ---------------------------------------------------------------- helpers
def col(hexv, alpha=None):
    h = hexv.lstrip("#").lower()
    comps = [round(int(h[i:i+2], 16) / 255, 4) for i in (0, 2, 4)]
    v = {"colorSpace": "srgb", "components": comps, "hex": "#" + h}
    if alpha is not None:
        v["alpha"] = alpha
    return v

def tok(value, desc=None, status=None, source=None, typ=None, extra=None):
    t = {"$value": value}
    if typ: t["$type"] = typ
    if desc: t["$description"] = desc
    meta = {}
    if status: meta["status"] = status
    if source: meta["source"] = source
    if extra: meta.update(extra)
    if meta: t["$extensions"] = {EXT: meta}
    return t

def px(v): return {"value": v, "unit": "px"}
def ms(v): return {"value": v, "unit": "ms"}

FIG, SITE, PROP = "figma-ds", "nomni.ai", "proposed"

# ---------------------------------------------------------------- primitives
P = {}
def prim(group, name, hexv, desc, source=FIG, status=None):
    P.setdefault(group, {"$type": "color"})[name] = tok(col(hexv), desc, status, source)

prim("green", "spring",   "#2AC864", "Nomni Green. Fill only: fails as text on light (2.20:1 on white). Site name: Nomni Green.")
prim("green", "fern",     "#129B41", "Fills and large text only (3.63:1 on white).")
prim("green", "fern-deep","#0E7F34", "Text-safe brand green: primary button + accent text (5.12:1 on white).", status=PROP)
prim("green", "fern-deeper","#0B7230", "Hover/pressed for fern-deep (6.06:1 on white).", status=PROP)
prim("green", "spinach",  "#076715", "Deep accent, links, strokes (7.09:1 on white).")
prim("green", "seaweed",  "#0E3727", "Primary text and deep surfaces. Site name: Forest.")
prim("green", "spring-hover", "#25B85B", "Hover for Spring fills.", status=PROP)

prim("neutral", "porcelain", "#FFFFFF", "Cards, panels, default surface.")
prim("neutral", "app-cream", "#F5F2EF", "Dense product background.")
prim("neutral", "cream",     "#FAF7E9", "Warm brand background (site page background, kiosk attract).")
prim("neutral", "mint",      "#E2FFE6", "Green tint surface; ok-status background.")
prim("neutral", "mist",      "#ECECEF", "Cool hairline / quiet fill for data-dense admin.", source=SITE)
prim("neutral", "sand",      "#DCD5B0", "Present in site CSS; role unconfirmed. Not used by any semantic token.", source=SITE, status="unconfirmed")
prim("neutral", "stone",     "#BCBCBC", "Disabled fills, rules. Never text (1.90:1 on white).")
prim("neutral", "grey",      "#7F818A", "Placeholder and disabled text only (3.88:1 on white).", source=SITE)
prim("neutral", "slate",     "#4A4E57", "Neutral secondary text for data-dense surfaces (8.4:1 on white).", source=SITE)
prim("neutral", "charcoal",  "#353535", "Operator navigation chrome.")
prim("neutral", "ink-raised","#242424", "Raised surface in operator dark (KDS).", status=PROP)
prim("neutral", "ink-soft",  "#1B1B1B", "Soft surface in operator dark (KDS).", status=PROP)
prim("neutral", "ink",       "#111111", "Darkest neutral; operator dark surface. Site uses #1E2024 for body ink (see DECISIONS.md).")

for n, h, use in [("sun","#F5C219","nomni ID"),("orange","#F17E36","Payments"),("sky","#3FC3FB","Payments"),
                  ("rose","#EE4B87","Insights"),("teal","#17B3A3","Ordering"),("blue","#3F8AFB","POS"),
                  ("violet","#7F6AD0","Loyalty"),("magenta","#B05EC0","Procurement"),("red","#DE3C3F","Marketing"),
                  ("lime","#A7CC22","Pay"),("gold","#C9AC57","nomni One")]:
    prim("suite", n, h, f"Product suite hue ({use}). Flat, one per surface, pictograms and signals only; never text.")

prim("tint", "yellow", "#FFF4C9", "Warn background.")
prim("tint", "pink",   "#FFD5E5", "Risk background.")
prim("tint", "sky",    "#B8EAF9", "Info background.")
prim("tint", "red",    "#FFCECF", "Danger background.")
prim("tint", "violet", "#DED0FF", "Stepped-back agent background.")
prim("deep", "yellow", "#443600", "Warn foreground.")
prim("deep", "pink",   "#61002B", "Risk foreground.")
prim("deep", "sky",    "#0B5F86", "Info foreground.", status=PROP)
prim("deep", "red",    "#6C090B", "Danger foreground on tint.")
prim("deep", "violet", "#5B49A8", "Stepped-back agent foreground (7.1:1 on white).", status=PROP)
prim("danger", "base",  "#D32F2F", "Destructive action fill (void, refund, delete); white label 4.98:1. Site's form-error red.", source=SITE)
prim("danger", "hover", "#B71C1C", "Destructive hover.", status=PROP)

P["alpha"] = {"$type": "color",
    "seaweed-80": tok(col("#0E3727", .80), "Secondary text on light."),
    "seaweed-68": tok(col("#0E3727", .68), "Muted text on light (min for AA body)."),
    "seaweed-24": tok(col("#0E3727", .24), "Strong border on light."),
    "seaweed-14": tok(col("#0E3727", .14), "Default hairline on light."),
    "seaweed-08": tok(col("#0E3727", .08), "Hover wash on light."),
    "porcelain-80": tok(col("#FFFFFF", .80), "Secondary text on dark."),
    "porcelain-66": tok(col("#FFFFFF", .66), "Muted text on dark."),
    "porcelain-26": tok(col("#FFFFFF", .26), "Strong border on dark."),
    "porcelain-14": tok(col("#FFFFFF", .14), "Hairline on dark."),
    "porcelain-08": tok(col("#FFFFFF", .08), "Hover wash on dark."),
    "cream-66": tok(col("#FAF7E9", .66), "Muted chrome text on Charcoal."),
    "cream-12": tok(col("#FAF7E9", .12), "Active item on Charcoal chrome."),
    "spring-32": tok(col("#2AC864", .32), "Agent glow."),
    "sun-30": tok(col("#F5C219", .30), "Agent needs-you glow."),
    "violet-30": tok(col("#7F6AD0", .30), "Agent stepped-back glow."),
    "shadow-08": tok(col("#0E3727", .08), "Elevation 2 diffuse."),
    "shadow-04": tok(col("#0E3727", .04), "Elevation 1 and 2 contact."),
}

space = {"$type": "dimension", "$description": "8-based with a 4px half-step. The only spacing scale."}
for n, v in [("none",0),("2xs",2),("xs",4),("sm",8),("md",12),("lg",16),("xl",24),("2xl",32),("3xl",48),("4xl",64),("5xl",96)]:
    space[n] = tok(px(v), status=PROP if n == "2xs" else None)

radius = {"$type": "dimension",
    "none": tok(px(0), "Full-bleed."), "sm": tok(px(4), "Inputs and cells in dense admin."),
    "tag": tok(px(5), "Inline tag."), "md": tok(px(12), "Inputs, small cards in touch UI.", PROP),
    "app": tok(px(16), "App-icon squircle, sheets."), "card": tok(px(24), "Cards and panels."),
    "pill": tok(px(999), "Buttons and chips on touch surfaces.")}

size = {"$type": "dimension",
    "control": {"compact": tok(px(32)), "comfortable": tok(px(40)), "touch": tok(px(48), status=PROP), "kiosk": tok(px(64), status=PROP)},
    "row": {"compact": tok(px(40)), "comfortable": tok(px(52)), "touch": tok(px(56), status=PROP), "kiosk": tok(px(72), status=PROP)},
    "target": {"pointer": tok(px(24), "WCAG 2.2 minimum."), "touch": tok(px(48), "Trained staff touch."), "kiosk": tok(px(64), "Public touch.")},
    "measure": {"narrow": tok(px(720)), "prose": tok(px(880)), "content": tok(px(1080)), "wide": tok(px(1280))},
    "grid": {"max": tok(px(1440)), "gutter": tok(px(24)), "margin": tok(px(32))}}

font = {
  "family": {"$type": "fontFamily",
    "brand": tok(["Hanken Grotesk", "system-ui", "sans-serif"], "Everything: display, headings, UI, body. Hanken Grotesk is the brand face: Nomni holds no Macan licence (confirmed 1 Dec 2026)."),
    "serif": tok(["Fraunces", "Georgia", "serif"], "Accent only, at most once per view, upright. Marketing, onboarding, empty states."),
    "mono":  tok(["IBM Plex Mono", "ui-monospace", "Menlo", "monospace"], "Token names, code, literal values.")},
  "weight": {"$type": "fontWeight", "light": tok(300, "Display only. Never body."), "regular": tok(400, "Body minimum in product."),
    "medium": tok(500, "UI labels, nav."), "semibold": tok(600, "Headings."), "bold": tok(700, "The one thing that leads.")}}

def ty(size_px, weight, lh, track_em, desc, fam="brand", status=None, extra=None):
    return tok({"fontFamily": "{font.family.%s}" % fam, "fontSize": px(size_px),
                "fontWeight": "{font.weight.%s}" % weight, "letterSpacing": px(round(size_px * track_em, 2)),
                "lineHeight": lh}, desc, status, extra=extra)

typo = {"$type": "typography",
  "display-l": ty(120, "bold", 1.0, -.03, "Hero anchor. Fluid on web.", extra={"fluid": "clamp(56px, 8vw, 120px)"}),
  "display-s": ty(50, "semibold", 1.1, -.03, "Section opener. Fluid on web.", extra={"fluid": "clamp(32px, 4.4vw, 50px)"}),
  "h1": ty(35, "semibold", 1.1, -.03, "Page title."),
  "h2": ty(24, "semibold", 1.1, -.03, "Section heading."),
  "h3": ty(20, "semibold", 1.1, -.03, "Subsection heading."),
  "h4": ty(18, "semibold", 1.1, -.02, "Body size, set apart by weight."),
  "h5": ty(16, "semibold", 1.1, -.02, "Dense card and table heading."),
  "h6": ty(14, "semibold", 1.1, -.02, "Smallest heading."),
  "body": ty(18, "regular", 1.4, -.02, "Default reading size."),
  "body-s": ty(14, "regular", 1.4, 0, "Helper and secondary text."),
  "label": ty(16, "medium", 1.0, -.02, "Buttons, nav, form labels."),
  "caption": ty(13, "regular", 1.4, 0, "Metadata, timestamps."),
  "overline": ty(12, "medium", 1.4, .06, "Uppercase. Only when it carries context the title can't.", extra={"textTransform": "uppercase"}),
  "eyebrow": ty(14, "medium", 1.4, .06, "Uppercase label above a title.", extra={"textTransform": "uppercase"}),
  "kpi": ty(34, "semibold", 1.0, -.03, "Big figures. Tabular numerals.", status=PROP, extra={"fontVariantNumeric": "tabular-nums"}),
  "price-kiosk": ty(24, "semibold", 1.1, -.02, "Prices on kiosk tiles. Tabular numerals.", status=PROP, extra={"fontVariantNumeric": "tabular-nums"}),
}

shadow = {"$type": "shadow",
  "0": tok([], "Flat. The default: hairlines, not shadows."),
  "1": tok([{"color": "{alpha.shadow-04}", "offsetX": px(0), "offsetY": px(1), "blur": px(2), "spread": px(0)}], "Resting raised element."),
  "2": tok([{"color": "{alpha.shadow-08}", "offsetX": px(0), "offsetY": px(4), "blur": px(12), "spread": px(0)},
            {"color": "{alpha.shadow-04}", "offsetX": px(0), "offsetY": px(1), "blur": px(2), "spread": px(0)}], "Floating: menus, sheets, app-icon badges."),
  "agent": {
    "default": tok([{"color": "{green.spring}", "offsetX": px(0), "offsetY": px(0), "blur": px(0), "spread": px(1)},
                    {"color": "{alpha.spring-32}", "offsetX": px(0), "offsetY": px(0), "blur": px(22), "spread": px(0)}], "Any surface an agent touched."),
    "needs-you": tok([{"color": "{suite.sun}", "offsetX": px(0), "offsetY": px(0), "blur": px(0), "spread": px(1)},
                      {"color": "{alpha.sun-30}", "offsetX": px(0), "offsetY": px(0), "blur": px(22), "spread": px(0)}], "Agent blocked on a decision."),
    "stepped-back": tok([{"color": "{suite.violet}", "offsetX": px(0), "offsetY": px(0), "blur": px(0), "spread": px(1)},
                         {"color": "{alpha.violet-30}", "offsetX": px(0), "offsetY": px(0), "blur": px(22), "spread": px(0)}], "Agent handed control back.")}}

motion = {
  "duration": {"$type": "duration", "1": tok(ms(80), "Hover, micro."), "2": tok(ms(140), "Controls, toggles."),
               "3": tok(ms(220), "Drawers, toasts."), "4": tok(ms(360), "Page, section, an agent acted.")},
  "easing": {"$type": "cubicBezier", "standard": tok([.22, 1, .36, 1], "Enters and moves."),
             "emphasized": tok([.16, 1, .3, 1], "An agent acted."), "exit": tok([.4, 0, 1, 1], "Dismissals.")},
  "spring": {"$type": "number", "$description": "Damping ratio for spring animations (no DTCG spring type yet; consumers map to their engine).",
             "ui": tok(1.0, "No overshoot: UI and text.", PROP), "card": tok(0.8, "One small settle: cards, product tiles.", PROP)}}

primitives = {"$description": "Nomni primitives (Tier 1). Components never read these directly.",
              **P, "space": space, "radius": radius, "size": size, "font": font,
              "typography": typo, "shadow": shadow, "motion": motion}

# ---------------------------------------------------------------- semantic modes
KEYS = None
def semantic(name, desc, m):
    """m: flat dict path -> alias or (alias, desc)."""
    root = {"$description": desc, "color": {"$type": "color"}}
    for path, v in m.items():
        if isinstance(v, tuple): v, d = v
        else: d = None
        node = root["color"]
        parts = path.split(".")
        for p in parts[:-1]: node = node.setdefault(p, {})
        node[parts[-1]] = tok(v, d)
    return root

light = {
 "surface.page": ("{neutral.app-cream}", "App background behind panels."),
 "surface.default": "{neutral.porcelain}", "surface.soft": "{neutral.app-cream}", "surface.raised": "{neutral.porcelain}",
 "surface.tint": "{neutral.mint}", "surface.warm": "{neutral.cream}", "surface.deep": "{green.seaweed}",
 "text.default": "{green.seaweed}", "text.soft": "{alpha.seaweed-80}", "text.muted": "{alpha.seaweed-68}",
 "text.neutral": ("{neutral.slate}", "Neutral secondary for data-dense admin tables."),
 "text.placeholder": ("{neutral.grey}", "Placeholder and disabled only; exempt from 4.5:1."),
 "text.inverse": ("{neutral.porcelain}", "Opposite of text.default (e.g. tooltips)."),
 "text.on-deep": ("{neutral.porcelain}", "Text on surface.deep in every mode."), "text.accent": "{green.fern-deep}", "text.link": "{green.spinach}",
 "border.default": "{alpha.seaweed-14}", "border.strong": "{alpha.seaweed-24}", "border.focus": "{green.fern-deep}",
 "action.primary.bg": "{green.fern-deep}", "action.primary.bg-hover": "{green.fern-deeper}", "action.primary.fg": "{neutral.porcelain}",
 "action.spotlight.bg": ("{green.spring}", "Call to act on an agent proposal; also the site's Green CTA."),
 "action.spotlight.bg-hover": "{green.spring-hover}", "action.spotlight.fg": "{green.seaweed}",
 "action.secondary.fg": "{green.seaweed}", "action.secondary.border": "{alpha.seaweed-24}", "action.secondary.bg-hover": "{alpha.seaweed-08}",
 "action.danger.bg": "{danger.base}", "action.danger.bg-hover": "{danger.hover}", "action.danger.fg": "{neutral.porcelain}",
 "status.ok.bg": "{neutral.mint}", "status.ok.fg": "{green.spinach}", "status.ok.signal": "{green.spring}",
 "status.warn.bg": "{tint.yellow}", "status.warn.fg": "{deep.yellow}", "status.warn.signal": "{suite.sun}",
 "status.risk.bg": "{tint.pink}", "status.risk.fg": "{deep.pink}", "status.risk.signal": "{suite.rose}",
 "status.info.bg": "{tint.sky}", "status.info.fg": "{deep.sky}", "status.info.signal": "{suite.sky}",
 "status.danger.bg": "{tint.red}", "status.danger.fg": "{deep.red}", "status.danger.signal": "{danger.base}",
 "agent.stepped-back.bg": "{tint.violet}", "agent.stepped-back.fg": "{deep.violet}",
 "chrome.bg": ("{neutral.charcoal}", "Nav shell. Does not flip with body mode."),
 "chrome.fg": "{neutral.cream}", "chrome.fg-soft": "{alpha.cream-66}", "chrome.active": "{alpha.cream-12}",
}
dark = dict(light)
dark.update({
 "surface.page": "{neutral.ink}", "surface.default": "{neutral.ink-soft}", "surface.soft": "{neutral.ink}", "surface.raised": "{neutral.ink-raised}",
 "surface.tint": "{green.seaweed}", "surface.warm": "{neutral.ink-raised}",
 "text.default": "{neutral.porcelain}", "text.soft": "{alpha.porcelain-80}", "text.muted": "{alpha.porcelain-66}",
 "text.neutral": "{neutral.mist}", "text.placeholder": "{neutral.grey}",
 "text.inverse": "{green.seaweed}", "text.accent": "{green.spring}", "text.link": "{green.spring}",
 "border.default": "{alpha.porcelain-14}", "border.strong": "{alpha.porcelain-26}", "border.focus": "{green.spring}",
 "action.secondary.fg": "{neutral.porcelain}", "action.secondary.border": "{alpha.porcelain-26}", "action.secondary.bg-hover": "{alpha.porcelain-08}",
 "chrome.bg": "{neutral.ink}",
})
hc = dict(light)
hc.update({
 "surface.page": "{neutral.porcelain}", "text.soft": "{green.seaweed}", "text.muted": "{green.seaweed}",
 "text.neutral": "{neutral.ink}", "text.accent": "{green.spinach}",
 "border.default": "{green.seaweed}", "border.strong": "{green.seaweed}", "border.focus": "{neutral.ink}",
 "action.primary.bg": "{green.spinach}", "action.primary.bg-hover": "{green.seaweed}",
 "action.secondary.border": "{green.seaweed}", "chrome.bg": "{neutral.ink}", "chrome.fg": "{neutral.porcelain}", "chrome.fg-soft": "{neutral.porcelain}",
})
guest = dict(light)
guest.update({
 "surface.page": ("{neutral.cream}", "Kiosk attract and Nomni-owned guest moments."),
 "surface.soft": "{neutral.cream}",
 "action.primary.bg": ("{green.spring}", "Default guest CTA = site pill: Nomni Green fill + Forest label. Replaced by the merchant colour."),
 "action.primary.bg-hover": "{green.spring-hover}", "action.primary.fg": "{green.seaweed}",
 "text.accent": "{green.fern-deep}",
})

modes = {
 "operator-light": ("Operator expression, light. POS, admin, Procure, Insights.", light),
 "operator-dark": ("Operator expression, dark (draft). KDS, low-light bars.", dark),
 "guest-default": ("Guest expression with Nomni's own skin, used until a merchant theme is applied. Merchant overrides: action.primary.*, text.accent, surface.page, border.focus (see theming contract).", guest),
 "high-contrast": ("Operator high contrast (glare, accessibility setting).", hc),
}

density = {}
for d, extra in [("compact", "Dense admin tables."), ("comfortable", "Default desk and tablet."),
                 ("touch", "POS, handheld (trained staff)."), ("kiosk", "Public self-order kiosk.")]:
    tgt = {"compact": "pointer", "comfortable": "pointer", "touch": "touch", "kiosk": "kiosk"}[d]
    density[d] = {"$description": f"Density: {d}. {extra}", "density": {"$type": "dimension",
        "control-h": tok("{size.control.%s}" % d), "row-h": tok("{size.row.%s}" % d),
        "target-min": tok("{size.target.%s}" % tgt)}}

resolver = {
 "$schema": "https://www.designtokens.org/schemas/2025.10/resolver.json",
 "name": "Nomni Kit tokens", "version": "2025.10",
 "description": "Primitives, then one mode and one density. Defaults: operator-light, comfortable.",
 "sets": {"primitives": {"sources": [{"$ref": "primitives.tokens.json"}]}},
 "modifiers": {
   "mode": {"contexts": {k: [{"$ref": f"modes/{k}.tokens.json"}] for k in modes}, "default": "operator-light"},
   "density": {"contexts": {k: [{"$ref": f"density/{k}.tokens.json"}] for k in density}, "default": "comfortable"}},
 "resolutionOrder": [{"$ref": "#/sets/primitives"}, {"$ref": "#/modifiers/mode"}, {"$ref": "#/modifiers/density"}]}

# ---------------------------------------------------------------- write DTCG
def dump(path, obj):
    full = os.path.join(HERE, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f: json.dump(obj, f, indent=2, ensure_ascii=False); f.write("\n")

dump("primitives.tokens.json", primitives)
sem = {}
for k, (d, m) in modes.items():
    sem[k] = semantic(k, d, m); dump(f"modes/{k}.tokens.json", sem[k])
for k, v in density.items(): dump(f"density/{k}.tokens.json", v)
dump("nomni.resolver.json", resolver)

# ---------------------------------------------------------------- resolve
def flat(node, prefix=""):
    out = {}
    for k, v in node.items():
        if k.startswith("$"): continue
        if isinstance(v, dict) and "$value" in v: out[prefix + k] = v
        elif isinstance(v, dict): out.update(flat(v, prefix + k + "."))
    return out

PF = flat(primitives)
def resolve(ref, table, seen=()):
    if isinstance(ref, str) and ref.startswith("{"):
        key = ref[1:-1]
        if key in seen: raise ValueError("cycle " + key)
        if key not in table: raise KeyError("unresolved alias " + ref)
        return resolve(table[key]["$value"], table, seen + (key,))
    return ref

def rgba(v):
    c = [round(x * 255) for x in v["components"]]; return c, v.get("alpha", 1)
def over(fg, bg):
    (c, a), (b, _) = fg, bg
    return [round(a * c[i] + (1 - a) * b[i]) for i in range(3)], 1
def lum(c):
    s = [x / 255 for x in c]; s = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in s]
    return .2126 * s[0] + .7152 * s[1] + .0722 * s[2]
def ratio(a, b):
    x, y = sorted([lum(a), lum(b)], reverse=True); return (x + .05) / (y + .05)

PAIRS = [  # fg, bg, min, note
 ("text.default", "surface.default", 4.5, "body"), ("text.default", "surface.page", 4.5, "body"),
 ("text.soft", "surface.default", 4.5, "body"), ("text.soft", "surface.page", 4.5, "body"),
 ("text.muted", "surface.default", 4.5, "body"), ("text.muted", "surface.page", 4.5, "body"),
 ("text.neutral", "surface.default", 4.5, "body"), ("text.accent", "surface.default", 4.5, "body"),
 ("text.accent", "surface.page", 4.5, "body"), ("text.link", "surface.default", 4.5, "body"),
 ("text.default", "surface.tint", 4.5, "body"), ("text.on-deep", "surface.deep", 4.5, "body"),
 ("text.placeholder", "surface.default", 3.0, "placeholder (exempt; 3:1 floor)"),
 ("border.focus", "surface.default", 3.0, "focus ring, non-text"), ("border.focus", "surface.page", 3.0, "focus ring, non-text"),
 ("action.primary.fg", "action.primary.bg", 4.5, "button label"), ("action.primary.fg", "action.primary.bg-hover", 4.5, "button label"),
 ("action.spotlight.fg", "action.spotlight.bg", 4.5, "button label"), ("action.spotlight.fg", "action.spotlight.bg-hover", 4.5, "button label"),
 ("action.secondary.fg", "surface.default", 4.5, "button label"),
 ("action.danger.fg", "action.danger.bg", 4.5, "button label"), ("action.danger.fg", "action.danger.bg-hover", 4.5, "button label"),
 ("status.ok.fg", "status.ok.bg", 4.5, "status"), ("status.warn.fg", "status.warn.bg", 4.5, "status"),
 ("status.risk.fg", "status.risk.bg", 4.5, "status"), ("status.info.fg", "status.info.bg", 4.5, "status"),
 ("status.danger.fg", "status.danger.bg", 4.5, "status"),
 ("agent.stepped-back.fg", "agent.stepped-back.bg", 4.5, "status"),
 ("chrome.fg", "chrome.bg", 4.5, "nav"), ("chrome.fg-soft", "chrome.bg", 4.5, "nav"),
]

report = ["# Contrast report", "", "Generated by `build.py`. WCAG 2 contrast ratio; alpha colours are composited over their background (and that background over `surface.default` if it is itself translucent).", ""]
fails = []
for k, s in sem.items():
    table = dict(PF); table.update({f"color.{p}": v for p, v in flat(s["color"]).items()})
    for p in flat(s["color"]): resolve("{color.%s}" % p, table)  # every alias resolves
    report += [f"## {k}", "", "| Foreground | Background | Ratio | Needs | Result |", "|---|---|---:|---:|---|"]
    base = rgba(resolve("{color.surface.default}", table))
    for fg, bg, need, note in PAIRS:
        b = rgba(resolve("{color.%s}" % bg, table))
        if b[1] < 1: b = over(b, base)
        f = over(rgba(resolve("{color.%s}" % fg, table)), b)
        r = ratio(f[0], b[0]); ok = r >= need
        if not ok: fails.append((k, fg, bg, round(r, 2)))
        report.append(f"| `{fg}` | `{bg}` | {r:.2f} | {need} ({note}) | {'Pass' if ok else '**Fail**'} |")
    report.append("")
with open(os.path.join(HERE, "CONTRAST.md"), "w") as f: f.write("\n".join(report))

# ---------------------------------------------------------------- CSS
def cssname(path): return "--" + path.replace(".", "-")
def cssval(v, table):
    v = resolve(v, table) if isinstance(v, str) and v.startswith("{") else v
    if isinstance(v, dict) and "colorSpace" in v:
        c, a = rgba(v); return v["hex"] if a == 1 else f"rgba({c[0]},{c[1]},{c[2]},{a})"
    if isinstance(v, dict) and "unit" in v: return f"{v['value']}{v['unit']}"
    if isinstance(v, list) and len(v) == 4 and all(isinstance(x, (int, float)) for x in v): return "cubic-bezier(%s)" % ", ".join(map(str, v))
    if isinstance(v, list) and all(isinstance(x, str) for x in v): return ", ".join(f'"{x}"' if " " in x else x for x in v)
    if isinstance(v, list): return ", ".join("{}{} {} {} {} {}".format("inset " if s.get("inset") else "", cssval(s["offsetX"], table), cssval(s["offsetY"], table), cssval(s["blur"], table), cssval(s["spread"], table), cssval(s["color"], table)) for s in v) or "none"
    if isinstance(v, dict) and "fontFamily" in v:
        return f"{cssval(v['fontWeight'], table)} {cssval(v['fontSize'], table)}/{v['lineHeight']} {cssval(v['fontFamily'], table)}"
    return str(v)

lines = ["/* Nomni Kit tokens — generated by build.py from DTCG files. Proposed, 1 Dec 2026. */", ":root {"]
for p, t in PF.items():
    lines.append(f"  {cssname(p)}: {cssval(t['$value'], PF)};")
    if p.startswith("typography."):
        lines.append(f"  {cssname(p)}-tracking: {cssval(t['$value']['letterSpacing'], PF)};")
        fl = t.get("$extensions", {}).get(EXT, {}).get("fluid")
        if fl: lines.append(f"  {cssname(p)}-fluid-size: {fl};")
lines.append("}")
for k, s in sem.items():
    table = dict(PF); table.update({f"color.{p}": v for p, v in flat(s["color"]).items()})
    sel = ':root, [data-mode="operator-light"]' if k == "operator-light" else f'[data-mode="{k}"]'
    lines.append(f"{sel} {{")
    if k == "operator-dark": lines.append("  color-scheme: dark;")
    for p, t in flat(s["color"]).items(): lines.append(f"  {cssname('color.' + p)}: {cssval(t['$value'], table)};")
    lines.append("}")
for k, s in density.items():
    sel = ':root, [data-density="comfortable"]' if k == "comfortable" else f'[data-density="{k}"]'
    lines.append(f"{sel} {{")
    for p, t in flat(s["density"]).items(): lines.append(f"  {cssname('density.' + p)}: {cssval(t['$value'], PF)};")
    lines.append("}")
lines.append("@media (prefers-reduced-motion: reduce) { :root { --motion-duration-1: 0ms; --motion-duration-2: 0ms; --motion-duration-3: 0ms; --motion-duration-4: 0ms; } }")
os.makedirs(os.path.join(HERE, "build"), exist_ok=True)
with open(os.path.join(HERE, "build", "nomni-tokens.css"), "w") as f: f.write("\n".join(lines) + "\n")

n = len(PF) + sum(len(flat(s["color"])) for s in sem.values()) + sum(len(flat(d["density"])) for d in density.values())
print(f"primitives {len(PF)}, semantic per mode {len(light)}, total {n}")
print("contrast failures:", fails or "none")
