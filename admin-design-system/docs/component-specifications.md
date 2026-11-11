# Component specifications

Version 1.1.0 · 2026-10-11 · All sample people and records are fictional.

This is the normative component contract. Working files under `components/reusable-component-examples/` are frontend reference implementations, not framework packages or connected business services. All inherit `tokens/design-tokens.css` and `styles/system.css`. The reference website exposes actual rendered markup in each component’s Implementation disclosure.

## Shared state contract

Default uses semantic surface/text/border. Hover changes surface or action-hover; pressed uses action-active/selected. Focus uses 3px focus ring + 3px offset and must remain unobscured. Selected uses text plus aria-selected/aria-pressed/checked/current as appropriate, never hue alone. Disabled uses native disabled and disabled semantic colors; read-only uses readonly and remains selectable. Loading preserves dimensions, adds aria-busy, names the task, and prevents duplicate submission. Success uses success text/icon; warning explains corrective choice; errors preserve data and offer recovery; empty explains whether no data or no matches. Never apply every state mechanically to noninteractive dividers, avatars or text.

Transitions: 120ms hover, 180ms state change, 240ms large panel movement. Use ease-standard. No required meaning depends on animation; reduced-motion durations are zero and spinner animation is disabled. Target 44×44 CSS px controls in both density modes. Density changes table row spacing only; typography never shrinks below 14px.

## Dependency and reuse contract

Load tokens CSS, system CSS, icons.js, core.js, demos.js, enhancements.js in that order. `DS.demo(id)` returns an HTML specimen; insert it into a trusted root, then call `DS.init(root)`. `DS` is a global namespace for buildless reuse, not a packaged framework API. IDs are unique per rendered instance. Never interpolate untrusted values without escaping. Copy the rendered HTML/CSS and relevant behavior for framework migration; preserve semantic markup, labeling, focus and lifecycle contracts. External API, authorization, persistence and upload handlers are explicit integration boundaries.

## Buttons {#buttons}

**Purpose and usage:** Commit or cancel an explicit user action.

**Anatomy:** Label, optional leading icon, container, busy indicator.

**Variants and sizes:** Primary, secondary, tertiary, destructive; small 44px, medium 44px, large 48px.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Primary, secondary, tertiary, destructive; small 44px, medium 44px, large 48px.

**Tokens:** action, action-hover, action-active, on-action, border-control, focus, control-height, radius-md, space-2, space-4

**Dimensions / spacing / typography:** 44px minimum target; 14px/1.5 weight 600; 8px icon gap; 16px inline padding; 8px radius.

**Responsive behavior:** Wrap action groups; keep primary action visible. Full-width form footer actions below 768px.

**Accessibility / keyboard / interaction:** Enter/Space activates. Loading retains label and sets aria-busy; disable repeat submission. Destructive actions open confirmation.

**Do:** Use a specific verb and one primary action per region.

**Don't:** Do not use links for mutations or color alone for destructive meaning.

