# Evercare design system audit

Audit date: 2 October 2026. Scope: the existing reference and the corresponding local Hydrogen storefront. No visual redesign or implementation changes were made.

## 1. Executive Summary

**Maturity: Level 2 — Component Library, with substantial Level 3 documentation.** Evercare has an identifiable product language and useful shared code, but the documentation, specimens and storefront do not yet form one reliable system. It is healthy enough to support familiar editorial pages; new transactional pages or bilingual extensions still require interpretation and custom work.

**Strongest aspects:**

- Distinctive, coherent brand foundations: warm ivory/cream, ink, restrained brass, Fraunces/Jost and italic display emphasis.
- Genuine reusable storefront primitives: Button, Container, Section, Eyebrow, plus discovery, article, detail and booking components.
- Useful page grammar beyond a UI kit: photographic heroes, discovery grids, steps, editorial proof, disclosures and conversion sections.
- Deliberate distinctions between square service/article cards, rounded discovery cards and pill selectors.
- Local fonts/assets, semantic HTML examples, reduced-motion handling and bilingual support in the storefront.

**Biggest weaknesses:**

- The HTML reference is a second implementation, with confirmed visual and behavioral differences from the storefront.
- Secondary text and some brass text/focus applications have inadequate contrast.
- The cart drawer lacks the modal focus management already present in booking; journal filtering uses an incomplete tabs contract.
- Responsive prose describes storefront rules that several specimens do not implement.
- Arabic support is materially incomplete in the reference; interaction and state documentation is shallower than its visual coverage.

**Most important systemic problem:** there is no enforced contract connecting documented rules to the reusable storefront implementation. A developer following the reference faithfully can reproduce its defects and still produce a page that diverges from Evercare.

### Evidence and limits

Primary reference: [design-system.html](design-system.html), workspace revision `082421a`. Matching source was inspected read-only in `../evercare-revamp`, revision `98f0965`. These repositories were not changed during the audit.

Evidence identifiers below refer to these inspected sources:

| ID | Evidence |
|---|---|
| E1 | [Reference foundations and CSS](design-system.html): lines 9–44, including fonts, root variables, component styling and media queries |
| E2 | [Reference documentation and specimens](design-system.html): lines 53–106, particularly responsive, forms, navigation, cards, tokens and audit notes |
| E3 | [Reference interactions](design-system.html): lines 109–111, tab selection, dialog feedback and table-of-contents behavior |
| E4 | [Storefront stylesheet](../evercare-revamp/app/styles/tailwind.css): actual theme, locale overrides, editorial text and motion |
| E5 | Storefront [Button](../evercare-revamp/app/components/ui/Button.tsx), [Container](../evercare-revamp/app/components/ui/Container.tsx), [Section](../evercare-revamp/app/components/ui/Section.tsx), [Eyebrow](../evercare-revamp/app/components/ui/Eyebrow.tsx) |
| E6 | [DiscoverCard](../evercare-revamp/app/components/catalog/DiscoverCard.tsx), [ArticleCard](../evercare-revamp/app/components/journal/ArticleCard.tsx), [SignatureServices](../evercare-revamp/app/components/home/SignatureServices.tsx), [DetailShell](../evercare-revamp/app/components/detail/DetailShell.tsx) |
| E7 | [Header](../evercare-revamp/app/components/layout/Header.tsx), [ServicesMenu](../evercare-revamp/app/components/layout/ServicesMenu.tsx), [Footer](../evercare-revamp/app/components/layout/Footer.tsx), [CartDrawer](../evercare-revamp/app/components/cart/CartDrawer.tsx) |
| E8 | [BookingDialog](../evercare-revamp/app/components/booking/BookingDialog.tsx), [FormatSelector](../evercare-revamp/app/components/detail/FormatSelector.tsx), [Disclosure](../evercare-revamp/app/components/detail/Disclosure.tsx) |
| E9 | [Design extraction](../evercare-revamp/docs/design/tokens.md), [reference inventory](../evercare-revamp/docs/design/README.md), [prior spec audit](../evercare-revamp/docs/design/spec-audit.md) |
| E10 | [Journal route](../evercare-revamp/app/routes/%28%24locale%29.journal._index.tsx), [ExperienceSteps](../evercare-revamp/app/components/home/ExperienceSteps.tsx), [OverlayHero](../evercare-revamp/app/components/sections/OverlayHero.tsx), [root locale](../evercare-revamp/app/root.tsx), [site content](../evercare-revamp/app/content/site.ts) |
| E11 | Chrome DevTools MCP inspection of the local reference and supplied Hydrogen deployment; [measurements](audit-evidence/measurements.json), [reference desktop](audit-evidence/evercare-audit-desktop.png), [reference mobile interaction area](audit-evidence/evercare-audit-mobile.png), [storefront desktop](audit-evidence/evercare-audit-storefront.png), [reference tablet cards](audit-evidence/reference-tablet-cards.png), [storefront tablet cards](audit-evidence/storefront-tablet-cards.png) |
| E12 | [Section brief template](resources/section-brief-template.md) and [section creation prompt](resources/section-creation-prompt.md), added independently during the audit and inspected without modification |

All reference HTML/CSS/JavaScript was read. Source inspection included home sections, discovery and detail families, journal, about, protocols, diagnostics, partnerships, booking, navigation, footer and cart. Static checks found **55 root declarations** and **no missing local files among the 12 unique asset URLs used by the reference**. Contrast ratios were calculated from declared sRGB colors using WCAG relative luminance; these are not screenshot estimates.

