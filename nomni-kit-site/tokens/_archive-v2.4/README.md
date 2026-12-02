# Nomni Kit: tokens (proposed)

W3C DTCG 2025.10 token set for Nomni Kit. One system, two expressions: operator (Nomni) and guest (merchant).

| File | What |
|---|---|
| `primitives.tokens.json` | Tier 1: colour, space, radius, size, type, shadow, motion |
| `modes/*.tokens.json` | Tier 2 semantic colour per mode: operator-light, operator-dark (draft), guest-default, high-contrast |
| `density/*.tokens.json` | compact, comfortable, touch, kiosk |
| `nomni.resolver.json` | DTCG resolver: primitives → mode → density |
| `build/nomni-tokens.css` | CSS variables. Switch with `data-mode` and `data-density` |
| `CONTRAST.md` | Every text/fill pair in every mode, computed |
| `DECISIONS.md` | Figma-vs-site conflicts and new values to sign off |
| `build.py` | Source of all of the above. Edit here, then `python3 build.py` |

Components read semantic tokens (`--color-*`, `--density-*`) only, never primitives.
