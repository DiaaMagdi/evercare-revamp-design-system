# Changelog

Release identifiers use semantic versioning. Tags are immutable once published. This file records prepared versions; it does not imply a GitHub release has been published.

## 1.1.0 — 2026-10-11

### Added

- Prepared a private npm runtime package manifest and consumption guide for versioned app installs; publication remains a separate action.
- Repository-root AGENTS.md, consumption and release policy, contribution guide, Git attributes/ignores, licensing scope and GitHub validation workflow.
- Canonical design-system.json release metadata, generated UI version, stable styles/evercare.css entry point and a complete consumer starter.
- Whole-system vendor installation, integrity lock, checked updates and verification without individual asset downloads.
- Deterministic build checking, standalone portability/update regression tests and allowlisted versioned ZIP packaging.

### Fixed

- Packaging no longer requires writing beside the repository or assumes its folder name.
- Browser tests resolve paths from their own module and work under arbitrary URL prefixes.
- Reference distribution navigation no longer requires a missing adjacent ZIP after GitHub cloning.
- Logo provenance validation uses bundled hashes instead of a sibling newsletter checkout.
- Both icon sprites derive from individual canonical SVG files; direct-file consumers use the same geometry without Chrome cloned-use origin errors.

### Migration from 1.0.0

Existing token names, component classes and `DS.demo`/`DS.init` contracts are unchanged. Prefer the single CSS entry point over separate token/system links. Load scripts/version.js before other scripts when using the version display. Use the new package tool's `dist/` output; the old sibling-ZIP layout is retired. For first adoption, create a fresh vendor directory; an old manually copied tree has no integrity lock and will not be overwritten automatically.

## 1.0.0 — 2026-10-11

Initial local handoff (displayed as 1.0): 62 component contracts, seven page templates, 59 SVG icons, centralized tokens, English/Arabic specimens and recorded responsive/interaction/accessibility checks.