No Figma file or direct Figma component mapping was available. Existing historical inspection claims in the reference are treated as historical evidence, not new verification. The web tool initially could not open the supplied deployment; subsequent **Chrome DevTools MCP inspection succeeded** after Docker and the visible Chrome debugging connection were available. All substantive browser checks below used Chrome MCP.

The reference was measured at **1440, 1200, 1024, 768, 640 and 390px**. The deployment was inspected across **1440, 1024, 768 and 390px**, covering the Arabic/English homepages, English Drips hub, Elixir detail, Journal, Book and About. This is representative coverage, not every page at every width. Desktop/mobile/tablet screenshots were visually reviewed. Reference tabs, dialog selection/feedback and focus restoration were exercised; deployed cart keyboard focus and booking Escape/focus restoration were reproduced. No booking request or commerce mutation was submitted.

**Screen-reader checks, 200%/400% zoom, complete breakpoint boundaries, long translated content, loading/network failure and booking submission remain unverified.** Deployment version identity was not independently established; observed deployed behavior is cited separately from local source. The public `evercare.sa` storefront was not separately audited.

## 2. System Inventory

| Area | Exists | Important gaps |
|---|---|---|
| Colors | Ink, ivory, cream, taupe, brass, line; reference adds deepened brass and success/error roles | Approved accessible text/surface pairings; differentiation between decorative and functional borders; documented source-to-reference mapping |
| Typography | Fraunces/Jost, Amiri/IBM Plex Sans Arabic; display utility, tracked labels, type specimens and editorial prose | Semantic type roles shared across code/docs; heading role versus size distinction; complete reference locale overrides |
| Spacing | Reference 4px scale; storefront Tailwind spacing; Section variants and repeated 20/20/56 relationships | Semantic relationship tokens consumed by components; documentation of compact/detail contexts |
| Layout | Page/shell/narrow containers; split layouts; family-specific grids; bounded reading widths | Clear box-model contract; executable responsive examples; density rules for transactional layouts |
| Shape/elevation | 2/3px controls, 8px disclosures, 12px discovery/detail shells, pills; flat cards | Booking's 8px field exception; actual drawer/modal shadows; ordered layer model |
| Icons/imagery | Lucide source, 1.5px stroke conventions, bundled photography, cover/contain treatments | Reference replaces some icons with Unicode; crop/focal-point rules and RTL demonstrations |
| Motion | 300ms controls, 500ms header, 1100ms reveal, 1400ms editorial image hover, additional product motion | Family-specific motion differences and interruptions; connection between documented motion and live specimens |
| Components | Buttons/links, fields/select/textarea/check/radio specimens; tags; service/discovery/article cards; disclosures; tabs; dialog | Full mobile/header/dropdown examples; functional cart, calendar, format/price controls and comprehensive states in the reference |
| Patterns | Discovery, editorial, FAQ, booking, cart, CTA, section composition; source booking sending/retry/success and journal empty state | Reusable validation/recovery rules, loading/empty contracts, selection semantics, overlay policy and cross-page booking decision rules |
| Responsive | Source breakpoints 640/768/1024/1280 with per-family transformations; reference also has 900/1200 documentation rules | Reference product specimens use different transformations; long labels, zoom and intermediate-width validation |
| Documentation | 24 linked entries, tokens, anatomy, brand principles, content rules, do/don't, three fragments and normalization notes; new section brief/concept resources | Source mappings, status/confidence per rule, full state matrices, ownership/versioning and contribution rules |
| Implementation | Standalone HTML and local assets; separate React/Hydrogen source library | Shared authoritative data/implementation; parity checks and portable consumer contract |

Search, pagination, tables, alerts, toasts, authentication and tooltips do not have established reusable contracts in the inspected reference. A documentation table is not evidence of a product table component. Do not add these categories merely to complete a generic checklist: establish recurring product need first. Checkout beyond the local cart was not evaluated.

The new section brief/template resources improve page-planning inputs: visitor context, purpose, proof, assets, constraints, copy, composition and mobile behavior. They direct authors to respect the design language and explore different concepts. They do not yet specify component mappings, allowed exceptions, accessibility gates or token/state contracts, so they do not resolve the implementation authority gap. E12.

## 3. Evaluation Scorecard

Scores describe the **combined reference and inspected local library**, not certified production quality. No composite average is given because evidence strength differs by dimension.

