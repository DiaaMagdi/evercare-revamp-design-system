# Versioning and release contract

`design-system.json.version` is the canonical release version. Browser metadata, npm package metadata, ZIP names, archive manifests and consumer locks derive from it. Do not keep a second independent VERSION file or hand-edit a displayed version. Current prepared release: **1.1.0**, with proposed tag **v1.1.0**; no GitHub tag/release is claimed to exist.

## Semantic version policy

| Change | Increment | Examples |
|---|---|---|
| Breaks an existing documented consumer contract | MAJOR | Remove/rename a token or asset path; change a component's required markup or event behavior; remove a JS entry point; alter layout/state rules so existing implementations require migration |
| Backward-compatible capability | MINOR | Add optional tokens, components, assets, theme capability or tooling without changing existing usage |
| Compatible correction | PATCH | Fix broken focus, wrong docs or an unintended rendering bug while preserving the contract |

Public contracts include semantic token names/meaning, CSS entrypoints/classes, reusable DOM/ARIA structure, asset IDs/paths, `DS.demo`/`DS.init` reference usage and normative UX rules. A visual change is not automatically a patch: assess downstream layout, contrast and meaning. JSON schema versions identify data formats and are separate from release versions.

Deprecations must name the replacement in the changelog/spec, retain the old contract through the current major series where practical, and state the planned removal. Breaking releases include before/after code and migration steps. Do not silently overwrite an existing release artifact or move a published tag. Consumers pin an immutable commit/tag and commit either the submodule pointer or the complete vendor tree plus its hash lock.

## Preparing a release

1. Review source/consumer impact; edit canonical sources and tests.
2. Update version/released date in `design-system.json`; add `CHANGELOG.md` notes and migration guidance. Keep version-policy examples accurate when the current prepared release changes.
3. Run `python3 tools/build.py`, then `python3 tools/build.py --check`, `python3 tools/validate.py` and `python3 -m unittest discover -s tests -v`.
4. For changed UI, run browser checks, keyboard interactions and relevant accessibility checks. Record results and limitations in the audit.
5. Run `python3 tools/package.py`. It writes `dist/evercare-admin-design-system-VERSION.zip` and `.zip.sha256`, checks CRC and every embedded file hash, and excludes Git metadata, local settings, environment files, caches and prior archives.
6. Review and commit source plus generated runtime/spec files. Do not commit `dist/` archives or local locks. A tag should point to the exact reviewed source commit; rerun packaging from that clean checkout.
7. When the owner publishes, tag the commit `vVERSION` and attach the ZIP/checksum to a GitHub release. The included CI workflow validates and uploads a build artifact; it does not publish a tag, public website or release automatically.
8. Consumers read migration notes, verify their existing vendor lock, install/update the chosen release, review the diff and test their own workflows.

The release SHA-256 helps detect corruption; distribution trust still comes from the repository owner and access controls. Preserve the asset-specific licensing scope in `LICENSE.md`.
