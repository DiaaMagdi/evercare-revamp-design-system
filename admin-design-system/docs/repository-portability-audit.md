# Repository portability audit — 1.1.0

The complete directory is an independent repository root. Its folder name, parent workspace and newsletter source checkout are not required. This is a **prepared local release**; no GitHub repository, tag or release has been created or pushed.

## Delivered repository contract

| Requirement | Evidence / result |
|---|---|
| Agent instructions | Root `AGENTS.md`: how to obtain, load, use, customize, update and verify the system; source-of-truth map and invariants |
| One authoritative release version | `design-system.json` 1.1.0; generated `scripts/version.js`; UI, ZIP manifest/name and vendor lock derive from metadata |
| Reusable styles without reconstruction | `styles/evercare.css` imports the existing tokens and complete component layer through relative URLs |
| Complete component/asset/UX handoff | 62 contracts/examples, 59 SVG icons and local assets, seven templates, full docs, runtime scripts and consumer starter are included together |
| Canonical generated sources | Deterministic token/catalog/version generation; both icon sprites and installer derive from individual SVGs and names index |
| Independent repository structure | Root README, AGENTS, CONTRIBUTING, CHANGELOG, LICENSE scope, .gitignore, .gitattributes, .editorconfig and GitHub workflow |
| Reuse in other projects | `tools/vendor.py` copies the entire allowlisted system into an empty consumer directory; writes versioned SHA-256 lock; Git submodule alternative documented |
| Safe reviewed upgrades | Integrity verification before writes; refuses modified/missing managed files, unmanaged collisions and unsafe paths; only verified obsolete managed files are removed |
| Relative paths and subpath hosting | Runtime assets, CSS imports, examples and browser tools work under `/consumer/vendor/renamed-system/`; no root-origin test assumptions remain |
| Portable packaging | Default output stays under `dist/`; explicit output override supported; release contains root dotfiles/workflow and hash manifest; no Git metadata, environment files, caches or nested ZIPs |
| License accuracy | No fabricated blanket open-source license or font rights; supplied proprietary brand marks and original CC0 utility assets retain their documented scope |
| GitHub validation workflow | Python 3.11, Node 22, generated-drift check, structural/contrast validation, syntax, portability tests and archive upload; no automatic publishing |

## Verification performed

- **10 Python regression tests passed:** renamed isolated checkout generation/validation, generated-file drift detection without changing source, deterministic complete ZIP/exclusions/extraction validation, initial vendor copy/integrity, nonempty destination refusal, local modification refusal, managed upgrade/obsolete removal/unmanaged preservation, new-path collision refusal, lock path traversal refusal and symlinked release-file refusal.
- **212 browser assertions/cases passed on a relocated consumer copy:** 108 responsive/theme/direction/text-scaling cases, 62 standalone pages at 320px and 42 interaction assertions. The full system was installed with the vendor tool beneath a renamed nested path, not served from its original location.
- **151 local navigation/documentation/asset link targets returned HTTP 200** under that nested prefix. The Get the system link resolves to bundled distribution guidance instead of relying on an adjacent ZIP that would be missing from a GitHub source checkout.
- A **separate consumer page outside the vendored repository** loaded only the stable CSS entrypoint and ordered shared scripts. Semantic action token resolved to #4053D8, controls to 44px, dialog behavior worked, image paths resolved and no external runtime request occurred.
- The **starter ran directly via file://** from the relocated copy, displayed version 1.1.0, saved a valid fictional form, rendered all visible icons and made zero HTTP requests. Chrome's cloned SVG-use file-origin warning was reproduced and fixed by reusing the same canonical geometry inline in the shared icon helper for file origins. The final direct-file test reported no console errors.
- The original structural/contrast validator passed: 62 component contracts, 72 asset-manifest files, 72 HTML files including the starter/symbol fragment, all 34 light/dark contrast pairs, relative HTML/CSS paths, defined token references, bundled logo provenance hashes and repository entrypoints.
- Generated artifacts passed `tools/build.py --check`; JavaScript passed Node 22 syntax checks. Release packaging checks CRC, complete inventory and every embedded SHA-256; portability tests also extract the ZIP and validate the extracted root without sibling sources.

Machine-readable browser evidence: `portability-validation-results.json`. Reproduce local checks with the commands in AGENTS.md; CI uses the same command set. Browser/assistive-technology checks are not silently represented as CI jobs.

## Remaining limits

GitHub-hosted execution has not occurred because this repository has not been published. The workflow's local commands were executed; its checkout/upload steps require an actual GitHub repository and runner. The configured actions are documented by their official repositories: [checkout v4](https://github.com/actions/checkout/tree/v4), [setup-python v5](https://github.com/actions/setup-python/tree/v5), [setup-node v4](https://github.com/actions/setup-node/tree/v4), [upload-artifact v4](https://github.com/actions/upload-artifact/tree/v4).

The consuming app still supplies business services, framework lifecycle integration and product release verification. The original font-license, full-translation, cross-browser/screen-reader and accessibility-certification limits in `completeness-audit.md` still apply. The vendor hash lock detects drift relative to recorded files; it is not a publisher signature. Updates preflight conflicts but are not a filesystem transaction if the OS runs out of disk space or interrupts a copy; commit/back up the consumer before updating as documented.
