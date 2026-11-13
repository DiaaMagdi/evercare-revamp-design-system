# Private npm runtime package

The source repository and complete release ZIP remain the reference for agents, specifications, examples, and vendor installations. The npm package is a smaller runtime distribution for apps. Committing the source and publishing to GitHub Packages are separate steps.

## Contents and version

The package `@diaamagdi/evercare-admin-design-system` includes `styles/`, `tokens/`, `scripts/`, `assets/`, `design-system.json`, and the license notice. It intentionally has no default JavaScript export or framework components. The `scripts/` files are browser globals and must be loaded in the order in `design-system.json`; they are not React/Vue/Svelte modules.

`design-system.json.version` remains authoritative. Run `python3 tools/build.py` after changing it; this synchronizes `package.json.version` and `scripts/version.js`. Check the archive with `npm pack --dry-run --json` and validate the complete release with the existing Python checks before publishing. Do not publish a second package version from a different source commit.

## Install in an app

In the app's committed `.npmrc`, map the owner scope to GitHub Packages:

```ini
@diaamagdi:registry=https://npm.pkg.github.com
```

Authenticate npm to GitHub Packages outside the repository; do not commit a token. The owner must grant each consuming user or build workflow read access to the private package. Then install a reviewed exact version:

```sh
npm install --save-exact @diaamagdi/evercare-admin-design-system@1.1.0
```

For an app with a CSS bundler, import the stable stylesheet:

```js
import '@diaamagdi/evercare-admin-design-system/styles.css';
```

The package contains both CSS imports referenced by that entry point. `tokens.css` and `tokens.json` are also exported. The assets are available under `assets/`; have the app's bundler copy or import the required files into its public output, and serve them from the app. The CSS import is resolved during the app build; website visitors do not authenticate to GitHub Packages.

If reusing the vanilla `DS` scripts, copy them and their assets into a stable public directory, load the scripts after the body exists in the documented order, and set `body[data-base]` to that public directory. The scripts are not safe to mount repeatedly as framework components. See [consuming.md](consuming.md) for their runtime contract. Apps that need the complete docs, specimens, and vendor lock should continue to use the pinned repository/release and `tools/vendor.py`.

## Publishing and updates

Publishing requires the owner's approval, GitHub Packages authentication, a reviewed source commit and version, and a successful install test in a consuming app. In the containing repository, pushing `admin-vVERSION` (for example, `admin-v1.1.0`) runs the root GitHub Actions workflow, validates the tagged source, and publishes with that repository's `GITHUB_TOKEN`. The package's `publishConfig` points at `https://npm.pkg.github.com`; it does not publish anything by itself. Confirm publication status and available versions on the GitHub Packages page. The package is proprietary (`UNLICENSED`) and includes the original Evercare logos under the restrictions in [LICENSE.md](../LICENSE.md).