| Dimension | Score /5 | Assessment | Key Evidence |
|---|---:|---|---|
| Consistency | 3 | Strong brand continuity; divergent component contracts | Card links, typography, radii and breakpoints differ between E1/E2 and E5/E6 |
| Clarity | 3 | Clear visual intent; ambiguous authority and exception boundaries | Reference declares itself authoritative while copying selected source rules; E2/E9 |
| Coverage | 3 | Good editorial/discovery coverage; transactional specimens incomplete | Cart/format selection prose only; booking shell lacks full flow; E2/E8 |
| Scalability | 2 | Familiar pages scale; bilingual and state-heavy extensions need local invention | Arabic and responsive mismatches, missing layer/state contracts; E1/E7/E8 |
| Flexibility | 3 | Useful real variants; unrestricted overrides weaken constraint | Section spacing, Container sizes, card shapes and className escape hatches; E5/E6 |
| Usability | 3 | Clear visual hierarchy and native disclosures; incomplete behavioral reference | One dominant CTA guidance; inert mobile nav; booking feedback ignores selection; E2/E3 |
| Accessibility | 2 | Helpful semantic examples and reduced motion; shared accessibility defects remain | Measured text contrast, cart focus omission, incomplete source tabs; E1/E7/E10 |
| Maintainability | 2 | Modular storefront; duplicate reference and raw values impede propagation | Separate variable schemes, unused reference tokens and inline styling; E1/E4/E5 |
| Design-Code Parity | 2* | Extracted mockup-to-local-code evidence shows documented decisions and unresolved differences | E9 plus reference-to-code deltas in section 10; *Figma parity and deployed parity unscored* |
| Documentation | 3 | Breadth and brand-specific guidance are good; behavior and provenance incomplete | E2 documents anatomy/composition, but live examples contradict some specifications |
| Adoption | 3* | Shared library demonstrably reused in this local storefront | Route files reference Container in 8, DiscoverCard in 5, BookingDialog in 5 and DetailSection in 5; *cross-team and deployed adoption unknown* |

Reference counts indicate files containing component names, not render frequency or traffic. Section is reused through home components even though no route imports it directly. Local raw section implementations are evidence of mixed abstraction use, not proof of organizational rejection.

## 4. Foundations Audit

| Foundation | Existing system | Inconsistencies | Likely intended rule | Missing rules |
|---|---|---|---|---|
| Color | Defined warm palette, light surfaces and dark editorial blocks | Secondary taupe fails ordinary-text contrast; deep ink differs; brass becomes text/focus/status without adequate role constraints | Preserve palette; distinguish decorative brass from accessible text and functional indicators | Approved foreground/background matrix; hover/selected/error/focus roles; dark-surface distinctions |
| Typography | Fraunces display 400, Jost body, italic emphasis, restrained caps; localized source aliases | Specimens define 15px body while document defaults to 16px; several card types use 14px; H1 sizes range legitimately by page; reference h3/h4 remain Latin in Arabic | Roles such as hero, page title, section title, card title and editorial prose; semantic heading level independent of visual size | Central role tokens/classes; justified sizes per family; Arabic tracking, emphasis and line-height guidance |
| Spacing | 4px primitives and default Section 96→112; spacious 96→128; compact variants | Reference states heading-to-cards 56px but intro margin is 48px; hero examples use 26/28/36 where source uses 28/32/44; many raw values | Treat the recurring 20/20/56 section rhythm as the default; allow named hero, compact and detail relationships | Relationship tokens; distinction between documentation chrome and product examples; exception ownership |
| Grid/layout | 1→2→3 service grids; 1→2→4 steps; split compositions | Reference three-column grids skip the two-column stage; split specimens never stack; journal and discovery have different justified breakpoint schedules | Preserve pattern-specific transformations, with common primitives underneath | Minimum useful column width, long-content behavior and narrative ordering per pattern |
| Containers | Source page 1280, shell 1440, narrow 860 with internal padding | Reference applies gutters on outer section, then max-width on inner content; source Container includes gutters inside its max-width | Specify outer width, usable width and gutter separately; preserve existing source alignment | Reference box-model mapping and full-bleed/reading-width examples |
| Radius | Square service/article, 12px discovery/detail, 8px disclosure, 2px main actions, pills | Reference calls 12px "Discover only" although DetailShell also uses 12px; booking inputs are 8px versus generic 2px specimen | Radius by semantic family; retain confirmed variants rather than imposing one global radius | Booking-field rule; square discovery exception; named detail-shell role |
| Shadows/layers | Flat editorial cards and header hairline | Source booking/cart use shadow-2xl; reference says backdrop carries modal depth; header/booking share z-50, cart z-60, filters z-30 | Flat content surfaces; functional overlays have their own depth and ordering | Layer tokens, simultaneous-overlay policy and documented drawer elevation |
| Icons | Lucide source; 1.5px line utility; 12–24px by role | Reference uses ↗, ⌖ and ◇ in places where source uses SVG; some size/gap variations are functional | Lucide line style with metadata/control roles; treat decorative symbols explicitly | Icon button targets and names, decorative semantics, directional mirroring |
| Imagery | Full-bleed photographic heroes; service 4:3; article 16:9; featured 16:10; product contain | Reference fixed 260px media demos do not establish those ratios; generic alt text describes article purpose rather than image content | Preserve clinical/hospitality art direction and photo-versus-cutout distinction | Focal points per breakpoint, meaningful/decorative alt decisions, asset provenance |
| Motion | Restrained controls, reveal and slow image hover; reduced-motion support | Discover photo is 500ms/1.02 in source, versus reference generic 1400ms/1.05; reveal/header tokens are unused in reference CSS | Different motion roles are legitimate when tied to component behavior | Role-specific mappings; disabled/pressed/reduced-motion demonstrations |
| Responsive | Source Tailwind defaults and deliberate documentation nav breakpoint | Product specimens also use document-specific 900/1200 behavior without equivalent source transformations | Separate documentation-shell breakpoints from product pattern rules | Verified edge-width, RTL, zoom and long-label outcomes |

The 4px scale is a useful normalization already proposed by the reference. Repetition alone does not prove that every declared step deserves promotion into the public API. Conversely, optical offsets, icon dimensions and line-height calculations need not be forced onto that spacing scale. E1–E10 support these distinctions.

