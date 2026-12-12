# Evercare website instructions

1. Read [design-system.json](design-system.json) for paths relative to this package. Read [package.json](package.json) for the version and public imports. Use the [README](README.md) for installation.
2. Select a pattern from [the guide](design-system.html#patterns) and [the registry](docs/components.json). Read [the UX rules](docs/usage.md). Use the [section brief](resources/section-brief-template.md) for new content. Treat creative prompts as optional design tools.
3. Import the shared stylesheet once. Use one `.evercare-web` wrapper. Use semantic variables. Keep guide styles out of apps. Copy structure from the linked examples. Never derive colors from screenshots.
4. Use [the inventory](assets/manifest.json) for local asset paths and notices. Keep the logo proportions. Set language and direction explicitly. Keep images and logos in their original orientation.
5. Mount the optional interactions once per root and dispose on unmount. If the framework handles those events, follow the contract in its own lifecycle. Connect the app's real data and actions.
6. Check the changed section at a phone and desktop width. Check keyboard use and both directions when relevant. Keep consumer overrides in the app. Avoid edits in node_modules.

For source changes, edit `tokens/tokens.json` and run `npm run build`. Edit shared CSS in `styles/components.css` and behavior in `scripts/interactions.js`. Update the matching example, registry, and change log. Run `npm run check` from the source directory. Use the release rules in README.
