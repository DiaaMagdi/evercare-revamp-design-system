# Contributing

Read [AGENTS.md](AGENTS.md) and [versioning](docs/versioning.md) before changing a shared contract. Treat this repository as the upstream source for every consumer, rather than editing copied styles independently.

1. Describe the use case, affected components/tokens and consumer impact in a branch/PR.
2. Edit canonical sources listed in design-system.json and AGENTS.md. Update their docs and specimens together.
3. Keep consumer-specific branding or application logic outside this repository unless it is an agreed system change.
4. Regenerate with `python3 tools/build.py`; check with `python3 tools/build.py --check`, `python3 tools/validate.py` and `python3 -m unittest discover -s tests -v`.
5. For UI changes, run the browser matrix and affected keyboard interactions; include actual results and limitations. Do not add tests that merely restate a CSS value.
6. Add a changelog entry. Follow semantic versioning and provide a migration path for breaking changes.
7. Run `python3 tools/package.py` and verify the complete release. Keep generated archives out of commits; share them as release/CI artifacts.

The included GitHub workflow runs generation, structural/contrast checks, JavaScript syntax, portability tests and ZIP packaging. Browser and assistive-technology checks remain explicit local/release checks; the workflow does not falsely claim those run in CI. Publishing to GitHub, creating tags and attaching releases happen only when the owner elects to publish.