## 5. Component Audit

| Component | Health | Main issue | Systemic / Exception / Legacy / Drift / Missing | Priority |
|---|---|---|---|---|
| Buttons and links | Functional | Source supports solid cream; reference lacks equivalent specimen. Source shared Button has no common disabled/focus styling; reference adds its own | Drift / Missing rule | P1 |
| Generic fields and booking fields | Partial | Reference uses 2px cream controls and visible labels; source booking uses 8px ivory inputs with placeholder plus aria-label | Exception candidate / Drift / Missing rule | P1 |
| Booking dialog | Stronger source than reference | Source implements stages, sending/retry/success and focus handling; reference Continue always emits identical guidance, even with a city selected | Systemic source / Incomplete reference | P1 |
| Cart drawer | Weak interaction contract | Source declares modal but supplies no initial focus, focus containment, background inertness or focus restoration | Missing rule / Implementation gap | P0 |
| Header and services menu | Functional source; weak reference | Source has fixed/scroll/mobile/locale/cart behavior and Radix services menu; reference hides links without a mobile trigger | Systemic source / Drift | P1 |
| Service/discovery/article cards | Strong family model | Reference changes whole-card links to small links or no link, shares title/body styles, misses price/footer anatomy and square discovery option | Systemic families / Drift | P1 |
| Tags and product pills | Needs clarification | Tag, ProductPill and DiscoverCard badge overlap with 10px/.12em versus 9px/.15em treatments; reference reduces these to one pill | Duplication candidate / Missing rule | P2 |
| Disclosures | Functional | Native reference details versus source animated panel/question variants; native behavior is valid but visual parity is incomplete | Justified implementation alternative / Missing mapping | P2 |
| Journal filters/tabs | Weak source semantics | Source toggles a category off, with no tabpanel mapping or arrow-key contract; reference demonstrates conventional tabs with different behavior | Missing pattern rule / Drift | P1 |
| Format/price selection | Useful source | Pills/cards with aria-pressed and prices are only described in reference; no responsive/state contract demonstrated | Systemic source / Missing coverage | P1 |
| Section/container primitives | Strong source; mixed adoption | Reference and raw route sections bypass shared measurements and semantics | Systemic / Duplication / Missing exception policy | P1 |
| Footer | Functional | Reference uses generic three-column grid and different padding; clinic specimen lists Riyadh/Jeddah/Dammam, while current content identifies Riyadh/Al Khobar clinics | Drift / Content mapping gap | P2 |

P0 identifies a major core interaction/accessibility defect to address first. Chrome MCP reproduced the cart focus leak on the supplied deployment: after opening the drawer and pressing Tab, focus moved to the background `/en/tawil-al-omr` link while the modal remained open. E11 confirms the source omission affects the deployed interaction.

## 6. System vs Accident

| Classification | Example and evidence | Audit judgment |
|---|---|---|
| **Systemic** | Fraunces/Jost and warm hex palette in theme, shared utilities and repeated home/catalog/editorial usage; E4–E6/E9 | Retain as the primary visual language |
| **Systemic** | Container page/shell/narrow; Section spacing variants; consistent 20px intro relationships and 56px content separation in home sections; E5/E10 | Promote semantic roles, not every historical width/gap |
| **Systemic** | Square service/article families, rounded discovery/detail shells, restrained actions, tracked metadata; E5/E6 | Preserve family distinctions and editorial character |
| **Exception** | DiscoverCard square/tall shape for Genetic Blueprint explicitly named in code; E6 | Retain as a documented use-case variant |
| **Exception candidate** | Booking 8px fields, compact detail Section and journal's distinct grid breakpoints; E8/E10 | Do not normalize blindly; document rationale and confirm intended scope |
| **Legacy** | Older Cormorant/Inter palette coexists in captured mockup CSS; E9 | Historical extraction explicitly treats it as leftover. Current inspected theme uses Fraunces/Jost; do not claim the old system still ships live |
| **Drift** | Reference three-column grids at tablet widths, 1200px nav switch, generic card typography and partial Arabic fonts; E1/E2 versus E4–E10 | Correct reference fidelity after confirming its illustrative exceptions |
| **Duplication** | HTML button/card/layout CSS parallel to storefront components; overlapping tags and product badges | Reference duplication is confirmed; badge duplication is a candidate until product/metadata distinctions are resolved |
| **Missing rule** | Accessible secondary text role, modal focus/layer policy, filter-versus-tabs semantics, invalid/empty/retry patterns | Define functional decisions before adding more visual variants |

The latent system is an **editorial healthcare storefront with precise controls and specialized discovery/detail patterns**, not a generic square-card library. Keep the warm surfaces, serif expression, italic emphasis, photography and breathing room. Do not preserve inaccessible text pairings just because they recur.

## 7. UX & Interaction Pattern Audit

