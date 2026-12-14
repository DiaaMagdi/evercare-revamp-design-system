# Evercare website design system

Open [the guide](design-system.html) or [the Arabic service page](examples/longevity.html) locally. The guide and app use the same files. See [AGENTS.md](AGENTS.md) for source files and rules.

## Install

For local use, run `npm pack` in the website source directory. Install the resulting file from the app directory.

```sh
npm install --save-exact /path/to/diaamagdi-evercare-website-design-system-0.2.0.tgz
```

Install the public release from the app directory.

```sh
npm install --save-exact @diaamagdi/evercare-website-design-system@0.2.0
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

## Arabic landing pages

Use `<body class="evercare-web lp-page" lang="ar" dir="rtl">` and import the standard stylesheet. See the [component example](examples/arabic-landing.html) and [layout rules](docs/usage.md#arabic-landing-pages).

## Maintain the source

Use Node 22 and npm. Run `npm run build` after token edits. Run `npm run check` for a local archive install check. Use `npm pack` for the handoff file. Source tools stay in the source repository.

Use [package.json](package.json) for the version. Update the [change log](CHANGELOG.md) and install examples together. Use a patch for compatible corrections, a minor release for additions and a major release for breaking changes. Document replacements for changed exports, selectors, token meanings and interaction behavior. Pin each upgrade and review the affected page before rollout.

For new versions, push a tag matching the version in `package.json`. To publish version `0.2.0` to npmjs.com, run **Publish website design system to npm** manually from the default branch and enter `0.2.0`. The workflow uses the repository's `NPM_TOKEN` to publish and verifies a fresh install without credentials.
