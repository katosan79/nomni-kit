# Token decisions (1 Dec 2026)

## Follows v2.6.1
- Names and values match the live v2.6.1 system. Where Kit's earlier tokens differed (t-shirt spacing, pill buttons, Fern Deep as the primary, custom operator/guest modes, touch and kiosk densities), Kit now follows v2.6.1.
- Primary button: `--btn-primary-bg` Fern #129B41 with white, as v2.6.1 specifies.
- Densities: comfortable and compact only. Touch and kiosk sizing moves to `platform.tokens.json` as minimum targets, which is how v2.6.1 expresses it.
- Agents: the 11 v2.6.1 agents and their hue tokens (Sloan, Cyrus, Mara, Tessa, Otto, Cassian, Phoebe, Faye, Reza, Pax, Wren).
- `--nomni-cream` is #F5F2EF (app cream) and `--nomni-bone` is #FAF7E9, as the v2.6.1 code has it, even though the docs table labels #FAF7E9 "cream".

## Suggested back to the design system team
1. **Primary button contrast.** White on Fern is 3.63:1. Use Fern Deep #0E7F34 (5.12:1) or bold 18.7px+ labels. Token: `--kit-btn-primary-bg`.
2. **`--text-muted` resolves to 3.35:1** on white (docs say 4.6:1). Darken it or keep it to 18px+.
3. **`--status-neutral-fg` on its background is 3.69:1.** Darken a step.
4. **Dark `--text-muted` is 4.07:1** on `--surface`. Lighten a step.
5. **Menu agent hue** `--agent-menu` #A6964F with white initials is 2.96:1. Use ink initials (6.38:1) or darken.
6. **Exported tokens.css** omits `--nomni-fern` and `--nomni-charcoal`; the live system uses both.
7. **`--focus-ring`** in the export references `--spring`, which the export doesn't define.
8. **Gradients.** v2.6.1 allows one hero gradient and none on chrome. Kit proposes two named gradients (soft mint for calm moments, deep forest for operator chrome), never behind numbers, keys or tables.
9. **Venue theming** for guest screens isn't in v2.6.1. Kit proposes `--venue-color`, derived `--venue-label` and `--venue-accent-text` with a 4.5:1 guard, and three corner presets.