| Pattern | Status | Findings and required decisions |
|---|---|---|
| CTA hierarchy | Mostly consistent | One dominant section action is documented. Clarify when outline/solid is appropriate, link versus button semantics, and conversion versus editorial navigation. Reference inert demo buttons need an explicit specimen label |
| Navigation | Consistent in source; incomplete reference | Fixed header, transparent/solid modes, Radix dropdown, mobile panel, locale switch and cart have real implementations. Document mobile dismissal, focus, long-menu overflow and current-page indication |
| Booking entry | Undefined cross-page decision | `/book` is a concierge email handoff; service-detail BookingDialog is a staged request flow. Define which entry point is used for which user intent rather than treating both as one generic booking CTA |
| Forms/validation | Inconsistent | Reference has visible labels and linked field error. Source booking fields use aria-label and placeholder, with completion gated by nonempty trimmed values; no shared invalid-field contract is shown. Phone field is type=text without phone input affordances |
| Loading/confirmation | Exists locally; missing reusable guidance | Source booking supplies sending/aria-busy, success/status and failure/alert/retry; reference does not show these states. General loading rules cannot be inferred from a single booking implementation |
| Filtering | Semantic mismatch | Source journal changes the card collection and supports deselection; reference switches tab panels. Decide filter-button versus tabs behavior, active state, results announcement, empty state and focus expectations |
| Empty/error recovery | Partial | Journal has an empty result message; booking has retry. Document where these are inline, how input/selection survives failure and what the next action is. Do not add toasts without an evidenced need |
| Product selection | Useful, underdocumented | FormatPills/FormatCards expose selected state and prices. Define price/session/badge dependencies, unavailable options and responsive content behavior |
| Cart | Functional commerce structure, incomplete modal rules | Drawer shares cart data, overlay and Escape logic; its focus contract does not match booking. Inspect quantity/loading/error and checkout handoff before standardizing those states |
| Mobile interaction | Source-supported; unverified ergonomics | Header icon controls are 20px plus 8px padding, approximately 36px targets; reference mobile nav is prose only. Evaluate target spacing, scroll locking and overlay fit in Chrome MCP |

Modal versus drawer versus dedicated page, destructive confirmation and notification modality are not defined as general product rules. Only formalize the decisions needed by existing booking, cart and selection flows.

## 8. Responsive Audit

**Current strategy:** the storefront uses family-specific layouts on common 640/768/1024/1280 breakpoints. Page/narrow gutters switch 24→40px at 640; shell gutters switch at 768. Inline navigation starts at 1280. Discovery/service grids switch 1→2→3 at 640/1024; journal cards switch at 768/1024. Steps switch 1→2→4 at 640/1024. This is substantially systematic; different editorial and discovery thresholds are not automatically drift.

**Reference product specimens diverge.** The table combines source-derived schedules with Chrome MCP measurements. At 768px, the reference card columns measured **224px each**, versus **332px each in two columns** on the Drips hub; both screenshots show the resulting difference. At 640px, the reference retains three approximately **181px** columns. At 390px it correctly reduces the card grid to a single **342px** column.

| Width | Source rule | Reference implementation / risk |
|---|---|---|
| 1440 | Service/discovery 3 columns; inline nav | Three columns and inline sample nav; source outer-container versus reference inner-container padding still differs |
| 1280 | Inline nav begins; home H2 52px | Sample nav visible; type specimen remains desktop-sized |
| 1200–1279 | Source header uses mobile controls | Reference sample nav remains inline because hide rule is max-width:1199; documented ≥1280 contract is contradicted |
| 1024 | Service grid 3; steps 4; mobile header | Three columns fit the source schedule, but sample header supplies no mobile control |
| 768 | Service/journal grids 2; steps 2; page gutter 40 | Reference `.grid.three` remains 3 columns; gutter is 24 below 900; sidebar is horizontal documentation nav |
| 640 | Service grid 2, home H2 52, page gutter 40 | Reference three-column grid stays 3, type-H2 specimen is 42, gutter 24 |
| 390 | Single-column product cards; 24px gutter | Generic grids stack; split layout samples stay multi-column; nav links are hidden with no replacement |

Other mismatches:

- Source H2 in recurring home sections is 34→52 at 640; reference type specimen steps through 34/42/52, while actual intro uses a viewport clamp. Hero example uses a different clamp from the source's 40/58/72 schedule.
- Source footer columns begin at 768; reference `.grid.three` becomes three columns at 640.
- Source DiscoverCard padding becomes 28px at 640; reference card-pad remains 24px through 900. Product specimens inherit documentation-specific behavior.
- Source maximum page box includes padding; at a 1280px cap with 40px gutters, usable content is 1200px. Reference allows a 1280px inner content width, outside its section gutters, when enough space is available. Equal token names therefore do not guarantee alignment.
- Sticky reference navigation has no anchor scroll-margin rule. Whether focused targets or headings become obscured needs browser measurement.

Chrome MCP found no document-level horizontal overflow at the measured reference widths 1440/1024/768/390, or on the deployed homepage at 768, Elixir/Journal/Book at 390 and About at 1024. This does not validate every component or all intermediate widths. The reference's sample nav was confirmed visible at 1200 and absent at 768 with no mobile menu trigger. The deployed header at 1024 correctly showed cart/menu controls and hid inline navigation.

**Missing verification:** 320px and all intermediate-width overflow, landscape height, 200%/400% zoom, long Arabic/English labels, all image crops, mobile-menu scrolling and dialog content overflow. Screenshots validate representative crops only.

## 9. Accessibility Audit

### Confirmed facts and code defects

