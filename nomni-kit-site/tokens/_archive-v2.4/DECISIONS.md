# Token decisions (1 Dec 2026)

**Rule agreed today:** the Figma-derived Nomni Design System (v2.3 artifact + v2.4 proposal) is the brand foundation. nomni.ai site values fill gaps only. Everything new is tagged `"status": "proposed"` in `$extensions.ai.nomni`.

## Conflicts between Figma system and nomni.ai (need brand sign-off)

| # | Topic | Figma system | nomni.ai site | Token set uses | Why |
|---|---|---|---|---|---|
| 1 | Primary button | Fern (v2.3) → Fern Deep + white (v2.4) | Nomni Green fill + Forest label (5.99:1) | **Both, by role.** Operator primary = Fern Deep + white (5.12:1). `action.spotlight` = Green + Seaweed: agent "act" button and the site-style CTA. Guest default primary = Green + Seaweed. | Figma first for operator; the site pill keeps its place where Nomni speaks to guests. |
| 2 | Ink | #111111 | #1E2024 (hero, body) | #111111 | Figma first. #1E2024 not added. |
| 3 | Greys | Stone, Charcoal, App cream | Slate, Grey, Mist, Sand | Figma set + Slate (`text.neutral`), Grey (placeholder only), Mist (dark-mode neutral text), Sand (primitive only, unused) | Figma has no mid-grey text colour for dense admin tables. |
| 4 | Fraunces | Upright, once per view | Italic kicker words | Upright (`font.family.serif` description) | Figma first. Marketing may differ; product follows Figma. |
| 5 | Body weight | 400 | 300 | 400 minimum, 300 display only | Both handover and Figma agree. |
| 6 | Spacing | 4/8-based t-shirt scale | Loose 10-based (10/20/30/50) | t-shirt scale + new `2xs` 2px | Figma first. |
| 7 | Radius | pill 999, card 24, app 16, tag 5 | pill 30 (44px tall), cards 15–20 | Figma + new `md` 12px for touch inputs | Figma first. |
| 8 | Danger red | Marketing Red #DE3C3F (suite hue), Rose for risk | #D32F2F (form error, inferred) | Site #D32F2F as `danger.base` (white label 4.98:1) | Figma has no destructive-action colour. |

## Resolved

- **Typeface (1 Dec 2026):** Nomni holds no Macan licence. Hanken Grotesk (open source) is the brand face everywhere; Macan removed from all font stacks.

## New (proposed) values

| Token | Value | Reason |
|---|---|---|
| `green.fern-deep` / `fern-deeper` | #0E7F34 / #0B7230 | Text-safe brand green (5.12 / 6.06:1 on white). Answers handover Phase 1 "derive a text-safe green". |
| `green.spring-hover` | #25B85B | Hover for Green fills. |
| `deep.sky` | #0B5F86 | Info text on sky tint (5.40:1). |
| `deep.violet` | #5B49A8 | Stepped-back agent text (7.1:1). |
| `danger.hover` | #B71C1C | Destructive hover. |
| `neutral.ink-soft` / `ink-raised` | #1B1B1B / #242424 | Operator dark (KDS) surfaces. |
| `size.control/row` touch + kiosk | 48/56, 64/72 | Density steps for POS and kiosk (targets 48 / 64 from the system README). |
| `typography.kpi`, `price-kiosk` | 34/600, 24/600, tabular | Big figures and kiosk prices. |
| `motion.spring.ui` / `card` | damping 1.0 / 0.8 | Handover principle 7. DTCG has no spring type: stored as numbers. |

## Modes

- `operator-light` (default): POS, admin, Procure, Insights.
- `operator-dark` (**draft**): KDS and low-light bars. Chrome goes Ink.
- `guest-default`: Nomni's own guest skin (Cream page, Green + Seaweed CTA) until a merchant theme is applied. The merchant theming contract (next task) overrides `action.primary.*`, `text.accent`, `surface.page`, `border.focus`.
- `high-contrast`: solid text, Seaweed borders, Spinach primary.
- Density is a separate modifier: `compact`, `comfortable` (default), `touch`, `kiosk`.

## Not done yet

- Data-viz palette: suite hues fail 3:1 against white for chart marks (Sun 1.66, Sky 2.02). Needs a dedicated, validated set.
- Dark mode for guest surfaces.
- Merchant contrast guard (handover step 5).
- `neutral.sand` role and the extra site fonts (handover open question 2).
- Hanken Grotesk licence check for native apps/kiosks and SEA language coverage (handover open question 3).
- Suite-hue assignments copy the v2.3 README ("Payments Orange/Sky", "Pay Lime"); two hues for payments needs confirming.
