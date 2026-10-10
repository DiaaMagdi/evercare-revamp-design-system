# Evercare newsletter design system

Extracted from the supplied Arabic monthly newsletter HTML. This is a channel-specific extension of the Evercare brand: it keeps the newsletter's vivid blue, cool gray surfaces and compact editorial rhythm. It does not replace the storefront palette or component rules.

## Design intent

- Arabic-first editorial communication with `lang="ar"` and `dir="rtl"` at the document root.
- A clear, compact masthead, one lead story, scannable editorial modules and a recognizable footer.
- Cool, clean surfaces and Evercare blue establish a different mood from the storefront's warm ivory, ink and brass.
- Preserve the same typography, logo, medical care tone and brand identity across both channels.

## Foundations

| Token | Sample value | Use |
|---|---|---|
| Brand blue | `#5569FE` | Newsletter title, rules, highlights and primary actions |
| Logo blue | `#5066FF` | Blue mark in the supplied logo artwork |
| Deep brand | `#333753` | Dark logo artwork and deep blue surfaces |
| Ink | `#121826` | Main copy and headings |
| Canvas | `#F6F7FB` | Outer email background |
| Surface | `#FFFFFF` | Story panels and content blocks |
| Border | `#E6E9F2` | Fine panel edges and separators |
| Dark footer | `#161635` | Footer background |

The sample uses TheSansArabic, falling back to Tahoma, Arial and sans-serif. It loads weights 200, 300, 350, 600, 700, 800 and 900 from Shopify. Keep a system-font fallback because email clients may block remote fonts. Use regular/medium weights for long copy, 700–800 for section titles and 800–900 for short brand emphasis. The example's font loading is not proof that every client renders the webfont.

### Type scale observed

| Role | Desktop/sample size | Line height | Guidance |
|---|---:|---:|---|
| Newsletter masthead | 18px | 26px | Blue, heavy |
| Hero / lead title | 22–28px | 30–38px | Strongest story heading |
| Section title | 18px | 26px | Heavy, ink or blue |
| Body | 14–16px | 22–24px | Readable paragraphs and summaries |
| Supporting / metadata | 12–13px | 20–22px | Publisher, issue date and notes |
| Fine print | 12px | 20px | Footer disclaimer; retain comfortable line height |

The supplied CSS includes mobile utility classes for 22, 18, 16 and 14px. Treat those as small-screen target sizes where content needs to scale down; avoid shrinking body copy below 14px.

## Layout and responsive contract

Use presentation tables for email layout and inline styles for critical properties. The outer wrapper is fluid; the inner newsletter is a centered, fixed-layout table with a 600px maximum. This is a standard email canvas, not a phone-only canvas.

| Viewport | Content width and gutters | Layout behavior |
|---|---|---|
| Wide desktop, over 700px | 600px centered canvas; 20px internal side padding | Preserve paired masthead, two-column editorial rows and split footer where the content benefits from comparison or scan speed. Keep images fluid within their column. |
| Compact desktop / tablet, 581–700px | Fluid canvas, capped at 600px; 20px side padding | Preserve two columns only when each column remains at least 220px wide. Otherwise stack related blocks in reading order. Let text wrap; never force a minimum viewport width. |
| Mobile, 580px and below | 100% canvas; 16px side padding | Stack columns, expand images and buttons to available width, center only intentionally centered elements, and use the mobile type scale. Keep content order logical in source. |

Implementation principles:

- Set the outer table to `width="100%"`; set the inner table to `width="100%"`, `max-width:600px`, and a 600px HTML width attribute for clients that need it.
- Use fluid images (`width:100%; height:auto; display:block`) and supply intrinsic dimensions where possible. Do not rely on `object-fit` for essential crops.
- Use a single mobile breakpoint around 480–600px for stacking. Keep desktop layouts fluid even when media queries are stripped.
- Use table cells with explicit widths for columns. Add a mobile class that switches cells to `display:block; width:100%` with `!important`.
- Avoid CSS Grid, Flexbox, absolute positioning and background images for essential content. Email clients have uneven support.
- Keep primary actions as table-based buttons with inline background, padding and link styles. Aim for a 44px minimum touch height.
- Build dividers as table cells with explicit height, line-height and background color.
- Test both a 320px narrow viewport and a 600px canvas; verify no horizontal scrolling and no clipped Arabic text.