**Reusable implementation:** [buttons.html](../components/reusable-component-examples/buttons.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("buttons");
  DS.init(root);
</script>
```

## Button groups {#button-group}

**Purpose and usage:** Group closely related actions without implying a selection.

**Anatomy:** Named group and adjacent buttons.

**Variants and sizes:** Export formats; independent actions.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Export formats; independent actions.

**Tokens:** action, action-hover, action-active, on-action, border-control, focus, control-height, radius-md, space-2, space-4

**Dimensions / spacing / typography:** 44px minimum target; 14px/1.5 weight 600; 8px icon gap; 16px inline padding; 8px radius.

**Responsive behavior:** Wrap action groups; keep primary action visible. Full-width form footer actions below 768px.

**Accessibility / keyboard / interaction:** Tab reaches each action. Each button exports its named format; retain individual accessible names.

**Do:** Use role=group with a concise label.

**Don't:** Do not merge unrelated controls or remove focus outlines.

**Reusable implementation:** [button-group.html](../components/reusable-component-examples/button-group.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("button-group");
  DS.init(root);
</script>
```

## Icon buttons {#icon-buttons}

**Purpose and usage:** Offer frequent compact actions with recognizable symbols.

**Anatomy:** 44px target, 20px decorative SVG, accessible name.

**Variants and sizes:** Default, primary, destructive, disabled.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Default, primary, destructive, disabled.

**Tokens:** action, action-hover, action-active, on-action, border-control, focus, control-height, radius-md, space-2, space-4

**Dimensions / spacing / typography:** 44px minimum target; 14px/1.5 weight 600; 8px icon gap; 16px inline padding; 8px radius.

**Responsive behavior:** Wrap action groups; keep primary action visible. Full-width form footer actions below 768px.

**Accessibility / keyboard / interaction:** Enter/Space activates; aria-label states the action. Optional tooltip supplements the name.

**Do:** Name the action, for example Add appointment.

**Don't:** Do not rely on SVG filenames or title attributes as the only accessible name.

**Reusable implementation:** [icon-buttons.html](../components/reusable-component-examples/icon-buttons.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("icon-buttons");
  DS.init(root);
</script>
```

## Text input {#text-input}

**Purpose and usage:** Capture a single short textual value.

**Anatomy:** Persistent label, input, helper or error, optional required marker.

**Variants and sizes:** Text, email, telephone, password; default, invalid, disabled, read-only.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Text, email, telephone, password; default, invalid, disabled, read-only.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Use native editing keys. Validate after blur once touched, and always on submit. Preserve the entered value on errors.

**Do:** Use autocomplete and meaningful inputmode where applicable.

**Don't:** Do not replace labels with placeholders or block paste.

**Reusable implementation:** [text-input.html](../components/reusable-component-examples/text-input.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("text-input");
  DS.init(root);
</script>
```

## Textarea {#textarea}

**Purpose and usage:** Capture multi-line notes.

**Anatomy:** Label, resizable textarea, helper, limit.

**Variants and sizes:** Default, invalid, read-only, disabled.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Default, invalid, read-only, disabled.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Enter creates a new line; Tab exits. Minimum 112px height; vertical resize remains enabled; 500-character specimen limit.

**Do:** Show a maximum length before entry.

**Don't:** Do not silently truncate existing content or store clinical data in this demo.

**Reusable implementation:** [textarea.html](../components/reusable-component-examples/textarea.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("textarea");
  DS.init(root);
</script>
```

## Search input {#search}

**Purpose and usage:** Narrow an existing local result set.

**Anatomy:** Visible label, type=search input, result region.

**Variants and sizes:** Empty, populated, no results, loading for remote queries.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Empty, populated, no results, loading for remote queries.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Native clear control when supported. Local specimen filters on input; production remote search debounces 250ms and cancels stale requests.

**Do:** Preserve query when switching result pages.

**Don't:** Do not announce every keystroke assertively or issue a request for stale text.

**Reusable implementation:** [search.html](../components/reusable-component-examples/search.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("search");
  DS.init(root);
</script>
```

## Select {#select}

**Purpose and usage:** Choose one value from a short fixed set.

**Anatomy:** Label, native select, option list, helper.

**Variants and sizes:** Default, selected, required, disabled, invalid.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Default, selected, required, disabled, invalid.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Native platform keyboard behavior: arrows change selection, type-ahead finds options; commit semantics are browser dependent.

**Do:** Use an explicit empty prompt for required choices without a safe default.

**Don't:** Do not replace native controls with an unlabeled div.

**Reusable implementation:** [select.html](../components/reusable-component-examples/select.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("select");
  DS.init(root);
</script>
```

## Editable combobox {#combobox}

**Purpose and usage:** Suggest known locations while allowing typed text.

**Anatomy:** Label, input, native datalist, helper.

**Variants and sizes:** Empty, typed, suggested, unmatched.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Empty, typed, suggested, unmatched.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Native datalist keyboard support varies by browser and screen reader. Free text remains usable; use the paired native select when free text is forbidden. No custom ARIA combobox claims.

**Do:** Validate submitted values and offer a select fallback in restricted workflows.

**Don't:** Do not assume suggestions enforce membership or that native popup announcements are identical everywhere.

**Reusable implementation:** [combobox.html](../components/reusable-component-examples/combobox.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("combobox");
  DS.init(root);
</script>
```

## Multi-select {#multi-select}

**Purpose and usage:** Select several teams from a short list.

**Anatomy:** Fieldset, legend, independently labeled checkboxes.

**Variants and sizes:** None, some, all, disabled item.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. None, some, all, disabled item.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Tab navigates and Space toggles. Use checkbox group up to 8 choices; for larger sets add a labeled filter and explicit selected count.

**Do:** Keep selected values visible and provide clear-all for large sets.

**Don't:** Do not use modifier-key multi-select lists for primary mobile workflows.

**Reusable implementation:** [multi-select.html](../components/reusable-component-examples/multi-select.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("multi-select");
  DS.init(root);
</script>
```

## Checkbox {#checkbox}

**Purpose and usage:** Choose independent options or multiple table rows.

**Anatomy:** Native input, clickable label, optional helper.

**Variants and sizes:** Checked, unchecked, disabled, mixed via JS indeterminate.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Checked, unchecked, disabled, mixed via JS indeterminate.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Space toggles; label target is at least 44px high. Mixed parent state reflects children and is never a third stored value.

**Do:** Use indeterminate for partially selected pages.

**Don't:** Do not use a checkbox for immediately applied binary system settings.

**Reusable implementation:** [checkbox.html](../components/reusable-component-examples/checkbox.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("checkbox");
  DS.init(root);
</script>
```

## Radio group {#radio}

**Purpose and usage:** Choose exactly one mutually exclusive option.

**Anatomy:** Fieldset, legend, same-name native radios, labels.

**Variants and sizes:** Selected, unselected, disabled, invalid group.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Selected, unselected, disabled, invalid group.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Tab enters the group; arrows move and select, Space selects. Group name must be unique per instance.

**Do:** Use a reasonable default only when safe.

**Don't:** Do not allow multiple selections or put unrelated radios under one name.

**Reusable implementation:** [radio.html](../components/reusable-component-examples/radio.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("radio");
  DS.init(root);
</script>
```

## Switch {#switch}

**Purpose and usage:** Toggle an immediately applied local setting.

**Anatomy:** Checkbox with role=switch, stable label, track, thumb.

**Variants and sizes:** On, off, disabled, pending update.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. On, off, disabled, pending update.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Space toggles. State is exposed through native checked. Server failures revert state and announce the failure.

**Do:** Keep the label stable as the state changes.

**Don't:** Do not use switches for choices saved only by a distant Submit button.

**Reusable implementation:** [switch.html](../components/reusable-component-examples/switch.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("switch");
  DS.init(root);
</script>
```

## Date and time pickers {#date-time}

**Purpose and usage:** Schedule a precise appointment in an explicit timezone.

**Anatomy:** Native date/time inputs, labels, timezone helper.

**Variants and sizes:** Date, time, required, invalid, disabled.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Date, time, required, invalid, disabled.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Native picker and direct keyboard entry remain available. Store dates as YYYY-MM-DD and instants with offset; display Asia/Riyadh for sample appointments.

**Do:** Validate date range, timezone and availability on the server.

**Don't:** Do not infer timezone from a formatted string or translate ISO storage values.

**Reusable implementation:** [date-time.html](../components/reusable-component-examples/date-time.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("date-time");
  DS.init(root);
</script>
```

## File uploader {#file-upload}

**Purpose and usage:** Choose a local file and communicate validation before upload.

**Anatomy:** Labeled file input, accepted types, size limit, status.

**Variants and sizes:** Empty, selected, invalid type/size, uploading, success, failed.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Empty, selected, invalid type/size, uploading, success, failed.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Native browse supports keyboard; CSV/PDF specimen limit 5MB. No network upload occurs. Production revalidates content and size server-side, supports cancel and retry.

**Do:** Offer a browse alternative to any drag-and-drop target.

**Don't:** Do not treat accept as validation or announce success before upload completes.

**Reusable implementation:** [file-upload.html](../components/reusable-component-examples/file-upload.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("file-upload");
  DS.init(root);
</script>
```

## Slider {#slider}

**Purpose and usage:** Set an approximate numeric preference.

**Anatomy:** Label, native range, output, min/max/step.

**Variants and sizes:** 20–100 in increments of 5; disabled.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. 20–100 in increments of 5; disabled.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Native arrows increment, Home/End reach bounds. Output is synchronized. Use direct numeric input when an exact value is required.

**Do:** Show the current numeric value and units.

**Don't:** Do not use sliders for financial or other precision-critical input without a numeric alternative.

**Reusable implementation:** [slider.html](../components/reusable-component-examples/slider.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("slider");
  DS.init(root);
</script>
```

## Cards {#cards}

**Purpose and usage:** Group a coherent summary and its related action.

**Anatomy:** Container, heading, content, optional badge, footer action.

**Variants and sizes:** Plain, interactive action, selected, loading.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Plain, interactive action, selected, loading.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, space-3, space-4, space-6, radius-lg

**Dimensions / spacing / typography:** 16px/1.5 body, 18px/1.2 heading, 14px/1.5 metadata; panels 24px padding desktop/16px mobile; 12px radius.

**Responsive behavior:** Fluid width, min-width:0, no forced truncation of essential content; card grids stack below 768px.

**Accessibility / keyboard / interaction:** Internal links/buttons are separate focus targets; card itself is not an extra tab stop. Padding 24px desktop, 16px mobile.

**Do:** Use one heading and a clear primary destination.

**Don't:** Do not nest buttons or make the entire card clickable around other controls.

**Reusable implementation:** [cards.html](../components/reusable-component-examples/cards.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("cards");
  DS.init(root);
</script>
```

## Badges and statuses {#badges}

**Purpose and usage:** Identify a short noninteractive state.

**Anatomy:** Text, optional symbol, tinted container.

**Variants and sizes:** Neutral, information, success, warning, danger.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Neutral, information, success, warning, danger.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, space-3, space-4, space-6, radius-lg

**Dimensions / spacing / typography:** 16px/1.5 body, 18px/1.2 heading, 14px/1.5 metadata; panels 24px padding desktop/16px mobile; 12px radius.

**Responsive behavior:** Fluid width, min-width:0, no forced truncation of essential content; card grids stack below 768px.

**Accessibility / keyboard / interaction:** Not focusable. Text identifies the state independently of hue. Keep one line only for short labels; allow localization to wrap.

**Do:** Use Confirmed, Pending or Failed instead of unexplained colors.

**Don't:** Do not make noninteractive labels look like clickable buttons.

**Reusable implementation:** [badges.html](../components/reusable-component-examples/badges.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("badges");
  DS.init(root);
</script>
```

## Chips and tags {#chips}

**Purpose and usage:** Show active filters with an explicit removal action.

**Anatomy:** Filter text, container, optional remove button.

**Variants and sizes:** Static tag, removable filter, selected filter.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Static tag, removable filter, selected filter.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, space-3, space-4, space-6, radius-lg

**Dimensions / spacing / typography:** 16px/1.5 body, 18px/1.2 heading, 14px/1.5 metadata; panels 24px padding desktop/16px mobile; 12px radius.

**Responsive behavior:** Fluid width, min-width:0, no forced truncation of essential content; card grids stack below 768px.

**Accessibility / keyboard / interaction:** Remove is a 44px control named Remove [filter]. After deletion focus the next chip, otherwise return to filter input in production.

**Do:** Expose selected criteria in text.

**Don't:** Do not make the entire chip both a selection and deletion action.

**Reusable implementation:** [chips.html](../components/reusable-component-examples/chips.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("chips");
  DS.init(root);
</script>
```

## Avatars {#avatars}

**Purpose and usage:** Identify a person beside a readable name.

**Anatomy:** Image or initials fallback, name, optional role.

**Variants and sizes:** Initials, licensed photo, fallback, group.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Initials, licensed photo, fallback, group.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, space-3, space-4, space-6, radius-lg

**Dimensions / spacing / typography:** 16px/1.5 body, 18px/1.2 heading, 14px/1.5 metadata; panels 24px padding desktop/16px mobile; 12px radius.

**Responsive behavior:** Fluid width, min-width:0, no forced truncation of essential content; card grids stack below 768px.

**Accessibility / keyboard / interaction:** 44px default; 32px compact visual allowed inside a 44px target. Decorative next to name; standalone uses role=img and accessible name.

**Do:** Keep initials deterministic and accompany important identity with text.

**Don't:** Do not expose sensitive identity in decorative public previews.

**Reusable implementation:** [avatars.html](../components/reusable-component-examples/avatars.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("avatars");
  DS.init(root);
</script>
```

## Tooltips {#tooltip}

**Purpose and usage:** Provide short supplementary explanations.

**Anatomy:** Trigger, described-by relationship, noninteractive tooltip.

**Variants and sizes:** Hover, keyboard focus, dismissed.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Hover, keyboard focus, dismissed.

**Tokens:** surface, text, text-muted, border, overlay, shadow-lg, z-overlay, dialog-width, drawer-width, focus

**Dimensions / spacing / typography:** Dialog 512px max, drawer 448px; 24px padding; 24px/1.2 heading; 16px/1.5 body; 44px controls.

**Responsive behavior:** Dialogs width min(512px,100%-32px); max-height viewport-32px with internal scroll. Drawer full width at narrow viewports.

**Accessibility / keyboard / interaction:** Show on hover/focus, persist while hovered, Escape dismisses until next hover/focus. No focusable children; important instructions remain in normal text.

**Do:** Keep text concise and the trigger named independently.

**Don't:** Do not hide required information inside hover-only content.

**Reusable implementation:** [tooltip.html](../components/reusable-component-examples/tooltip.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("tooltip");
  DS.init(root);
</script>
```

## Help popover {#popover}

**Purpose and usage:** Provide persistent contextual guidance on demand.

**Anatomy:** Trigger, titled surface, close control, content.

**Variants and sizes:** Click-triggered modal help, nonmodal pattern by specification.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Click-triggered modal help, nonmodal pattern by specification.

**Tokens:** surface, text, text-muted, border, overlay, shadow-lg, z-overlay, dialog-width, drawer-width, focus

**Dimensions / spacing / typography:** Dialog 512px max, drawer 448px; 24px padding; 24px/1.2 heading; 16px/1.5 body; 44px controls.

**Responsive behavior:** Dialogs width min(512px,100%-32px); max-height viewport-32px with internal scroll. Drawer full width at narrow viewports.

**Accessibility / keyboard / interaction:** This reference uses native dialog for reliable focus containment; Escape and Close dismiss and restore focus. Nonmodal implementations must not trap focus.

**Do:** Use a persistent surface for longer help.

**Don't:** Do not place long instructions in a tooltip.

**Reusable implementation:** [popover.html](../components/reusable-component-examples/popover.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("popover");
  DS.init(root);
</script>
```

## Accordion {#accordion}

**Purpose and usage:** Disclose secondary details without losing the page context.

**Anatomy:** Native details, summary, content panel.

**Variants and sizes:** Closed, expanded; independent items.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Closed, expanded; independent items.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, space-3, space-4, space-6, radius-lg

**Dimensions / spacing / typography:** 16px/1.5 body, 18px/1.2 heading, 14px/1.5 metadata; panels 24px padding desktop/16px mobile; 12px radius.

**Responsive behavior:** Fluid width, min-width:0, no forced truncation of essential content; card grids stack below 768px.

**Accessibility / keyboard / interaction:** Enter/Space toggles the native summary. Multiple sections may remain open. Hidden contents leave the focus order automatically.

**Do:** Write summaries that identify the contents.

**Don't:** Do not hide required form errors in a collapsed section.

**Reusable implementation:** [accordion.html](../components/reusable-component-examples/accordion.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("accordion");
  DS.init(root);
</script>
```

## Divider {#divider}

**Purpose and usage:** Separate two distinct content groups.

**Anatomy:** Native hr and surrounding space.

**Variants and sizes:** Horizontal; semantic section boundary.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Horizontal; semantic section boundary.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, space-3, space-4, space-6, radius-lg

**Dimensions / spacing / typography:** 16px/1.5 body, 18px/1.2 heading, 14px/1.5 metadata; panels 24px padding desktop/16px mobile; 12px radius.

**Responsive behavior:** Fluid width, min-width:0, no forced truncation of essential content; card grids stack below 768px.

**Accessibility / keyboard / interaction:** Not interactive. Use 1px border and 24px block margin. Spacing alone is appropriate for purely decorative grouping.

**Do:** Use an hr only for a meaningful thematic break.

**Don't:** Do not add separators between every related field.

**Reusable implementation:** [divider.html](../components/reusable-component-examples/divider.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("divider");
  DS.init(root);
</script>
```

## Progress bar {#progress}

**Purpose and usage:** Communicate a known amount of completed work.

**Anatomy:** Visible task label, native progress, numerical status.

**Variants and sizes:** Determinate with value/max; indeterminate omits value.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Determinate with value/max; indeterminate omits value.

**Tokens:** text, text-muted, info, info-bg, success, success-bg, warning, warning-bg, danger, danger-bg, space-4

**Dimensions / spacing / typography:** 14px/1.5 feedback; 16px padding and 12px icon gap; 20px status icon; 44px dismiss/retry controls.

**Responsive behavior:** Wrap long messages, keep actions visible, never let toast exceed viewport minus 32px. Empty illustrations max 144px.

**Accessibility / keyboard / interaction:** Not focusable. Announce major milestones politely, not every percent. Keep cancel or retry alongside long work.

**Do:** Show quantity and phase where known.

**Don't:** Do not invent a percentage for indeterminate work.

**Reusable implementation:** [progress.html](../components/reusable-component-examples/progress.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("progress");
  DS.init(root);
</script>
```

## Loading spinner {#spinner}

**Purpose and usage:** Indicate short indeterminate work.

**Anatomy:** Decorative spinner and visible status text.

**Variants and sizes:** Inline, button-contained, region loading.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Inline, button-contained, region loading.

**Tokens:** text, text-muted, info, info-bg, success, success-bg, warning, warning-bg, danger, danger-bg, space-4

**Dimensions / spacing / typography:** 14px/1.5 feedback; 16px padding and 12px icon gap; 20px status icon; 44px dismiss/retry controls.

**Responsive behavior:** Wrap long messages, keep actions visible, never let toast exceed viewport minus 32px. Empty illustrations max 144px.

**Accessibility / keyboard / interaction:** Use role=status for the task text and aria-busy on the updating region. Reduced motion stops spinning while text still communicates state.

**Do:** Keep the existing context visible.

**Don't:** Do not leave users with an unlabeled spinning shape.

**Reusable implementation:** [spinner.html](../components/reusable-component-examples/spinner.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("spinner");
  DS.init(root);
</script>
```

## Skeleton loader {#skeleton}

**Purpose and usage:** Reserve the geometry of incoming content.

**Anatomy:** Static placeholder blocks, status label, busy region.

**Variants and sizes:** Text line, short line, card region.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Text line, short line, card region.

**Tokens:** text, text-muted, info, info-bg, success, success-bg, warning, warning-bg, danger, danger-bg, space-4

**Dimensions / spacing / typography:** 14px/1.5 feedback; 16px padding and 12px icon gap; 20px status icon; 44px dismiss/retry controls.

**Responsive behavior:** Wrap long messages, keep actions visible, never let toast exceed viewport minus 32px. Empty illustrations max 144px.

**Accessibility / keyboard / interaction:** Skeletons are aria-hidden; one parent announces loading. Reference intentionally uses no shimmer. Replace with data, empty or error state on completion.

**Do:** Match approximate final geometry.

**Don't:** Do not leave loading indefinitely or expose placeholder text to screen readers.

**Reusable implementation:** [skeleton.html](../components/reusable-component-examples/skeleton.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("skeleton");
  DS.init(root);
</script>
```

## Modal dialog {#dialog}

**Purpose and usage:** Focus attention on a bounded task or decision.

**Anatomy:** Native dialog, named heading, body, close and action controls.

**Variants and sizes:** Summary, form, confirmation; 512px default width.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Summary, form, confirmation; 512px default width.

**Tokens:** surface, text, text-muted, border, overlay, shadow-lg, z-overlay, dialog-width, drawer-width, focus

**Dimensions / spacing / typography:** Dialog 512px max, drawer 448px; 24px padding; 24px/1.2 heading; 16px/1.5 body; 44px controls.

**Responsive behavior:** Dialogs width min(512px,100%-32px); max-height viewport-32px with internal scroll. Drawer full width at narrow viewports.

**Accessibility / keyboard / interaction:** showModal provides modality. Focus first suitable control or static heading for long content; Tab stays inside, Escape closes, return focus to trigger. Review unsaved form edits before discard.

**Do:** Keep a visible Close or Cancel action.

**Don't:** Do not stack dialogs or close critical tasks by accidental backdrop click.

**Reusable implementation:** [dialog.html](../components/reusable-component-examples/dialog.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("dialog");
  DS.init(root);
</script>
```

## Drawer {#drawer}

**Purpose and usage:** Show contextual details without changing the route.

**Anatomy:** Native modal dialog, heading, content, close.

**Variants and sizes:** Trailing edge 448px desktop; full width mobile.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Trailing edge 448px desktop; full width mobile.

**Tokens:** surface, text, text-muted, border, overlay, shadow-lg, z-overlay, dialog-width, drawer-width, focus

**Dimensions / spacing / typography:** Dialog 512px max, drawer 448px; 24px padding; 24px/1.2 heading; 16px/1.5 body; 44px controls.

**Responsive behavior:** Dialogs width min(512px,100%-32px); max-height viewport-32px with internal scroll. Drawer full width at narrow viewports.

**Accessibility / keyboard / interaction:** Same modal keyboard contract as dialog. Logical inline-end follows direction; body is inert while open. Internal scroll handles tall content.

**Do:** Use for supplementary tasks and previews.

**Don't:** Do not squeeze a primary complex form into a narrow drawer.

**Reusable implementation:** [drawer.html](../components/reusable-component-examples/drawer.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("drawer");
  DS.init(root);
</script>
```

## Toast {#toast}

**Purpose and usage:** Confirm a completed nonblocking action.

**Anatomy:** Polite live message, optional action, dismiss button.

**Variants and sizes:** Success, informational; persistent until dismissed.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Success, informational; persistent until dismissed.

**Tokens:** text, text-muted, info, info-bg, success, success-bg, warning, warning-bg, danger, danger-bg, space-4

**Dimensions / spacing / typography:** 14px/1.5 feedback; 16px padding and 12px icon gap; 20px status icon; 44px dismiss/retry controls.

**Responsive behavior:** Wrap long messages, keep actions visible, never let toast exceed viewport minus 32px. Empty illustrations max 144px.

**Accessibility / keyboard / interaction:** Does not steal focus. Dismiss is 44px and keyboard accessible. This reference retains messages until dismissed (maximum 3); persistent failures use inline alerts.

**Do:** State exactly what completed.

**Don't:** Do not use disappearing toasts as the only place to recover from errors.

**Reusable implementation:** [toast.html](../components/reusable-component-examples/toast.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("toast");
  DS.init(root);
</script>
```

## Alerts {#alerts}

**Purpose and usage:** Explain actionable information or an error near its context.

**Anatomy:** Icon, title, message, optional next action.

**Variants and sizes:** Information, success, warning, danger.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Information, success, warning, danger.

**Tokens:** text, text-muted, info, info-bg, success, success-bg, warning, warning-bg, danger, danger-bg, space-4

**Dimensions / spacing / typography:** 14px/1.5 feedback; 16px padding and 12px icon gap; 20px status icon; 44px dismiss/retry controls.

**Responsive behavior:** Wrap long messages, keep actions visible, never let toast exceed viewport minus 32px. Empty illustrations max 144px.

**Accessibility / keyboard / interaction:** Dynamic urgent errors use role=alert; routine updates use role=status. Static examples are plain content to avoid noisy announcements.

**Do:** Offer a recovery step and preserve user input.

**Don't:** Do not use color as the only signal or assertive alerts for every update.

**Reusable implementation:** [alerts.html](../components/reusable-component-examples/alerts.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("alerts");
  DS.init(root);
</script>
```

## Notification center {#notifications}

**Purpose and usage:** Review recent operational events.

**Anatomy:** Unread count, list, timestamp, relevant action.

**Variants and sizes:** Unread, read, empty, loading, failure.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Unread, read, empty, loading, failure.

**Tokens:** text, text-muted, info, info-bg, success, success-bg, warning, warning-bg, danger, danger-bg, space-4

**Dimensions / spacing / typography:** 14px/1.5 feedback; 16px padding and 12px icon gap; 20px status icon; 44px dismiss/retry controls.

**Responsive behavior:** Wrap long messages, keep actions visible, never let toast exceed viewport minus 32px. Empty illustrations max 144px.

**Accessibility / keyboard / interaction:** List reading order is newest first; opening the drawer does not mark messages read automatically. Production persists explicit read state.

**Do:** Show absolute date/time on demand.

**Don't:** Do not expose private patient data in global notification previews.

**Reusable implementation:** [notifications.html](../components/reusable-component-examples/notifications.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("notifications");
  DS.init(root);
</script>
```

## Empty state {#empty-state}

**Purpose and usage:** Explain a genuinely empty collection and its next action.

**Anatomy:** Decorative illustration, title, reason, creation action.

**Variants and sizes:** First use, no search results, cleared list.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. First use, no search results, cleared list.

**Tokens:** text, text-muted, info, info-bg, success, success-bg, warning, warning-bg, danger, danger-bg, space-4

**Dimensions / spacing / typography:** 14px/1.5 feedback; 16px padding and 12px icon gap; 20px status icon; 44px dismiss/retry controls.

**Responsive behavior:** Wrap long messages, keep actions visible, never let toast exceed viewport minus 32px. Empty illustrations max 144px.

**Accessibility / keyboard / interaction:** Primary button creates a sample appointment. Search-empty retains filters and offers reset rather than creating misleading content.

**Do:** Distinguish no data from failed loading.

**Don't:** Do not imply a backend failure means zero records.

**Reusable implementation:** [empty-state.html](../components/reusable-component-examples/empty-state.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("empty-state");
  DS.init(root);
</script>
```

## Error state {#error-state}

**Purpose and usage:** Explain a failed operation and help the user recover.

**Anatomy:** Illustration, heading, clear message, retry.

**Variants and sizes:** Network, partial load, validation, unexpected failure.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Network, partial load, validation, unexpected failure.

**Tokens:** text, text-muted, info, info-bg, success, success-bg, warning, warning-bg, danger, danger-bg, space-4

**Dimensions / spacing / typography:** 14px/1.5 feedback; 16px padding and 12px icon gap; 20px status icon; 44px dismiss/retry controls.

**Responsive behavior:** Wrap long messages, keep actions visible, never let toast exceed viewport minus 32px. Empty illustrations max 144px.

**Accessibility / keyboard / interaction:** Retry preserves query and input. Demonstration retry resolves locally; production must not claim recovery until the request succeeds.

**Do:** Keep unaffected UI usable.

**Don't:** Do not expose stack traces or use ambiguous Something happened messages.

**Reusable implementation:** [error-state.html](../components/reusable-component-examples/error-state.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("error-state");
  DS.init(root);
</script>
```

## Confirmation dialog {#confirmation}

**Purpose and usage:** Prevent accidental destructive actions.

**Anatomy:** Specific title, consequence, cancel and destructive action.

**Variants and sizes:** Archive, delete, revoke; reversible vs irreversible.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Archive, delete, revoke; reversible vs irreversible.

**Tokens:** surface, text, text-muted, border, overlay, shadow-lg, z-overlay, dialog-width, drawer-width, focus

**Dimensions / spacing / typography:** Dialog 512px max, drawer 448px; 24px padding; 24px/1.2 heading; 16px/1.5 body; 44px controls.

**Responsive behavior:** Dialogs width min(512px,100%-32px); max-height viewport-32px with internal scroll. Drawer full width at narrow viewports.

**Accessibility / keyboard / interaction:** Initial focus is the safe action. Escape cancels. For irreversible bulk deletion include record count and require explicit confirmation.

**Do:** Name the action and its scope.

**Don't:** Do not add confirmation to harmless navigation or make destructive action the default focus.

**Reusable implementation:** [confirmation.html](../components/reusable-component-examples/confirmation.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("confirmation");
  DS.init(root);
</script>
```

## Step indicators and wizard {#steps}

**Purpose and usage:** Show progress through a bounded multistep task.

**Anatomy:** Ordered list, step number/title, current marker, next/back actions.

**Variants and sizes:** Current, completed, future, error.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Current, completed, future, error.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** aria-current=step identifies position. Validate current step before advancing; preserve prior values. Three-step demo collects, reviews and confirms locally.

**Do:** Keep an explicit review before committing high-impact changes.

**Don't:** Do not represent future steps as completed or force repeated data entry.

**Reusable implementation:** [steps.html](../components/reusable-component-examples/steps.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("steps");
  DS.init(root);
</script>
```

## Command / search {#command}

**Purpose and usage:** Find documentation and components quickly.

**Anatomy:** Dialog, labeled search, linked results, close.

**Variants and sizes:** Empty query, matching results, no results.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Empty query, matching results, no results.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** Button or Ctrl/Cmd+K opens; Tab navigates actual links; Escape closes. It is a search dialog, not an ARIA listbox with incomplete keyboard semantics.

**Do:** Keep a visible trigger available without the shortcut.

**Don't:** Do not intercept unmodified character keys.

**Reusable implementation:** [command.html](../components/reusable-component-examples/command.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("command");
  DS.init(root);
</script>
```

## Expanded and nested sidebar {#sidebar}

**Purpose and usage:** Provide stable application-level destinations.

**Anatomy:** Brand, groups, icon/text links, current indicator, nested details.

**Variants and sizes:** Expanded 256px, nested open/closed, active.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Expanded 256px, nested open/closed, active.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** Tab visits links; Enter follows. Current route uses aria-current=page. Native details toggles nested navigation; no menu roles on ordinary links.

**Do:** Use source order as reading order and stable labels.

**Don't:** Do not rely on icons alone in expanded navigation.

**Reusable implementation:** [sidebar.html](../components/reusable-component-examples/sidebar.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("sidebar");
  DS.init(root);
</script>
```

## Collapsed sidebar {#collapsed-sidebar}

**Purpose and usage:** Recover desktop workspace while preserving navigation.

**Anatomy:** 72px rail, named icon links, expand control.

**Variants and sizes:** Expanded/collapsed at >=1024px.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Expanded/collapsed at >=1024px.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** Tab reaches each link; accessible labels remain available. Tooltips supplement names. Mobile uses drawer instead of the rail.

**Do:** Persist the choice per user in the consuming app.

**Don't:** Do not hide essential destinations when collapsed.

**Reusable implementation:** [collapsed-sidebar.html](../components/reusable-component-examples/collapsed-sidebar.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("collapsed-sidebar");
  DS.init(root);
</script>
```

## Top navigation bar {#topbar}

**Purpose and usage:** Hold workspace identity and global actions.

**Anatomy:** Workspace label, search, notifications, profile.

**Variants and sizes:** Desktop sticky, mobile static and wrapped.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Desktop sticky, mobile static and wrapped.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** At 72px minimum height; may grow with text zoom. Region uses header landmark. Collapse secondary text before controls; never overlap focus targets.

**Do:** Keep controls in a logical reading order.

**Don't:** Do not freeze a fixed height when translated text wraps.

**Reusable implementation:** [topbar.html](../components/reusable-component-examples/topbar.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("topbar");
  DS.init(root);
</script>
```

## Breadcrumbs {#breadcrumbs}

**Purpose and usage:** Explain hierarchical location and allow upward navigation.

**Anatomy:** Named nav, ordered list, linked ancestors, current page.

**Variants and sizes:** Short, deep, mobile wrapping.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Short, deep, mobile wrapping.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** Current page is text with aria-current=page. Separators are decorative. On mobile wrap rather than hide essential ancestors.

**Do:** Use hierarchy, not browsing history.

**Don't:** Do not add redundant Home at every independent root.

**Reusable implementation:** [breadcrumbs.html](../components/reusable-component-examples/breadcrumbs.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("breadcrumbs");
  DS.init(root);
</script>
```

## Tabs {#tabs}

**Purpose and usage:** Switch related panels in place.

**Anatomy:** Tablist, tabs, associated tabpanels.

**Variants and sizes:** Selected, unselected, disabled only when justified.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Selected, unselected, disabled only when justified.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** One tab stop; arrows select adjacent tabs (RTL-aware), Home/End reach boundaries; Tab enters panel. Instant local panels allow automatic activation.

**Do:** Associate tabs and panels by stable unique IDs.

**Don't:** Do not use tabs for navigation to unrelated pages or hide loading indefinitely.

**Reusable implementation:** [tabs.html](../components/reusable-component-examples/tabs.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("tabs");
  DS.init(root);
</script>
```

## Segmented controls {#segmented}

**Purpose and usage:** Switch among a small set of display modes.

**Anatomy:** Named group, toggle buttons, selected treatment.

**Variants and sizes:** 2–4 options, one selected, disabled option.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. 2–4 options, one selected, disabled option.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** Tab reaches each button; Enter/Space sets aria-pressed. This is a button group, not tablist. Update the related view or status.

**Do:** Use concise parallel labels.

**Don't:** Do not pack many unrelated filters into a segmented control.

**Reusable implementation:** [segmented.html](../components/reusable-component-examples/segmented.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("segmented");
  DS.init(root);
</script>
```

## Mobile navigation {#mobile-navigation}

**Purpose and usage:** Make all destinations available below desktop width.

**Anatomy:** Menu trigger, named modal drawer, links, close.

**Variants and sizes:** Closed/open under 1024px.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Closed/open under 1024px.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** Trigger has accessible name; showModal contains focus. Escape closes; following a destination closes drawer. Targets remain 44px.

**Do:** Include every essential desktop destination.

**Don't:** Do not leave background links tabbable beneath a visual overlay.

**Reusable implementation:** [mobile-navigation.html](../components/reusable-component-examples/mobile-navigation.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("mobile-navigation");
  DS.init(root);
</script>
```

## User profile menu {#profile-menu}

**Purpose and usage:** Expose user-specific destinations and account operations.

**Anatomy:** Named trigger, avatar, menu items.

**Variants and sizes:** Closed, open, focused item.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Closed, open, focused item.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** Enter/Space or Down opens; Up/Down cycles, Home/End jumps, Escape closes and restores focus, Tab closes. No real account actions occur.

**Do:** Separate account actions from workspace navigation.

**Don't:** Do not sign out on merely opening the menu.

**Reusable implementation:** [profile-menu.html](../components/reusable-component-examples/profile-menu.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("profile-menu");
  DS.init(root);
</script>
```

## Action menu {#action-menu}

**Purpose and usage:** Expose secondary actions for a record.

**Anatomy:** Named trigger, anchored menu, menuitems.

**Variants and sizes:** Closed, open, item focus, destructive item.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Closed, open, item focus, destructive item.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** Same menu keyboard contract. Click outside closes. Trigger always names the associated record when repeated in tables.

**Do:** Keep frequent actions visible outside the overflow menu.

**Don't:** Do not put inaccessible unlabeled ellipsis buttons in every row.

**Reusable implementation:** [action-menu.html](../components/reusable-component-examples/action-menu.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("action-menu");
  DS.init(root);
</script>
```

## Context menu {#context-menu}

**Purpose and usage:** Offer contextual shortcuts with a discoverable alternative.

**Anatomy:** Record region, right-click listener, visible Actions trigger, menu.

**Variants and sizes:** Mouse context, keyboard trigger.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Mouse context, keyboard trigger.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** Right-click opens same accessible menu as visible trigger. Keyboard users use Actions; optional Shift+F10 may be added by app. Native content menus elsewhere remain intact.

**Do:** Keep a visible equivalent for every action.

**Don't:** Do not require right-click or long-press to access essential operations.

**Reusable implementation:** [context-menu.html](../components/reusable-component-examples/context-menu.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("context-menu");
  DS.init(root);
</script>
```

## Pagination {#pagination}

**Purpose and usage:** Move through a bounded result set.

**Anatomy:** Range/count, previous/next buttons, current page.

**Variants and sizes:** First, middle, last, empty.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. First, middle, last, empty.

**Tokens:** text, text-muted, action, selected, surface, border, focus, sidebar-width, sidebar-collapsed, topbar-height

**Dimensions / spacing / typography:** 14px/1.5 text, 20px icons, 12px gap; 44px targets; 256px sidebar, 72px rail and topbar; 8px radius.

**Responsive behavior:** Desktop shell >=1024px; below use modal navigation. Tabs scroll internally; breadcrumbs and button groups wrap. Mirror logical placement in RTL.

**Accessibility / keyboard / interaction:** Buttons use disabled at boundaries; page change updates polite status. Preserve filters/sort. Production restores focus to table heading when results replace a remote region.

**Do:** Show visible range and total when known.

**Don't:** Do not present an invented total when the API only supports cursors.

**Reusable implementation:** [pagination.html](../components/reusable-component-examples/pagination.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("pagination");
  DS.init(root);
</script>
```

## Data table {#data-table}

**Purpose and usage:** Inspect, compare and operate on structured records.

**Anatomy:** Toolbar, scroll region, caption, headers, body, selection, row actions, pagination.

**Variants and sizes:** Default, sorted, filtered, selected, expanded, edited, loading, empty, error.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Default, sorted, filtered, selected, expanded, edited, loading, empty, error.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Native table semantics, not an ARIA grid. Tab reaches controls; sort sets aria-sort. Search/filter/sort precede pagination. Selection persists by ID across pages; select-all applies only to current page.

**Do:** Preserve row names, all essential columns and action access in horizontal table scroll.

**Don't:** Do not use div grids without header relationships or select unloaded rows silently.

**Reusable implementation:** [data-table.html](../components/reusable-component-examples/data-table.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("data-table");
  DS.init(root);
</script>
```

## Advanced filters {#advanced-filters}

**Purpose and usage:** Combine independent constraints on records.

**Anatomy:** Search, status, location, earliest date, visible results and reset.

**Variants and sizes:** Collapsed/expanded, applied, no matches, reset.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Collapsed/expanded, applied, no matches, reset.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** All filters combine with AND; apply locally on input/change, reset page to 1. Clear filters restores all criteria. Show active criterion values even with empty results.

**Do:** Explain operators and allow every criterion to be cleared.

**Don't:** Do not hide the filter toolbar when there are no results.

**Reusable implementation:** [advanced-filters.html](../components/reusable-component-examples/advanced-filters.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("advanced-filters");
  DS.init(root);
</script>
```

## Inline editing {#inline-editing}

**Purpose and usage:** Edit one table value while preserving row context.

**Anatomy:** Edit trigger, labeled native control, Save/Cancel.

**Variants and sizes:** View, editing, saving, success, error.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. View, editing, saving, success, error.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Enter uses explicit Save button; Escape/Cancel discards. Save updates the row and restores focus to its edit control. Production handles concurrency/version conflict and keeps failed edits.

**Do:** Use for short low-risk changes with explicit commit.

**Don't:** Do not save destructive changes silently on blur.

**Reusable implementation:** [inline-editing.html](../components/reusable-component-examples/inline-editing.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("inline-editing");
  DS.init(root);
</script>
```

## Table loading and empty states {#table-states}

**Purpose and usage:** Keep data feedback structurally consistent.

**Anatomy:** Stable toolbar/headers, busy body or empty/error panel.

**Variants and sizes:** Loading, no data, no matches, network failure.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Loading, no data, no matches, network failure.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Only updating region uses aria-busy. Static skeleton specimen describes loading. Keep existing rows during refresh when safe; show failure with Retry.

**Do:** Differentiate a search miss from a new account’s empty data.

**Don't:** Do not collapse the toolbar or erase filter state during refresh.

**Reusable implementation:** [table-states.html](../components/reusable-component-examples/table-states.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("table-states");
  DS.init(root);
</script>
```

## KPI cards {#kpi}

**Purpose and usage:** Summarize one operational measure with context.

**Anatomy:** Label, value, unit, comparison period, optional icon.

**Variants and sizes:** Number, currency, percent, unavailable, loading.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Number, currency, percent, unavailable, loading.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Not interactive unless a real drilldown exists. Tabular numerals; compare like time periods; verbal direction accompanies change.

**Do:** State period and denominator where needed.

**Don't:** Do not imply an increase is always favorable or replace missing data with zero.

**Reusable implementation:** [kpi.html](../components/reusable-component-examples/kpi.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("kpi");
  DS.init(root);
</script>
```

## Charts and legends {#charts}

**Purpose and usage:** Show trends with a readable equivalent data view.

**Anatomy:** Figure, caption, marks, labels, legend, data table.

**Variants and sizes:** Bar specimen; line and stacked variants follow same text/table contract.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Bar specimen; line and stacked variants follow same text/table contract.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Chart summary describes values/trend; View data is a native disclosure. No hover-only values. All categories are labeled independently of color.

**Do:** Offer exact tabular values and identifiable series patterns for multi-series charts.

**Don't:** Do not communicate series only through hue or leave unlabeled axes in analytical charts.

**Reusable implementation:** [charts.html](../components/reusable-component-examples/charts.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("charts");
  DS.init(root);
</script>
```

## Dashboard widgets {#widgets}

**Purpose and usage:** Package a focused summary and useful next step.

**Anatomy:** Heading, relevant metric/content, optional action.

**Variants and sizes:** Summary, progress, activity, empty, loading.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Summary, progress, activity, empty, loading.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Source reading order is priority order. Widgets stack on mobile; no drag-only layout controls. Dedicated action opens the related detail.

**Do:** Keep scope and reporting period visible.

**Don't:** Do not mix unrelated metrics under one heading.

**Reusable implementation:** [widgets.html](../components/reusable-component-examples/widgets.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("widgets");
  DS.init(root);
</script>
```

## Activity feed {#activity}

**Purpose and usage:** Show human-readable recent events.

**Anatomy:** Ordered event list, action, actor/subject, timestamp.

**Variants and sizes:** New events, empty, loading, error.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. New events, empty, loading, error.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Newest first for activity; use time datetime and explicit timezone. Append announcements politely without stealing focus.

**Do:** Use concise human-readable actions.

**Don't:** Do not use an activity feed as a substitute for immutable compliance audit storage.

**Reusable implementation:** [activity.html](../components/reusable-component-examples/activity.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("activity");
  DS.init(root);
</script>
```

## Timeline {#timeline}

**Purpose and usage:** Explain an ordered sequence of milestones.

**Anatomy:** List, marker, event heading, description, timestamp.

**Variants and sizes:** Completed, current, upcoming, failed.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Completed, current, upcoming, failed.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Chronological order for process history; source order must match visual order. Icons and labels identify state; line is decorative.

**Do:** Choose and state ascending/descending order consistently.

**Don't:** Do not reverse DOM order solely with CSS.

**Reusable implementation:** [timeline.html](../components/reusable-component-examples/timeline.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("timeline");
  DS.init(root);
</script>
```

## Audit / history display {#audit}

**Purpose and usage:** Expose accountable changes with before/after evidence.

**Anatomy:** Actor, timestamp, object/event ID, action, old/new values.

**Variants and sizes:** Read-only log, filtered log, export, permission-limited.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Read-only log, filtered log, export, permission-limited.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Use semantic table and accessible scroll. Store immutable events server-side; UI cannot guarantee audit integrity. Redact secrets and protected data.

**Do:** Show exact timezone and stable identifiers.

**Don't:** Do not allow inline editing of audit events or claim frontend logs are tamper-proof.

**Reusable implementation:** [audit.html](../components/reusable-component-examples/audit.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("audit");
  DS.init(root);
</script>
```

## Data formatting {#formatting}

**Purpose and usage:** Keep numerical, temporal and multilingual values unambiguous.

**Anatomy:** Value, unit/currency, locale, timezone, unavailable label.

**Variants and sizes:** Currency, number, percent, date-only, instant, missing.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Currency, number, percent, date-only, instant, missing.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Intl formats display only; canonical values remain typed. SAR uses currency code or locale symbol. bdi isolates values; missing uses a spoken Not available label, never zero.

**Do:** Use tabular numerals and align numerical columns to inline-end.

**Don't:** Do not concatenate currency symbols manually or parse localized display strings.

**Reusable implementation:** [formatting.html](../components/reusable-component-examples/formatting.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("formatting");
  DS.init(root);
</script>
```

## Import and export {#import-export}

**Purpose and usage:** Move data with clear scope and review.

**Anatomy:** File chooser, validation report, review, confirm; export scope and download.

**Variants and sizes:** Valid/invalid file, partial row errors, processing, cancelled, complete.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Valid/invalid file, partial row errors, processing, cancelled, complete.

**Tokens:** text, text-muted, surface, surface-subtle, border, selected, action, chart-1, chart-2, row-height, space-3, space-4

**Dimensions / spacing / typography:** 14px/1.5 table and labels; 16px inline/12px block cell padding; row minimum 56px comfortable or 44px compact; numbers tabular.

**Responsive behavior:** Table min-width 704px in named focusable horizontal scroller; never hide essential columns by breakpoint. Widgets/KPIs stack or use 2 columns at small widths.

**Accessibility / keyboard / interaction:** Export uses filtered set, not only visible page. CSV quote every field and neutralize formula-leading user values in production. Import validates locally then server-side, previews changes, confirms and reports row failures.

**Do:** Name format and scope before downloading.

**Don't:** Do not silently export sensitive hidden fields or claim browser validation is sufficient.

**Reusable implementation:** [import-export.html](../components/reusable-component-examples/import-export.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("import-export");
  DS.init(root);
</script>
```

## Forms and validation {#validation}

**Purpose and usage:** Collect a complete record with recoverable errors.

**Anatomy:** Label/control/helper, error summary, groups, save/cancel, status.

**Variants and sizes:** Pristine, touched, invalid, submitting, success, failed, dirty.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Pristine, touched, invalid, submitting, success, failed, dirty.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Submit validates all required fields and focuses first invalid field; inline errors are linked. Production blur validation after touch, pending submit guard, server field errors, preserved edits, cancel warning. This demo submits locally.

**Do:** Use explicit required markers and no redundant data entry.

**Don't:** Do not discard input on failure or disable paste/password managers.

**Reusable implementation:** [validation.html](../components/reusable-component-examples/validation.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("validation");
  DS.init(root);
</script>
```

## Field states {#field-states}

**Purpose and usage:** Standardize differences between editable, invalid and unavailable values.

**Anatomy:** Same field anatomy with state-specific attributes/messages.

**Variants and sizes:** Default, hover, focus, invalid, read-only, disabled, success.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Default, hover, focus, invalid, read-only, disabled, success.

**Tokens:** text, text-muted, surface, border-control, danger, focus, control-height, space-2, space-4, radius-md

**Dimensions / spacing / typography:** 44px minimum control; 16px/1.5 input; 14px/1.5 label/helper; 8px label gap, 16px field gap; 8px radius.

**Responsive behavior:** Two-column fields only >=768px; stack below. Labels wrap; native controls max-width 100%; mobile input text stays 16px.

**Accessibility / keyboard / interaction:** Read-only stays focusable and copyable; disabled leaves tab order. Error message supplements border. Clear stale errors after editing and revalidate before submit.

**Do:** Explain why a disabled field is unavailable.

**Don't:** Do not treat read-only as disabled or rely on red borders alone.

**Reusable implementation:** [field-states.html](../components/reusable-component-examples/field-states.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("field-states");
  DS.init(root);
</script>
```

## Permission denied {#permission}

**Purpose and usage:** Explain a role boundary and show a permitted route.

**Anatomy:** Illustration, heading, explanation, permitted destination/contact guidance.

**Variants and sizes:** Unauthenticated, insufficient role, access revoked.

**States:** Default; hover/focus-visible/pressed for interactive controls; selected or expanded when applicable; disabled/read-only/loading/success/warning/error/empty only where meaningful. Unauthenticated, insufficient role, access revoked.

**Tokens:** text, text-muted, info, info-bg, success, success-bg, warning, warning-bg, danger, danger-bg, space-4

**Dimensions / spacing / typography:** 14px/1.5 feedback; 16px padding and 12px icon gap; 20px status icon; 44px dismiss/retry controls.

**Responsive behavior:** Wrap long messages, keep actions visible, never let toast exceed viewport minus 32px. Empty illustrations max 144px.

**Accessibility / keyboard / interaction:** Do not render restricted records. UI hiding is not authorization: production endpoints enforce role permissions. A permitted destination remains keyboard accessible.

**Do:** Explain how to contact an administrator without leaking restricted details.

**Don't:** Do not offer a fake Request access button without a delivery path.

**Reusable implementation:** [permission.html](../components/reusable-component-examples/permission.html).

```html
<div id="example"></div>
<script>
  const root = document.getElementById("example");
  root.innerHTML = DS.demo("permission");
  DS.init(root);
</script>
```
