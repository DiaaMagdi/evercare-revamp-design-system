# Consume the system from another project

Use a complete, version-pinned checkout or release. This repository is self-contained: neither the newsletter repository nor the original author's filesystem is required. No npm installation or remote assets are required at runtime. Python 3.9+ is needed only for repository tooling.

## Recommended: vendor the complete release

From a reviewed, pinned design-system checkout:

```sh
python3 tools/vendor.py --dest ../my-admin/vendor/evercare
python3 tools/vendor.py --dest ../my-admin/vendor/evercare --check
```

The destination must be empty on first installation. The tool copies the complete allowlisted repository—including tokens, components, assets, specs, starter and AGENTS.md—and adds `evercare.lock.json` with a version and SHA-256 for each managed file. Commit this directory and its lock to the consumer repository. Record the upstream repository URL and reviewed tag/commit in the consumer's own dependency documentation. No repository URL has been invented here.

A release lock guarantees file integrity against its recorded hashes; it is not a cryptographic signature from the publisher. Obtain releases from the trusted upstream repository.

To upgrade, obtain the new reviewed release, read its changelog, then run **that checkout's** tool:

```sh
python3 tools/vendor.py --dest ../my-admin/vendor/evercare --check
python3 tools/vendor.py --dest ../my-admin/vendor/evercare --update
```

Updates verify old managed file hashes before writing, refuse local modifications/missing files or newly conflicting paths, and remove only obsolete managed files after verification. Unmanaged consumer files remain. Keep overrides outside the vendor directory; there is no force flag. Back up/commit changes before an upgrade, review the resulting diff and rerun the consuming application's tests. A manually copied old tree without a lock must be installed into a fresh directory before migrating references.

## Direct HTML or a buildless application

At the consumer's page root, use the exact relative vendor location:

```html
<!doctype html>
<html lang="en" dir="ltr" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <link rel="stylesheet" href="./vendor/evercare/styles/evercare.css">
  <link rel="stylesheet" href="./app-overrides.css">
</head>
<body data-base="./vendor/evercare/">
  <main id="example" class="panel"></main>
  <script src="./vendor/evercare/scripts/version.js"></script>
  <script src="./vendor/evercare/scripts/icons.js"></script>
  <script src="./vendor/evercare/scripts/core.js"></script>
  <script src="./vendor/evercare/scripts/demos.js"></script>
  <script src="./vendor/evercare/scripts/enhancements.js"></script>
  <script>
    const root = document.getElementById('example');
    root.innerHTML = DS.demo('buttons');
    DS.init(root);
  </script>
</body>
</html>
```

The override stylesheet is consumer-owned and optional; omit that link if no such file exists. No styles need reconstruction. `styles/evercare.css` resolves token/component imports relative to itself. `data-base` points from the consuming document to the design-system root and supports relative nested paths. Examples needing icons must load `icons.js` once after body exists. Use `<svg class="icon" aria-hidden="true"><use href="#icon-search"></use></svg>` with an accessible name on its button.

`starter/index.html` runs immediately in the vendored folder and demonstrates a composed form, semantic buttons and loaded release identifier. The seven full templates provide navigation/table/dashboard examples. `DS.demo` deliberately includes fictional records and demonstration actions; replace business data/services before production use, and preserve the specified interaction contracts.

## Framework applications

Import the stable CSS entry point globally once, using your bundler's normal CSS import or a relative public URL. Copy the entire asset directory to the same versioned vendor/public tree; do not refer to raw GitHub asset URLs. Keep tokens referenced by role, not resolved into hardcoded copied values.

Use the existing rendered markup and contracts to build framework-managed components. `DS` scripts are a buildless reference, not React/Vue/Svelte components: global listeners have page lifetime and are not intended to mount/unmount repeatedly. Port handlers into the framework lifecycle and clean up event listeners. Do not run `DS.init` on DOM owned and repeatedly reconciled by a framework unless you provide an explicit integration boundary. Document local wrappers and preserve accessibility/state behavior.

## Alternative: Git submodule

After the owner publishes the repository, add its actual URL as a submodule under `vendor/evercare`, check out the selected immutable tag/commit inside it, and commit the submodule pointer in the consumer. Clone consumers with submodules initialized. The pointer, rather than a vendor lock, pins the dependency. Do not combine submodule management and `vendor.py --update` in the same directory.

## Verification at any URL prefix

Serve from this repository root:

```sh
python3 -m http.server 8765
```

Open the reference website and run in browser DevTools:

```js
const root = new URL('./', location.href);
const layout = await import(new URL('tools/browser-checks.js', root));
await layout.runChecks();
await layout.runStandaloneChecks();
await (await import(new URL('tools/interaction-checks.js', root))).runInteractions();
```

Run those commands from the main `index.html` reference page. Browser tools resolve their resources from `import.meta.url`, so `/`, `/repository-name/` and a deeper deployment prefix all work. Direct `file://` use works for the actual reference and starter; browser test modules use HTTP because browsers restrict module fetch on file origins.

In the consumer, test the locked version's tokens/styles/assets and actual application behavior. Review `docs/accessibility-rules.md` for verification that automation cannot replace.