| Finding | Evidence | Severity / interpretation |
|---|---|---|
| Ordinary secondary text has insufficient contrast | Taupe #8A7E6D on ivory #F4EFE6 = **3.469:1**; on cream #FBF8F2 = **3.748:1**. Applied to 13–17px copy in E1/E2/E4/E6 | P0, foundation: widespread readable-copy defect against SC 1.4.3 |
| Brass is unsuitable for small text on light surfaces | #A88A5C gives **2.841:1** on ivory and **3.069:1** on cream. Source eyebrows/pills use 9–10px text; reference retains brass availability text | P1, foundation/component: confirmed declared-color failures for ordinary text |
| Reference brass focus ring is too low contrast on ivory | Global 2px outline uses #A88A5C; ivory contrast **2.841:1** | P1, accessibility role: author-supplied indicator fails the 3:1 non-text contrast threshold on that adjacent solid surface |
| Source cart modal focus management is missing | CartDrawer lacks focus placement/containment/restore or inert background implementation. On the deployment, Tab reached the background hero CTA with the drawer open; E11 | P0, implementation: confirmed keyboard focus leak; screen-reader effect still requires testing |
| Source journal tabs contract is incomplete | role=tablist/role=tab and aria-selected, but no associated tabpanels, controls or arrow-key/roving-focus implementation; allows no selected category | P1, pattern: choose valid filter semantics or complete the tab pattern |
| Reference tabs initialize every button in tab order | Chrome MCP confirmed initial indexes `[0,0,0]`; invoking the ArrowRight handler changed them to `[-1,0,-1]` and selected/focused Longevity | P2, component: initial keyboard contract contradicts subsequent state; not by itself a declaration of WCAG failure |
| Source booking lacks persistent visible field labels | aria-label provides an accessible name, but placeholders are the visible names and disappear after typing | P1, form usability: do not misreport as missing accessible names; inspect instructions and identification in context |
| Arabic reference overrides are partial | With lang=ar, Chrome MCP computed Arabic body and Amiri h2, but Fraunces h3 and Jost caps with 1.5px tracking at 10px. The temporary language change was reverted | P1, localization: confirmed role mapping gap; Arabic glyph fallback/readability still needs full translated testing |

Text AA requires 4.5:1 for ordinary text and 3:1 for qualifying large text. The values above use ordinary copy/label sizes. Disabled specimens and the intentionally bad do/don't illustration are not counted as ordinary active-component failures. [W3C SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).

The reference's deepened brass #80643F passes ordinary text contrast at **4.809:1** on ivory and **5.196:1** on cream. Error #A34D3E passes at **4.971/5.371:1**; success #476B51 at **5.254/5.677:1**. Their passing ratios do not establish accessible validation behavior. Necessary visual component boundaries and state indicators require their own contrast assessment. [W3C SC 1.4.11](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).

### Potential issues requiring testing

- Reference close control measured **27×102px at 390px** because the dialog header stretches it. It meets the basic 24px target dimensions in that measurement but misses the documented 44px minimum width; do not infer a tiny target from font size alone. Source header/cart/menu targets are commonly about 36px, with some close controls smaller. WCAG 2.2 AA's baseline is **24×24 CSS pixels with exceptions**, not a blanket 44px rule; 44px is the stronger AAA target and a useful product goal. Other targets/spacing require measurement before claiming SC 2.5.8 failure. [W3C target size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
- Field border contrast is only **1.155:1** against ivory and **1.248:1** against cream. A decorative card divider may be valid; a boundary necessary to identify an input may fail. Assess visual identification in context rather than applying 3:1 to every separator.
- Deployed booking moved initial focus to Close and restored focus to Book my consultation after Escape. Its manual Tab trap and lack of explicit background inertness still warrant screen-reader testing, complete Tab cycling and focus checks when success removes the submit button.
- Reference native dialog moved focus to Close and restored it to its trigger after programmatic close and Escape. Full keyboard cycling and scroll behavior remain unverified. Shift+Tab from the first control yielded no focused page control; this is not evidence of a background-page focus leak. Do not treat native markup as proof of complete usability.
- Test mobile menu keyboard dismissal, long-menu scrolling, journal result announcements, selected format feedback and form errors.
- Check hero contrast after image compositing/cropping, zoom/reflow, sticky focus obstruction, SVG naming/decorative handling and no-JS reveal visibility.

Positive evidence: skip link, visible global reference focus styling, field labels and associated phone error, native disclosures, named dialog, arrow/Home/End tab handling, source booking status/alert/aria-busy and reduced-motion handling. These support remediation; they do not establish WCAG compliance.

## 10. Design-Code Parity

Three artifacts exist: the historically captured Lovable mockup, the current local Hydrogen implementation, and the standalone HTML reference. No direct Figma audit was possible.

