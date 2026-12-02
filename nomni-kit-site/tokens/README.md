# Nomni tokens (Design System v2.6.1 + Kit)

These tokens mirror **Nomni Design System v2.6.1**, the source of truth, using the same CSS names (`--nomni-*`, `--text`, `--surface`, `--btn-primary-bg`, `--space-1…12`, `--radius-md` and so on). Kit additions live in `kit.tokens.json`, are marked `"status": "kit-proposed"` and are suggestions back to the design system team until adopted.

Realigned 1 Dec 2026 from the live v2.6.1 docs. The earlier v2.4-based set is in `_archive-v2.4/`.

| File | What's in it |
|---|---|
| `primitives.tokens.json` | v2.6.1 colours, the 11 agent hues, chart, radius, space, measure, shadow, motion, type, the two sanctioned gradients |
| `modes/light.tokens.json`, `modes/dark.tokens.json` | v2.6.1 semantic aliases (surface, chrome, shell, text, border, status, button) |
| `density/comfortable`, `density/compact` | `--control-h`, `--row-h`, `--pad-control-y` |
| `platform.tokens.json` | Minimum tap target and base text per surface, from the v2.6.1 Platforms matrix |
| `kit.tokens.json` | Kit proposals: venue theming slots, two gradients, text-safe primary button, menu-agent initials |
| `nomni.resolver.json` | DTCG 2025.10 resolver: theme (light, dark) × density (comfortable, compact) |
| `build/nomni-tokens.css` | Everything as CSS custom properties, with `[data-theme="dark"]` and `[data-density="compact"]` |
| `CONTRAST.md` | Contrast for the key pairs, generated |

Run `python3 build.py` to regenerate. Use `data-theme` and `data-density` on the root element, exactly as v2.6.1 does.