### Direction and language

Set `dir="rtl"` on the HTML element and keep Arabic copy right-aligned by default. Apply physical alignment deliberately for mixed-direction content: the sample places its logo on the physical left of the masthead. Isolate Latin names, URLs, issue numbers and social links with `dir="ltr"` or `<bdi>` when punctuation or ordering can become ambiguous. Do not use CSS `order` to repair reading order; put content in its intended sequence in the markup.

## Components and patterns

### Masthead

- Right-aligned publication name, concise brand promise, publisher and issue/date metadata.
- Logo sits opposite the text, with a blue 2px divider beneath the row.
- Desktop keeps the paired row. On small screens, retain the pairing only if the copy and logo fit without squeezing; otherwise stack text first and logo second.
- Use one compact title and avoid repeating the issue metadata elsewhere unless needed by the content.

### Lead story / hero

- White panel against the cool gray canvas, edged with a fine border.
- Headline and summary are grouped before or with the lead image; use one clear focal story.
- On desktop, text and image may sit side by side. On tablet/mobile, stack with image and text order chosen for the story, and make the image full width.
- Use meaningful alt text for informative images. Provide a background color and text fallback if images are blocked.

### Editorial content blocks

- Use distinct white panels, blue section labels, dark ink headings and short readable paragraphs.
- Separate topics with whitespace or a fine border instead of adding shadows or decorative gradients.
- Two-column modules are appropriate for short, parallel content. Stack long copy, numbered steps and narrow cards on mobile.
- Keep one primary action per story module. Use a blue fill with white text for primary actions; links should remain visibly underlined or otherwise distinguishable.

### Footer

- Deep blue (`#161635`) footer with white logo, social icons and a clear disclaimer separator.
- Keep the disclaimer full width and legible at 12px/20px or larger. Use live text rather than embedding legal copy in an image.
- Stack footer columns on mobile; keep social links as separate, labeled tap targets.

## Spacing and shape

The example is built from inline spacing rather than a formal scale. Normalize future templates to a compact 4px rhythm: 4, 8, 12, 16, 20, 24 and 32px. Use 16–20px panel padding on mobile and 20–24px on desktop; use 12–20px between related text elements and 24–32px between stories. Keep panels square or very lightly rounded only when the source template establishes a radius. The source sample's primary shapes are square white panels and thin borders; avoid importing storefront card radii by default.

## Imagery and logo

- Use the supplied Evercare logo artwork without redrawing or changing its proportions. The sample's mark is approximately 120–140px wide in the masthead/footer.
- Use images as editorial evidence, not decoration. Maintain the subject's focal area in mobile crops and provide suitable alt text.
- Export images at roughly twice their display width for high-density screens while keeping file size appropriate for email.
- Prefer hosted HTTPS image URLs and provide dimensions plus a background color for blocked-image states.
- Avoid SVG for critical email imagery unless the sending platform and target clients are verified; keep a PNG fallback. The sample embeds large inline SVG logos, which may be removed or unsupported in some clients.

## Accessibility and email-client behavior

- Use semantic headings, descriptive link text, visible labels and adequate contrast. White on `#5569FE` is a suitable starting pairing; confirm every text pairing before release.
- Mark layout tables `role="presentation"`; preserve a logical source order for assistive technology.
- Do not depend on custom fonts, SVG, media queries, CSS classes, or images for meaning. Inline the essential appearance and provide text fallbacks.
- Include a plain-text alternative in the email sending platform.
- Use a real unsubscribe link and the sender platform's required preference/legal links in production footers.
- `@font-face`, embedded styles and media queries may be ignored by clients. The desktop/mobile structure must remain readable when these are stripped.

## Extraction notes

The supplied artifact has a 600px maximum-width email body and a single `max-width:480px` media query with stack, padding, alignment, image and font utilities. That is already a basic responsive pattern. This specification recommends a 580px stacking threshold so paired content does not become narrower than roughly 220px, adds a deliberate tablet strategy, and defines which paired layouts may remain on wide clients. Exact spacing, panel radius and content module variants vary across the long HTML, so those are normalized recommendations rather than exact tokens from every module. Review actual rendered tests in the email delivery platform before treating a rule as universal.