| Topic | Inspected code / design evidence | Reference | Judgment |
|---|---|---|---|
| Color tokens | Named source palette: ivory/cream/ink/taupe/brass/line; ink-deep is `oklch(18.5% 0.008 55)` | Semantic-looking hex names; dark is #24211D | Missing explicit mapping; dark value is not source-equivalent |
| Status/accent roles | Source uses palette and local states | New error/success/deepened-brass roles | Useful proposals, clearly mark additions; do not claim established source rules |
| Arabic | Source replaces font aliases and sets caps tracking .02em, display tracking 0; root sets lang and dir | Partial element overrides; .15em/- .01em remain | Material parity gap |
| Buttons | Source variant outline/solid × tone ink/cream × size sm/md | No solid-cream equivalent; added minimum heights, active transform and disabled treatment | Mixture of omission and proposed enhancement; mappings needed |
| Booking fields | Source 8px ivory, placeholder/aria-label, staged choices/calendar | 2px cream labelled generic fields and separate minimal dialog | Different component contract; retain improvements while identifying the change |
| Discovery cards | Whole-card link, responsive padding/title, optional price, badge, rounded/square; photo 500ms/1.02 | Small inner link, generic 24px title, no price, 1400ms/1.05 | Confirmed reference drift |
| Article cards | Whole-card link, 24px padding, optional excerpt/time | Article specimen has no link; generic card padding | Behavioral and dimensional drift |
| Detail shells | Rounded 12px visual/copy shell and compact header offset/spacing | Radius documented as discovery-only; no equivalent full detail composition | Missing recurring source family |
| Journal filtering | Toggleable category filter changes collection | Conventional panels with All/Longevity/Wellness tabs | Demonstrates a different UX pattern rather than mapping the current one |
| Header/footer | xl nav; mobile controls; source clinic content; deep-ink footer and actual telephone/email links | 1200 switch; passive EN/AR/diamond; no mobile trigger; footer contacts plain text | Functional/content parity incomplete |
| Tokens consumed | Source utility tokens mixed with arbitrary utilities | Root variables mixed with inline/raw values | Neither architecture enforces complete semantic token use |

Eight reference root declarations appear only in their declaration and are not referenced elsewhere in the file: `--color-border-strong`, `--space-3`, `--space-20`, `--radius-small`, `--shadow-header`, `--container-reading`, `--duration-header`, `--duration-reveal`. Some additional values occur in the copied token extract but are not consumed by CSS, such as header-height/container-shell. Thus the assertion that every demonstrated token is consumed by the specimens is too broad. Unused does not mean inherently wrong; it means the reference fails to demonstrate propagation.

Historical evidence identifies Cormorant/Inter as legacy and records normalization into Fraunces/Jost. It also records Arabic font selection as an implementation extension of a mockup that used fallbacks. **Figma-only patterns are unknown.** Code-only coverage relative to the reference includes the full calendar/booking states, cart contents, complete format selectors and details.

Deployed inspection confirmed several reference-to-deployment differences: the Drips hub has whole-card links and prices, two-column tablet behavior and 12px shells; the footer uses the source OKLCH deep ink; the journal has four category tabs with no tabpanel mappings and all four initially tabbable; `/en/book` has an email action and no form. The Elixir detail shows Single session versus Cure (3 sessions), absent from working reference specimens. This establishes observed reference drift, **not a complete mockup/Figma-to-production parity audit**.

## 11. Top Systemic Problems

### 1. Documentation and storefront are independent implementations

**Problem:** the advertised reference cannot reliably reproduce current product behavior. **Evidence:** card click regions, dark surface, field radius, grids and locale overrides differ; E1–E8. **Root cause:** copied rules and specimens have no shared data or parity contract. **Impact:** new pages inherit a parallel visual/interaction language; fixes must be repeated. **Recommendation:** designate the production library as implementation authority, map each reference example to a component/version and generate or verify documentation from shared definitions. Preserve approved accessibility improvements as explicit changes. **Priority: P1 — Implementation / Governance.**

### 2. Color roles encode appearance without guaranteeing usability

**Problem:** taupe and brass are applied to readable copy and focus indicators beyond their contrast capability. **Evidence:** 3.469/3.748 secondary text ratios and 2.841 focus-on-ivory ratio; section 9. **Root cause:** decorative and functional roles are conflated; guidance is not enforced in the token model. **Impact:** recurring readability and focus visibility defects across multiple families. **Recommendation:** approve accessible text, focus and status roles per surface; leave decorative brass/hairlines available for appropriate uses; migrate critical text first. **Priority: P0 — Foundation.**

### 3. Core interaction behavior is local rather than shared

**Problem:** modal and selection semantics depend on which component was used. **Evidence:** deployed booking restores focus after Escape; deployed cart allows Tab to the background hero CTA; deployed journal has four tabbable category tabs and no tabpanels. **Root cause:** no reusable overlay or selection behavior policy. **Impact:** keyboard users receive inconsistent or inaccessible behavior in conversion flows. **Recommendation:** define shared modal focus/inertness/Escape/restore behavior and ordered layers; resolve journal filters versus tabs; validate with keyboard and assistive technology. **Priority: P0 for cart modal behavior; P1 for selection semantics — Component / Pattern.**

### 4. Product responsiveness is contaminated by documentation layout

**Problem:** product specimens do not implement their stated breakpoint rules. **Evidence:** three columns at 768/640, missing mobile menu, 1200 navigation switch and wrong gutter/box model; section 8. **Root cause:** document shell styles and product examples share generic grid/layout classes. **Impact:** new pages may become cramped, misaligned or lose navigation at intermediate sizes. **Recommendation:** isolate documentation chrome, encode transformations by actual product family and make specimens exercise those rules; verify breakpoint boundaries and zoom. **Priority: P1 — Foundation / Implementation.**

### 5. Localization is treated as a limited font substitution

**Problem:** the reference cannot independently guide a coherent Arabic page. **Evidence:** source swaps aliases/tracking/root direction; reference overrides only body and h1/h2 and uses physical borders/padding and unmirrored directional artwork. **Root cause:** no bilingual specimen/state contract. **Impact:** fallback typography, incorrect visual hierarchy and uncertain directional behavior. **Recommendation:** document source locale aliases, tracking, logical layout, mixed-script content and mirrored directional icons; add representative Arabic patterns and long-content checks. **Priority: P1 — Foundation / Scalability.**

