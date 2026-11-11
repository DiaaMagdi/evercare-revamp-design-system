# Branding decisions and source analysis

## Evidence and decision order

Inspected the complete `newsletter-system/index.html` reference, its inline CSS and examples, `newsletter-system/design-spec.md`, `newsletter-system/README.md`, and all nine source SVGs (two Evercare marks and seven social-platform marks). These local artifacts are the available evidence, not a formal corporate brand manual. Source SVG geometry and declared fills were inspected, and copied brand assets retain identical bytes. External font and photo URLs are references, not proof of usage rights; no remote image or font is required by this deliverable.

Decision order is accessibility and correct behavior, admin usability and responsiveness, maintainability, recognizable brand identity, then channel-specific conventions. Values below explicitly distinguish observations from new decisions. The canonical operational values live in `tokens/design-tokens.css` and `tokens/design-tokens.json`; this document explains their provenance.

## Preserved

| Source characteristic | Actual observation | Admin decision |
|---|---|---|
| Vivid blue identity | Newsletter `--blue:#5569FE`; supplied artwork uses `#5066FF` | Keep both brand values as separate primitives. Do not force the artwork blue to match UI blue. Use accessible semantic action/text derivatives when necessary. |
| Cool quiet surfaces | Canvas `#F6F7FB`, panel `#FFFFFF`, border `#E6E9F2` | Preserve as the light interface's tonal foundation. Thin dividers and whitespace organize dense information. |
| Dark brand anchors | Logo ink `#333753`, copy `#121826`, footer `#161635` | Preserve primitives and use dark ink for readable text. Navy can anchor navigation; no email footer is required on every app screen. |
| Authentic marks | Masthead SVG: blue mark plus logo-ink wordmark; footer SVG: blue throughout; both `viewBox="0 0 1080 811.14"` | Copy exactly into `assets/logos`. Full aspect ratio, no filters, no redraws, no guessed inverse version. |
| Arabic brand heritage | Arabic editorial samples and `TheSansArabic,Tahoma,Arial,sans-serif` | Provide Arabic and RTL rules and specimens, mixed-direction isolation, and offline system fallbacks. Preserve the type identity in documentation; do not redistribute unlicensed font files. |
| Clear communication | Compact story hierarchy and restrained fine rules | Carry clarity into task headings, concise labels, calm feedback and one clear primary action per task. This is an implementation principle, not an invented corporate positioning claim. |

## Adapted

| Newsletter evidence | Admin adaptation and reason |
|---|---|
| Fixed 600px email canvas | Responsive application shell with navigation and fluid data regions. A 600px cap would make tables and complex tasks unusable. Forms may have a readable line-length cap independent of page width. |
| Presentation tables and inline critical CSS | Semantic HTML, reusable CSS tokens, Grid/Flexbox for web layout; data tables remain real tables with headers. Email-client constraints do not apply to the browser app. |
| Email masthead 18/26px, body 14–16/22–24px, metadata 12–13/20–22px | Readable UI minimum 14px, primary body and mobile input 16px, larger page heading hierarchy. The minimum is this project's usability policy, not a universal WCAG font-size requirement. |
| Source weighs Arabic body at 600, display at 800–900 | Use operational hierarchy with fewer dependable weights; avoid heavy dense tables and synthetic font weights. Font fallback must remain readable offline. |
| Mostly square white panels; source guide has 5px navigation radius | Introduce a restrained radius scale for buttons, controls, cards and dialogs. Do not inherit every local radius or email spacing value as a separate primitive. |
| Inline spacings including 3, 5, 6, 7, 10, 14, 18px alongside 4px steps | Standardize the primary rhythm to 4px increments; preserve necessary optical adjustments only within a documented component. Source `4,8,12,16,20,24,32,48,64` custom properties already suggest that direction. |
| Blue fill on white action buttons | Keep brand blue visible but use audited semantic foreground/background combinations. `#5569FE` with white is approximately 4.34:1 and therefore below 4.5:1 for normal text; exact brand blue is not automatically safe for a 14–16px white button label. |
| Source social artwork is white and 22px | Retain social assets in their source context. Introduce one 24px admin icon grid, 1.75 stroke, currentColor and rounded joins. 22px social logos are not a coherent operational icon family. |
| Newsletter images are medical/editorial or product imagery | Prefer authentic data and task context in admin pages. Do not decorate administrative screens with medical stock imagery or imply unverified outcomes. Empty/error states use simple original utility illustrations. |
| Physical left logo in Arabic newsletter masthead | Application layout uses logical start/end. Brand geometry remains unmirrored; navigation follows interface direction. Mixed Latin names, record IDs and currency examples use bidi isolation. |
| Source reference contains motion only as smooth scrolling | Introduce short purposeful transitions, static reduced-motion states, explicit loading labels and no infinite decorative animation. |

