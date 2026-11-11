# Responsive layout contract

The application supports a **320 CSS px minimum viewport** with no page-level horizontal scrolling. Tables may scroll inside an explicitly labeled, focusable region. All sizes below are CSS pixels at the default 16px root; use rem dimensions so text scaling remains useful.

| Range | Grid and gutters | Navigation | Content behavior |
|---|---|---|---|
| 320–767 | 4 conceptual columns; 16px gutter/gap | Modal drawer, full available width | One content column; KPIs may use two columns if values wrap; stacked fields; body/input 16px; metadata 14px; heading 28px |
| 768–1023 | 8 conceptual columns; 32px gutters, 24px gaps | Modal drawer | Two-column cards/fields; keep DOM reading order; no fixed device orientation |
| 1024–1279 | 12 conceptual columns; 32px gutters, 24px gaps | Expanded 256px or collapsed 72px | Fluid content; two-column complex regions, four KPIs only when legible |
| 1280–1599 | 12 columns; 32px gutters | Expanded by default; user may collapse | Four simple cards or two detailed panels; content min-width:0 |
| 1600+ | 12 columns; same gutters; content max 1600px | Same desktop shell | Center the content inside remaining workspace; constrain long prose to 65–75ch |

Breakpoints are recorded in `tokens/design-tokens.json`; literal media query boundaries mirror these because native CSS custom properties cannot be used directly inside media conditions. Component grids use minmax(0,1fr), not content-sized minimums. Do not create a 600px newsletter-like application canvas.

## Shell and navigation

Sidebar is fixed to logical inline-start, fills viewport height and scrolls independently. Expanded width 256px; rail 72px. Main margin equals current sidebar width. Topbar is sticky only at desktop sizes and at least 72px high, with no fixed height that clips zoomed text. Under 1024px hide the desktop sidebar entirely and expose the complete destination list in a native modal dialog. Escape closes the drawer and focus returns to the Menu trigger. No mobile destination depends on hover.

Page gutters: 32px desktop/tablet, 16px narrow. Use 24px panel padding, reducing to 16px below 768px. Keep at least 24px between independent regions and 16px between fields. Documentation display type 48px becomes 40px below 1280px and 36px below 768px; operational page headings 32px become 28px. Body/input remain 16px; metadata does not shrink below 14px.

## Tables and dense data

A data table has a minimum working width of 704px within `.table-scroll`, overflow:auto, region name and tabindex=0. The page itself must not scroll horizontally. Do not hide identifiers, status or actions based on viewport width. Column visibility is a deliberate user control for supplementary service and amount columns; it never removes selection, patient, date, status or actions. Keep the toolbar outside the scroller. Status/location/date controls wrap above the table.

Rows are at least 56px comfortable or 44px compact; rows may grow for wrapping or 44px action targets. Compact density is not an exact fixed height. Do not truncate names, translated labels or error messages without a way to read the full value. Numerical columns align to inline-end. Table sorting, selection, expansion and editing are native button/form operations, not an undocumented spreadsheet keyboard model. Large datasets use server-side queries/pagination; virtualizing thousands of rows is not provided by this small reference fixture.

## Overlays and actions

Dialogs: width min(512px, viewport minus 32px), max-height viewport minus 32px, internal overflow:auto. Drawers: 448px on wide screens, at most viewport width; 100dvh tall; attach to inline-end. Native showModal provides the top layer and makes background interaction inert. Never place a required action beyond an unscrollable fixed dialog height.

Form max-width 704px. Action rows wrap and become flexible equal-width actions below 768px. This implementation keeps form actions in flow. If a consuming application adds a sticky action footer, reserve its full measured height in content padding and scroll-padding; never let it cover focused fields or error messages. Sticky table headers are optional only inside a height-bounded scroller; avoid multiple conflicting sticky layers.

Z layers: sticky 10, navigation 20, ordinary overlay 30, toast 40. Native modal top layer is above CSS z-index. Report modal-local results inside the dialog because page toasts sit below the native top layer.

## RTL and zoom

Use margin-inline, padding-inline, inset-inline and border-inline. Mirror the sidebar and drawer, breadcrumb direction, arrows and cell alignment. Keep source order, logos, chart order, non-directional icons and ISO IDs unchanged. A direction preview does not translate strings. At 200% and 400% browser zoom, media queries respond to effective CSS viewport width; layout must reflow. At 200% text-only scaling, let all control labels and values wrap/grow. Never apply overflow-x:hidden to conceal defects.

## Verification matrix

Run reference sections and all seven templates at 320, 375, 768, 1024, 1280, 1440 and 1920px. Check LTR/light, representative RTL/dark, menu/dialog interaction, long localized strings, empty and error states, reduced motion, 200% text scaling and keyboard focus. Recorded automated evidence is in `docs/validation-results.json`; limitations and remaining manual checks are in `completeness-audit.md`.
