# Website patterns

Use [the registry](components.json) to find each example. The guide shows the visual rules. The [Arabic page](../examples/longevity.html) shows a complete local composition.

## Build a section

1. Set one purpose and one primary action. Start with the [brief](../resources/section-brief-template.md).
2. Use the page order in [composition](../design-system.html#composition). Choose only the sections that support the task.
3. Use a single H1. Use H2 for sections and H3 for cards. Keep the text before the next action in the reading order.
4. Use supplied font files and semantic color variables. Check text over the final image crop. Use ink on light backgrounds and cream on dark backgrounds.
5. Keep the main action visible at phone widths. Use `lang="ar" dir="rtl"` for Arabic. Use `lang="en" dir="ltr"` for English. Keep numbers and mixed identifiers in `bdi` when needed.

## Controls

| Pattern | Expected behavior | App responsibility |
|---|---|---|
| Button or link | Use links for navigation. Use native buttons for actions. Preserve visible focus, hover, active and disabled states. | Set the URL or action. Disable repeat submissions while busy. |
| Input | Keep a visible label. Link errors with aria-describedby and set aria-invalid. | Validate input and announce the result. |
| Card | Use one clear link. Keep the title visible without hover. Use 4∶3 images for services and 16∶9 for articles. | Supply the destination, local image and alternative text. |
| FAQ | Use details and summary. Enter or Space toggles the answer. | Keep the summary short. Use a unique group name for each group. |
| Tabs | Give each button a unique ID and aria-controls. Link each panel back with aria-labelledby. The arrow keys follow visual direction. Home and End select the first and last tab. | Keep related tabs in one tablist. Set one initial aria-selected value to true. |
| Dialog | Use data-ec-open with the dialog ID. Use data-ec-close inside the dialog. Escape closes it. Focus returns to its trigger. | Set aria-labelledby and a visible close action. Keep both elements inside the wrapper. |

Set the primary action target to at least 44 × 44 CSS pixels. Use native elements for keyboard access. Preserve focus on small screens. Let content wrap. Use logical alignment and avoid reordering the source for Arabic.

## App integration

The navigation mockup illustrates the layout. The host app provides the menu, cart, price selection, booking steps and service requests. For a drawer, contain focus and restore it on close. For price changes, announce the updated price and selection. For a failed request, preserve the user's input and offer a retry.

The Arabic example adapts the existing longevity landing page's hero and booking FAQ. Its dialog gives instructions. It sends no data. Connect the existing booking action in the host project and verify current payment information before launch.

## Arabic landing pages

Set `lang="ar" dir="rtl" class="evercare-web lp-page"` on the page. Use one `.lp-container` inside the header and each section. Use `.centered` only for a complete standalone block. Use `.lp-row` for baseline groups and `.lp-actions` for section actions.

| Width | Heading / title / button | Section padding | Header |
|---|---|---|---|
| Under 640 px | 24 / 18 / 14 px | 40 px | 64 px |
| 640–1023 px | 32 / 20 / 14 px | 80 px | 64 px |
| From 1024 px | 40 / 22 / 16 px | 80 px | 72 px |

Use 16 px body text and 14 px labels. Use the display face for headings and the sans face for titles. Use spacing of 4, 8, 12, 16, 24, 40 and 80 px. Put one main action in each group. Use solid on light sections, cream on dark sections, outline for secondary actions and whatsapp for WhatsApp. Set --booking-width once per product list when the label needs more room.

Use an ordered list for steps and native radio inputs for exclusive chips. Use real prices, approved reviews and a working booking destination in the app. The example uses specimen content. For a single item, use a standalone block. For larger lists, the grid balances the last rows automatically.

[Component markup](../examples/arabic-landing.html) · [Approved Tabuk revision](https://github.com/DiaaMagdi/evercare-lp-tabuk/tree/f8d3217/src/components/lp)
