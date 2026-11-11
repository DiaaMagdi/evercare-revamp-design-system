# Typography specification

## Identity and font delivery

Newsletter identity uses TheSansArabic. Source font URLs do not establish permission to redistribute binaries. This package uses the installed system UI stack for English and Tahoma/Arial for Arabic; no remote fonts or third-party CDN are required. `assets/fonts/README.md` explains the licensed-font integration boundary. Do not call fallback glyphs an exact TheSansArabic match.

Root: 16px. Scale uses rem, not fixed px text. Minimum readable UI text 14px is a project rule, not a claim about a universal WCAG minimum font size. Arabic uses 1.7 line-height, no positive letter spacing, and no synthetic decorative treatment. English headings use -0.03em tracking; ordinary copy uses normal tracking.

| Style | Size desktop / mobile | Weight | Line height | Tracking | Usage |
|---|---|---|---|---|---|
| Documentation display | 48 / 36px (40px intermediate) | 700 | 1.2 | -0.045em | One short introductory heading, not operational data |
| Page heading | 32 / 28px | 700 | 1.2 | -0.03em | Single h1 per page |
| Section heading | 24 / 24px | 700 | 1.2 | -0.03em | Major content grouping, h2 |
| Component heading | 18 / 18px | 700 | 1.2 | normal | Card, component or field group title |
| Body | 16 / 16px | 400 | 1.5 | normal | Primary copy and form values |
| Long-form body | 16 / 16px | 400 | 1.7 | normal | Documentation, policy, instructions; max 75ch |
| Field label | 14 / 14px | 600 | 1.5 | normal | Persistent label above every control |
| Form input | 16 / 16px | 400 | 1.5 | normal | Prevent small mobile input text; never shrink to fit |
| Button/navigation | 14 / 14px | 600 | 1.5 | normal | Action label, tab, sidebar link |
| Table body | 14 / 14px | 400 | 1.5 | normal | Dense data; headers 600 |
| Helper | 14 / 14px | 400 | 1.5 | normal | Hints, requirements, instructions |
| Caption/metadata | 14 / 14px | 400 | 1.5 | normal | Timestamp, source note, secondary context |
| Error message | 14 / 14px | 400 | 1.5 | normal | Specific correction, danger semantic text |
| KPI | 32 / 24px | 600 | 1.5 | -0.03em | One prominent numeric value; tabular-nums |
| Numeric/financial | 14–16 / same | 400–600 | 1.5 | normal | Tabular-nums, explicit units, inline-end alignment |
| Link | inherit context, minimum 14px | inherit | inherit | inherit | Action semantic color and visible underline; clear wording |
| Code/token | 14 / 14px | 400 | 1.7 | normal | Monospace stack; wrap long tokens or use local scroller |
| Eyebrow | 14 / 14px | 600 | 1.5 | 0.06em Latin only | Short section label; avoid long uppercase text |

Names, IDs, labels and values must not become inaccessible through ellipsis. Prefer wrapping; for truly dense truncated content provide an accessible full-value expansion. Headings describe purpose, not visual size. Do not skip heading levels for appearance. Numbers are displayed using Intl and kept canonical in storage. Use bdi for mixed-language identifiers. Never render operational text as an image.
