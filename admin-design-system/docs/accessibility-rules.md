# Accessibility rules and release verification

Target: WCAG 2.2 AA. This reference is a tested starting point, not a conformance certification for future products. User agents and assistive technologies must be tested in the consuming application.

## Standards references

Checked 11 October 2026: [WCAG 2.2 quick reference](https://www.w3.org/WAI/WCAG22/quickref/), [ARIA Authoring Practices patterns](https://www.w3.org/WAI/ARIA/apg/patterns/), [WAI data tables tutorial](https://www.w3.org/WAI/tutorials/tables/). These are optional external documentation links, not runtime dependencies.

## Perception and presentation

Normal text targets 4.5:1; large text 3:1. Essential control boundaries and meaningful graphics target 3:1 against adjacent colors. Fine decorative dividers are not substitutes for interactive control outlines. Focus is a 3px semantic ring with 3px offset. Record measured token pairs in `contrast-report.json` and recheck both themes when modifying tokens. Source blue #5569FE against white is 4.34:1; preserve it for identity accents, use action #4053D8 for normal action text/fills.

Status requires words and, where helpful, distinct symbols. Invalid fields use messages and aria-invalid, not only red. Charts have a summary and exact-value data table. No meaningful image is left unnamed; decorative SVG icons are aria-hidden when a button already has a label. Source brand artwork is shown unchanged on white backing in the asset specimens.

Body/input text is 16px; UI minimum 14px. This is the project’s readability policy. All interactive targets are at least 44px in the shared component rules, exceeding the WCAG AA minimum target rule in common cases; text links in prose keep ordinary inline layout. Respect user font sizing and text spacing. Test content at 200% text scaling and 400% zoom-equivalent width, without concealing overflow.

## Keyboard and semantics

Use native buttons for actions, anchors for navigation, inputs/selects for entry, fieldset/legend for groups, and headings/landmarks for structure. A skip link targets main. Controls have persistent visible labels; icon-only actions have purpose-specific accessible names. DOM order equals reading and focus order. Do not add positive tabindex. Do not use ARIA menus for ordinary sidebar navigation.

Native dialogs use showModal, a visible title via aria-labelledby, a Close/Cancel control, modal focus containment, Escape dismissal and focus return. Safe action takes initial focus for destructive confirmations. Keep dialogs shallow; close an old dialog before opening its replacement. Mobile navigation uses the same modal contract.

Menus: Enter/Space/Down opens; Up/Down, Home/End navigate; Escape closes and returns focus; Tab leaves/closes. Tabs: a single roving tab stop, arrows (direction-aware), Home/End, associated tabpanel IDs. Native radio/select/range controls retain browser keyboard behavior. Datalist suggestions are an enhancement with known browser/AT variance; free text works independently. Provide native select when membership is mandatory.

Tables: use caption, scope=col/row, genuine table structure, named horizontal scroller, labeled selection and per-row actions. Sorting updates aria-sort. The reference does not pretend to be a spreadsheet grid. A visually hidden caption is still available to assistive technologies. Never convert semantic data tables to layout tables.

## Errors, feedback and motion

Validate at submit and after touched-field blur; focus the first invalid input and show a linked message plus summary. Preserve all values on server failure. Use aria-describedby for helper/error text, retaining helpers when errors clear. Submission busy state blocks duplicate saves. Unsaved edits get an explicit review before internal route changes or Cancel; native beforeunload protects supported external navigation. Browsers may suppress unload prompts until user activation.

Noncritical feedback uses a polite status region and never steals focus. Dynamic urgent errors use alert sparingly. Toasts remain until dismissed; no timed disappearance is required. Loading labels survive reduced-motion mode. Purely decorative skeletons are hidden from accessibility APIs. Do not use animation as the only loading signal. Hover help must also work on focus, remain hoverable and allow Escape dismissal; essential instructions remain visible outside it.

## Product integration checks still required

Verify with VoiceOver/Safari and NVDA/Firefox or equivalent supported combinations, real keyboard navigation, high-contrast/forced-color mode, actual browser zoom, touchscreen and a native Arabic reviewer. If authentication is added, permit password managers/paste, avoid cognitive puzzles and keep help consistently available. Ensure API authorization, session expiry and server errors remain understandable. Prevent PHI exposure in logs, notifications and exports. Those services are intentionally absent here.