### 6. Semantic relationships are described but rarely enforced

**Problem:** layout/type/spacing changes require editing many raw declarations and utilities. **Evidence:** unused reading/header tokens, 48px intro gap versus 56px rule, uncentralized type sizes, raw route section styles. **Root cause:** base primitives exist, but reusable role/relationship contracts are incomplete. **Impact:** similar pages drift, and broad changes do not propagate predictably. **Recommendation:** use a small set of section, hero, card and detail relationship/type roles; retain named compact/detail exceptions; do not tokenize every isolated number. **Priority: P1 — Foundation / Maintainability.**

### 7. The reference documents appearance more fully than decisions and states

**Problem:** a consumer still invents booking, filtering, selection and recovery behavior. **Evidence:** cart/format only prose, incomplete booking demo, email handoff versus request dialog, generic pagination guidance without established component. **Root cause:** visual coverage was used as a proxy for implementation readiness. **Impact:** new conversion pages diverge while seeming visually compliant. **Recommendation:** document actual recurring state machines and decision rules; demonstrate invalid/loading/success/retry/empty/unavailable states where they already occur. **Priority: P1 — Pattern / Documentation.**

### 8. Intent, exceptions and historical evidence lack an operational lifecycle

**Problem:** documented normalization decisions coexist with older assumptions and unsupported absolutes. **Evidence:** source historical audit has open designer questions; reference says "Discover only" for a radius also used by detail shells, and uses generic clinic data. **Root cause:** no per-rule source/version/status/owner and no visible deprecation/contribution contract. **Impact:** accidental choices become canon; approved exceptions and stale content are indistinguishable. **Recommendation:** attach provenance and status to governing rules, verify factual content against current source and introduce a lightweight owner/review/deprecation process. **Priority: P2 — Governance / Documentation; elevate factual availability errors to P1 where reused in user-facing booking.**

## 12. Recommended Target System

Keep Evercare's visual identity. Evolve the architecture around the reusable source already present:

```text
Brand principles + verified art direction
                    ↓
Primitive palette, spacing, fonts, shapes, motion
                    ↓
Semantic roles: text/surface/action/focus/status/layer
       + typography roles + layout relationships
                    ↓
Locale and responsive mappings
                    ↓
Shared primitives: Button, Container, Section, Eyebrow
                    ↓
Families: service/discovery/article/detail, fields,
         disclosures, selectors, booking, cart, navigation
                    ↓
Patterns: discovery, editorial, selection, request/recovery
                    ↓
Templates: landing/hub, service detail, article, concierge
                    ↓
Pages

Documentation, examples and checks derive from these layers.
```

Use primitive → semantic → component relationships only where they reduce ambiguity. A component token is warranted for a meaningful independent control, not for every property. Locale should override relevant shared roles, as the source already does. Surface contexts should define readable foregrounds; a dark section is not evidence that a whole dark theme exists.

Separate product patterns from documentation navigation. Keep card families and legitimate density differences. Prefer one trusted implementation of existing interactive behaviors over inventing new components. The standalone reference can remain portable, but its token data, component mappings and approved deltas must be maintained alongside source releases.

## 13. Recommended Roadmap

| Phase | Work in leverage order | Completion evidence |
|---|---|---|
| **Phase 1 — Normalize** | Resolve P0 secondary-text/focus applications and cart focus behavior; decide journal semantics; establish authority; correct reference card/link/radius/color/content mappings and responsive contradictions | Approved contrast matrix; cart keyboard/background behavior verified; filter semantics consistent; documented deltas reviewed against current source |
| **Phase 2 — Systemize** | Reuse source Container/Section/families; centralize the few useful type/spacing/state/layer roles; document booking-field and square-card exceptions; implement complete Arabic mappings | Source and reference share role values/contracts; product examples follow family breakpoints; EN/AR, edge widths and zoom checks pass |
| **Phase 3 — Document** | Add component mapping/status, anatomy and state matrices; explain booking entry paths, CTA hierarchy, filters, selection, recovery and mobile behavior; demonstrate actual cart/calendar/format states | A new-page author can choose components and behaviors without inspecting original screens; examples cover existing critical states |
| **Phase 4 — Scale** | Assign owners; define contribution/deprecation/release rules; add targeted parity/accessibility checks and sample consumer templates; measure overrides and reuse in actual projects | Traceable changes, justified exceptions, regression coverage and real adoption evidence rather than component-count claims |

Do not begin with global radius unification, a new brand palette, a large component expansion or visual polish. The first investment should make the existing rules **readable, behaviorally safe and authoritative**.

### Verification completed and follow-up

Chrome MCP supplied representative desktop/tablet/mobile measurements, deployed page inspection, reference/deployment screenshots and reproduction of the cart focus, tab initialization, dialog feedback and locale mapping findings. Evidence is retained in [audit-evidence](audit-evidence/measurements.json). The reference and supplied deployment maintain a recognizable shared brand despite the documented contract gaps.

Follow-up validation should cover full keyboard cycles and screen-reader navigation, long Arabic content/RTL crops, 320px/landscape/zoom, loading and failed-network states, unavailable selector options, and booking submission/retry in an appropriate test environment. No compliance claim or completed transactional regression suite is implied by the checks performed.
