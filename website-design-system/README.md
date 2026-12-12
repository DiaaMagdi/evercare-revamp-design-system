# Evercare website design system

Open [the guide](design-system.html) or [the Arabic service page](examples/longevity.html) locally. The guide and app use the same files. See [AGENTS.md](AGENTS.md) for source files and rules.

## Install

For local use, run `npm pack` in the website source directory. Install the resulting file from the app directory.

```sh
npm install --save-exact /path/to/diaamagdi-evercare-website-design-system-0.1.0.tgz
```

To install a private release, add this line to the app's `.npmrc`:

```ini
@diaamagdi:registry=https://npm.pkg.github.com
```

On a developer machine, sign in with `npm login --scope=@diaamagdi --registry=https://npm.pkg.github.com --auth-type=legacy`. Use your GitHub username and a classic personal access token with `read:packages` as the password. Keep credentials outside Git. In an authorized GitHub Actions workflow, use its `GITHUB_TOKEN` with `packages: read`.

```sh
npm install --save-exact @diaamagdi/evercare-website-design-system@0.1.0
```

Commit the app lockfile.

## Use in an app

Use a bundler that processes CSS imports and relative font URLs. Wrap the page in one element with the class `evercare-web`. Set its language and direction. For a full page, put the class on the body.

```html
<main class="evercare-web" lang="en" dir="ltr">
  <a class="button solid" href="/book">Book consultation</a>
</main>
```

```js
import '@diaamagdi/evercare-website-design-system/styles.css';
import { init } from '@diaamagdi/evercare-website-design-system';
import hero from '@diaamagdi/evercare-website-design-system/assets/hero.jpg';

// Run after the page mounts if it contains tabs or a dialog.
const dispose = init(document.querySelector('.evercare-web'));
// Call dispose() on unmount. Use hero as the image URL.
```

For plain HTML, copy the installed package as one directory. Link `styles/evercare.css`, load `scripts/interactions.js`, then call `EvercareWeb.init(root)`. Keep relative paths intact. The [pilot](examples/longevity.html) shows this setup.

Import `tokens.json` for tooling or `tokens.css` for variables alone. The full stylesheet already includes tokens. Place app overrides after it. The package provides HTML patterns, CSS and optional browser behavior. The app handles routing, forms, prices and booking.

## Maintain the source

Use Node 22 and npm. Run `npm run build` after token edits. Run `npm run check` for a local archive install check. Use `npm pack` for the handoff file. Source tools stay in the source repository.

Use [package.json](package.json) for the version. Update the [change log](CHANGELOG.md) and install examples together. Use a patch for compatible corrections, a minor release for additions and a major release for breaking changes. Document replacements for changed exports, selectors, token meanings and interaction behavior. Pin each upgrade and review the affected page before rollout.

Push a tag matching the version in `package.json`, such as `website-v0.1.0`. The source repository's **Publish private website design system package** workflow checks the tagged files, publishes them to GitHub Packages and verifies a fresh registry install.
