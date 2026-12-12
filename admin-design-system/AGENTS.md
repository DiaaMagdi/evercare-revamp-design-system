# Instructions for engineers and AI coding agents

This directory is the complete repository root. It can be renamed, cloned on its own, extracted from a release or vendored beneath another project. Do not depend on files in the parent workspace. Start with `design-system.json` for the exact version, entry points, canonical sources and runtime load order.

## Consuming the system in another project

1. Read `README.md`, `docs/consuming.md`, `docs/branding-decisions.md`, `docs/responsive-rules.md`, `docs/accessibility-rules.md` and the relevant component contracts before implementing UI.
2. Obtain the **whole repository at a pinned tag/commit or the complete release ZIP**. Do not scrape the website, reconstruct CSS from screenshots or download assets individually. Do not track a moving default branch in production.
3. Prefer `python3 tools/vendor.py --dest <consumer>/vendor/evercare` from the pinned checkout. It copies the complete reusable system and writes `evercare.lock.json` with the version and file hashes. Commit the vendored files and lock in the consumer. Alternatively use a Git submodule pinned to a reviewed commit.
4. Import `styles/evercare.css` once. It loads the generated tokens and shared component styles using relative imports. Do not import `styles/docs.css` unless building the reference shell; it is already available when reusing complete examples.
5. Load the ordered scripts listed in `design-system.json` after the body exists. Set `<body data-base="./vendor/evercare/">` (or the correct relative location of this repository from the consuming page) before loading `core.js`. This is the asset/template base, not a server root. Include icons once per document.
6. Use real markup from the component's Implementation disclosure or `DS.demo(componentId)`, then call `DS.init(root)` after insertion. `starter/index.html` is a complete copyable composition. Demo fixtures are not business data: connect real state, authorization and persistence in the consuming application.
7. Use semantic tokens such as `--action`, `--text`, `--surface`, `--border-control` and `--focus`. Reuse the supplied classes/markup before inventing a variant. Preserve labels, native semantics, focus behavior, live status messages and documented mobile/RTL states when porting behavior to a framework.
8. Read `assets/asset-manifest.json` before choosing assets. Keep supplied logo geometry unchanged, retain license notices, and use the inline SVG symbol installer or supplied SVG files. Do not fetch font/photo URLs from the old newsletter or fabricate official brand variations.
9. Keep consumer-specific overrides in the consumer's own stylesheet loaded after the system. Never edit vendored files silently. Propose general changes upstream; track a deliberate fork explicitly if necessary.
10. Before upgrading, read `CHANGELOG.md` and `docs/versioning.md`. Run `vendor.py --dest ... --check`, then install the reviewed release with `--update`. Updates refuse modified/missing managed files and conflicting new paths. Resolve local customizations before retrying; there is no force-overwrite flag.

A consumer's own repository instructions remain applicable. This AGENTS.md governs this design-system tree and describes its contract; it does not override application architecture, permissions or a user's explicit instructions.

## Canonical sources and generated outputs

| Edit here | Generate / consume |
|---|---|
| `design-system.json` | `scripts/version.js`, displayed release identifiers, release/lock metadata |
| `tokens/design-tokens.json` | `tokens/design-tokens.css` via `tools/build_tokens.py` |
| `tools/build_catalog.py` curated inventory | `components/component-registry.json`, `scripts/catalog.js`, `docs/component-specifications.md`, standalone component HTML |
| `assets/icons/<name>.svg` and `names.json` | Both SVG sprites and `scripts/icons.js` via `tools/build_icons.py`; keep the asset manifest consistent |
| `styles/system.css` | Shared component appearance; `styles/evercare.css` is the stable CSS entry point |
| `scripts/demos.js` | Reusable markup specimens |
| `scripts/core.js`, `scripts/enhancements.js` | Reusable state, focus, form and overlay behavior |
| `docs/*.md` (except generated component specifications) | Normative UX rules and rationale |

Do not edit generated files alone. Run `python3 tools/build.py` after changing their canonical inputs. `python3 tools/build.py --check` fails on drift without changing the original checkout. Update specs, examples, tests and changelog together when changing a contract.

## Invariants

- Accessibility and functional correctness take priority over brand cosmetics.
- 14px minimum UI text, 16px body/mobile input, 44px control targets; comfortable and compact density do not reduce these requirements.
- Support 320px reflow, intentional table scrolling, visible keyboard focus, dark/light themes, reduced motion and logical RTL placement.
- Shared styles reference semantic tokens. Do not copy newsletter width/type limitations or add unexplained one-off colors and spacing.
- Never invent an approved logo, font license, API success, production role policy or accessibility certification.
- Runtime files use relative paths and require no CDN/network/build. Browser QA resolves paths relative to its module, so it also runs under repository subpaths.
- Keep `.git`, credentials, local environment files, caches and earlier archives out of releases. Use the allowlisted packaging tool.
- Demo global listeners are a buildless reference. In a framework, preserve behavior using framework lifecycle/cleanup; do not double-register listeners or overwrite the entire app with fixture markup.

## Verification before handing off a change

Run from the repository root (Python 3.9+ standard library only):

```sh
python3 tools/build.py --check
python3 tools/validate.py
python3 -m unittest discover -s tests -v
```

Check JavaScript syntax with Node when available. For UI changes, serve the repo with `python3 -m http.server 8765`, use the browser checks described in `docs/consuming.md`, and test affected interactions at the documented widths. Verify standalone-file use and a nested URL prefix after changes to assets/paths. Record exact tests and remaining limitations; do not call automated checks WCAG certification.

## Versioning and sharing

Use the source directory as the complete handoff. Create a ZIP only when you need to share it. See [distribution](docs/distribution.md).

`design-system.json.version` is the only authoritative release version. Use semantic `MAJOR.MINOR.PATCH` and Git tag `vMAJOR.MINOR.PATCH`; never move a released tag. Public contracts include token names/meanings, entrypoint paths, reusable classes/markup, JS usage, assets and UX behavior. Breaking changes need a major release and migration guidance. See `docs/versioning.md` for examples, deprecation and release steps.

The optional private npm package contains runtime files for apps, not the full reference and specifications. Read `docs/npm-package.md` before using or publishing it. Its version is synchronized from `design-system.json` by `tools/build_version.py`; do not edit that version independently.

The directory is ready to become its own repository; the containing workspace is not required. GitHub publication is a separate action and is not implied by local preparation. Preserve the licensing scope in `LICENSE.md`; source availability does not turn proprietary Evercare artwork into public-domain assets.