## Source inconsistencies and accidental choices

1. **Footer logo description differs from its bytes.** The design spec describes a white footer logo. `evercare-footer.svg` sets both `.cls-121` and `.cls-221` to `#5066FF`; it is all blue. Preserve it exactly and label it as the supplied blue footer variation. Do not claim an approved white variant exists. Display it on a light backing surface where needed.
2. **Font weight inventory differs.** The text says weights 200, 300, 350, 600, 700, 800, 900, but the reference's `@font-face` declarations only include 300, 350, 600, 700, 800, 900. Weight 200 is not supplied there. Inter appears in Latin CSS without a matching font-face load. No assumption about installed fonts becomes a packaging dependency.
3. **Reference-site and email CSS are different layers.** `index.html` itself is `lang="en" dir="ltr"`, with Arabic/RTL specimens. Its documentation shell uses a 264px sidebar (220px at 1050px), 1160px content cap, Grid, Flexbox and a decorative frame shadow; these are not original email layout requirements or brand laws.
4. **Breakpoints are recommendations as well as observations.** The written extraction describes an original 480px email query, while the current reference uses 580px for specimens and 900/1050px for its own shell. The admin system establishes independent breakpoints based on navigation and data usability.
5. **Close neutral colors are not all meaningful tokens.** Alongside core colors, the reference uses page `#F2F4F9`, frame `#E9ECF4`, various muted labels (`#596273`, `#687182`, `#778091`, `#7C8492`) and intermediate separators. Normalize into a smaller semantic text/surface/border set; check contrast instead of copying light caption grays.
6. **Source target sizes differ from its guidance.** The guide recommends 44px buttons, but social anchors have `min-width:34px;min-height:34px`. The admin interaction target default is 44px, including icon buttons and mobile navigation. Compact artwork does not imply a compact hit area.
7. **Source copy warns about CSS ordering but the specimen uses it.** Its written RTL guidance says not to repair reading order through CSS `order`; the mobile story/footer CSS does use `order`. The admin baseline is correct semantic source order and logical layout properties.
8. **Logo display sizes vary by context.** README gives 120px masthead and 130–140px footer, while mobile CSS shrinks masthead to 88px. These are channel display decisions, not official logo minimums. The admin suggested 120px width and 16px clear space are explicitly new practical defaults and need owner review if a formal policy is supplied.
9. **Remote asset presence is not a license.** Shopify URLs establish the source's font/image references only. No redistributed font binary, copied product photo or remote dependency is required for this admin reference.

## Introduced admin foundations

Semantic success/warning/error/info treatments, audited action colors, chart series and accessible chart legends; complete typography and spacing hierarchy; surface elevation and restrained radii; desktop/tablet/mobile navigation; density and theme conventions; keyboard focus and interaction state contracts; accessible controls; dialogs and drawers; record tables with sorting/filtering/selection/bulk operations; import/export patterns; form validation and unsaved-change protection; realistic sample record and account templates; localized dates/numbers/currencies; neutral loading, empty, error and denied-access experiences; an original coherent icon family, asset registry and documented handoff.

These additions are product interface standards inferred from the task. They are not claims that Evercare previously approved specific admin components, chart colors or illustration styles.

## Logo, illustration and decorative usage

Use original logo files through `<img>` with meaningful `alt="Evercare"` when the image alone names the brand, or empty alt beside the same visible brand name. Preserve the SVG ratio and internal geometry. Do not crop, recolor, stretch, rotate, mirror, add drop shadows or reconstruct the wordmark. Do not invent a white or monochrome logo. The generic four-panel browser favicon is labelled an **admin reference utility mark**, not a new company logo.

Use the 2px brand rule and subtle blue-tinted selected states as restrained graphic elements. Decorative patterns are not required for admin tasks; do not introduce a fabricated brand pattern. The three utility illustrations use the same blue, neutral strokes and quiet surfaces; they are original project assets, not official campaign illustrations. Provide all errors and recovery instructions as live localized text, never inside an illustration.

## Licensing and handoff limits

The asset manifest identifies 59 original operational icons, both unchanged supplied logos, three original utility illustrations, the generic favicon and supporting packages. Original icons and utility illustrations are dedicated under CC0-1.0. The supplied brand marks retain their proprietary status; receipt of source artwork is not a general redistribution license. TheSansArabic is observed and documented, with no font binary redistributed absent license evidence. Offline system fonts are intentional. If a brand owner later provides a formal logo manual, inverse artwork or licensed webfont kit, validate it and update the manifest and tokens as a versioned change.
