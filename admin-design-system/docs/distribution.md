# Get the complete design system

Use the entire repository, a pinned Git checkout, GitHub's **Code → Download ZIP**, or the complete versioned release archive. Each includes the reusable files and local assets; individual asset downloads are optional conveniences.

This directory currently lives inside the private `DiaaMagdi/evercare-revamp-design-system` repository. Its own release tag, ZIP attachment, and npm package publication are separate actions; this file does not claim any of them already exists.

The containing repository publishes the private npm runtime package from tags named `admin-vVERSION`, using `.github/workflows/publish-admin-design-system.yml` at the containing repository root. A standalone repository may use its own `vVERSION` tags for complete release ZIPs, as described in [versioning.md](versioning.md).

For apps that use npm, the [private runtime package guide](npm-package.md) describes the prepared package manifest, contents, install path, and access requirements. The npm package is smaller than the complete repository/ZIP.

## Create a shareable release locally

From the repository root:

```sh
python3 tools/build.py --check
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/package.py
```

Find the versioned ZIP and checksum in `dist/`. The package contains one self-contained versioned directory, including AGENTS.md, canonical sources, built runtime files, all assets, specifications, examples and verification tools. ZIP CRC and file hashes are checked during creation. No archive needs to sit next to the repository for the website to work.

## Make this directory a GitHub repository

Copy or extract **this entire directory, including dotfiles**, to the intended checkout location. Treat its contents as the repository root; do not require the surrounding newsletter/storefront project. Initialize Git there if needed, review `git status` to confirm generated archives/local settings are ignored, and commit the source. Connect the actual repository URL chosen by the owner and push when authorized.

`.github/workflows/validate.yml` runs when this directory is the repository root. It checks generated-file drift, tokens/assets/contracts, syntax, portability/update behavior and ZIP packaging. It uploads the complete ZIP/checksum as CI artifacts; it does not publish a site or GitHub release.

For other projects, use [consuming.md](consuming.md). For tags/upgrades, use [versioning.md](versioning.md). Read [AGENTS.md](../AGENTS.md) first when handing this repository to a coding agent.
