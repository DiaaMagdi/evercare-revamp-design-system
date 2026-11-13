# Evercare Admin Design System

A portable, offline-first source of truth for Evercare frontend engineers and AI coding agents. **Prepared release 1.1.0**; the canonical version and entry points are in [design-system.json](design-system.json).

**Start here:** [AGENTS.md](AGENTS.md) · [Consume in another project](docs/consuming.md) · [Versioning](docs/versioning.md) · [Changelog](CHANGELOG.md)

A private npm runtime package is also [configured for app installs](docs/npm-package.md). Check GitHub Packages for published versions. Agents should still read this complete repository; the npm package is for apps that need versioned runtime files.

## Open the reference

Open `index.html` directly. No build, package installation, CDN or remote fonts are required. Alternatively, from **this repository root**, regardless of its folder name:

```sh
python3 -m http.server 8765
```

Visit `http://localhost:8765/`. The same files work under a nested URL prefix. JavaScript is required for interactive examples; Markdown specifications remain separately readable.

## Reuse the whole system

From a complete checkout or extracted release pinned to a reviewed tag/commit:

```sh
python3 tools/vendor.py --dest ../my-admin/vendor/evercare
python3 tools/vendor.py --dest ../my-admin/vendor/evercare --check
```

This copies all reusable files together and records the version and file hashes in `evercare.lock.json`. Commit the vendor directory and lock in the consumer. Use `--update` from a newly reviewed release to upgrade; modified managed files and path collisions are refused. Git submodules are an alternative. See [consumption instructions](docs/consuming.md) for exact HTML/framework integration and update behavior.

Import **`styles/evercare.css`** once to get tokens and reusable component styles. Load the scripts in `design-system.json.runtime.javascriptOrder`, with `body[data-base]` set to the repository's relative asset root. Reuse actual component markup and behavior; do not reconstruct styles from screenshots. [starter/index.html](starter/index.html) is a complete working consumer composition.

Consumer-specific overrides live outside the vendor tree and load after shared CSS. General changes belong upstream. The buildless `DS` API is a reference implementation, not a framework-specific package; port event lifecycle correctly when adopting it into React/Vue/Svelte.

## Contents and canonical sources

| Path | Role |
|---|---|
| `AGENTS.md` | Consumption rules, invariants, sources of truth and verification instructions |
| `design-system.json` | Canonical version, entry points, runtime order, provenance and distribution allowlist |
| `package.json` | Private npm runtime package metadata; its version is generated from `design-system.json` |
| `tokens/design-tokens.json` | Authoritative primitive/semantic/layout/type/theme/density tokens |
| `tokens/design-tokens.css` | Generated token CSS |
| `styles/evercare.css`, `styles/system.css` | Stable CSS entry point and shared component styling |
| `scripts/core.js`, `demos.js`, `enhancements.js` | Reusable behavior, markup and form/focus lifecycle |
| `components/component-registry.json` | 62 generated machine-readable contracts |
| `components/reusable-component-examples/` | 62 standalone rendered components with implementation contracts |
| `examples/admin-page-examples/` | Seven complete frontend page templates |
| `assets/asset-manifest.json` | Every asset's path, usage, dimensions, variations and license/provenance |
| `docs/` | Normative UX specs, source decisions and verification evidence |
| `tools/` | Deterministic generation, validation, vendor installation and release packaging |
| `tests/`, `.github/workflows/validate.yml` | Portability/update regression checks and repository CI |

The package includes 59 SVG icons, inline/external sprites, two untouched source logos, three utility illustrations and a favicon. No individual asset download is needed. The complete source of truth includes behavior and UX specifications as well as visual tokens.

## Change and verify

Python tooling uses only the standard library, Python 3.9+. Node is only needed for optional/local JavaScript syntax checking; CI checks syntax too.

```sh
python3 tools/build.py
python3 tools/build.py --check
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/package.py
```

Edit canonical sources listed in AGENTS.md, not generated files alone. Build checking regenerates into a temporary renamed checkout and fails on drift without altering the original. Tests cover isolated repositories, packaging exclusions, pinned copies, protected updates and conflicts. Browser-check instructions in [consuming.md](docs/consuming.md) cover the reference and examples at root or nested URL prefixes. The [completeness audit](docs/completeness-audit.md) records original UI coverage; [repository portability audit](docs/repository-portability-audit.md) records this release's repository verification.

## Share or publish to GitHub

**This directory is the repository root.** It has no runtime or tooling dependency on its parent workspace. Copy/extract it including dotfiles, then initialize/connect Git as appropriate. No repository or release has been published by preparing these files.

`python3 tools/package.py` creates `dist/evercare-admin-design-system-1.1.0.zip` plus a SHA-256 checksum. The ZIP includes the complete allowlisted repository, including AGENTS.md and GitHub workflow, with a hash manifest and verified CRC. Git metadata, local environment files, caches and previous ZIPs are excluded. Generated archives stay out of commits; share them as release/CI artifacts. GitHub's normal source ZIP is also immediately usable because runtime/generated files are committed.

Follow [distribution](docs/distribution.md), [versioning](docs/versioning.md) and [contribution](CONTRIBUTING.md) guidance. Pin immutable `vMAJOR.MINOR.PATCH` tags or commits in consumers; do not silently track the default branch.

## Themes, localization and boundaries

Use `data-theme="light|dark"` and `data-density="comfortable|compact"` on the document root. Set `lang="ar" dir="rtl"` for translated content; the reference's RTL toggle previews layout only. Readability, keyboard behavior, mobile reflow and contrast are shared contracts.

All business records, saves, roles and metrics are fictional frontend specimens. Authentication, permission enforcement, persistence, audit integrity, uploads and real notifications belong to the consuming application. Framework adapters and product-level accessibility/security testing are not supplied by simply copying this reference.

[LICENSE.md](LICENSE.md) defines the scope: original utility assets retain their CC0 notice; proprietary Evercare artwork does not gain an open-source license through GitHub publication. No unlicensed TheSansArabic binaries or fabricated inverse logo are included. System font fallbacks work offline. WCAG 2.2 AA is a target, not a certification.
