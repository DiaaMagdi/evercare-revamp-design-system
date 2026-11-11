# Reusable assets

All files resolve relative to `admin-design-system/`; no CDN is required. The machine-readable registry is [asset-manifest.json](asset-manifest.json). It includes every file under this directory, source, license, dimensions, variants and associated component. Copy the entire `assets` directory together with the tokens when starting a new implementation.

## Icons

Edit the individual SVG files and `icons/names.json`; `python3 tools/build_icons.py` derives both sprites and `scripts/icons.js` from them. Do not edit generated sprites alone. The shared `DS.icon()` helper reuses symbol geometry directly under `file://` to avoid Chrome restrictions when cloning SVG `<use>` nodes; HTTP pages use the inline symbol references.

Admin Outline is an original 59-icon geometric family. Every icon uses a `24 × 24` viewBox, `1.75` stroke, round caps and joins, `fill="none"`, and `currentColor`. Prefer 24px; use 20px only in compact layouts, retaining 44px interactive hit areas. Avoid 16px icons with fine internal detail. Set icons to semantic foreground tokens and never to a raw brand color when the contrast is insufficient.

- Individual files: `icons/<name>.svg` (standalone black/currentColor default). An SVG loaded with `<img>` does not inherit the parent's CSS `color`; use the inline sprite for themed icons.
- External sprite: `icons/sprite.svg#icon-<name>` (serve over HTTP).
- Inline fragment: copy `icons/symbols.html` once into the document body. This avoids external `<use>` restrictions under `file://`.
- Gallery index: `icons/names.json`.

```html
<!-- Include symbols.html once, then reuse the symbol. -->
<button type="button" aria-label="Search records">
  <svg width="24" height="24" aria-hidden="true" focusable="false">
    <use href="#icon-search"></use>
  </svg>
</button>
<!-- Decorative next to visible text: do not duplicate the label. -->
<button type="button">
  <svg width="24" height="24" aria-hidden="true"><use href="#icon-download"></use></svg>
  Download report
</button>
```

Name icon-only controls with `aria-label`; add an accessible tooltip if the purpose is unfamiliar. Do not use `<title>` alone as a control name. Mirror logical previous/next, back/forward and expanding navigation chevrons in RTL. Never mirror logos, charts, clock faces, numeric content or icons representing a physical direction. Use directional CSS on the specific icon, not on its whole button. Status icons accompany explicit text; never rely on shape or color alone.

## Brand logos

`logos/evercare-masthead.svg` and `logos/evercare-footer.svg` are byte-for-byte copies of the supplied artwork, not new logo designs. Both share the `1080 × 811.14` viewBox. Retain their full proportions; never crop the wordmark, redraw, stretch, add effects, substitute a font or apply a CSS filter. Set a display width and `height:auto`; start at 120px width with 16px clear space. These are new admin implementation defaults, not an assertion of an official brand clear-space policy.

The footer source is all blue (`#5066FF`), despite the source documentation describing a white footer mark. It is not a supplied inverse logo. Use a light backing surface until the brand owner provides an approved inverse variation. The masthead mark combines `#5066FF` and `#333753`. Brand artwork remains proprietary; the supplied files establish implementation provenance, not a redistribution grant.

## Illustrations and utility favicon

The three `280 × 200` illustrations are original neutral admin illustrations: empty records, load error and access denied. They preserve the source blue/cool-gray vocabulary without inventing official campaign imagery. Display at 140–280px width, `max-width:100%`, `height:auto`; always provide a heading, explanation and recovery action in live text. If that text conveys the meaning, use `alt=""` on `<img>`. Localize adjacent content instead of embedding text in artwork. Their colors are fixed for a light illustration surface; use a light backing panel in a dark theme.

`images/favicon.svg` is a generic dashboard utility mark, explicitly not an Evercare brand logo. Use it for this reference site's browser tab. A shipping product should use an approved application mark if one becomes available.

Original icons, illustrations and utility mark are dedicated under CC0-1.0; see `LICENSE-ORIGINAL-ASSETS.txt`. This does not apply to supplied logos or to third-party social-platform marks in the newsletter source. Social icons and editorial/product photos are intentionally not copied into this operational UI library because no admin component requires them; their source and rights are distinct from this original icon family.
