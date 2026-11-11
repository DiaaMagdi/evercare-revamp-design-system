# Forms, data operations and application boundaries

## Field anatomy and validation

Order: persistent label → input → helper → error when present. 8px label/control gap; 16px between fields; 24px between groups. Required labels explicitly include “(required)”; optional prose uses “(optional)” when ambiguity is possible. Use fieldset/legend for related choices and headings for larger sections. Labels/inputs wrap into one column below 768px.

Validate on submit and blur after a user has touched a field; avoid errors while the user is first typing. After submission, editing clears obsolete messages; blur/submit checks the new value. Error summary states count, specific corrections and focuses first invalid input. Error IDs are linked with aria-describedby alongside existing hints. HTML constraints are a client aid; server validation remains authoritative. Show server failures without clearing fields, and restore Save so retry is possible.

Submission: mark busy, guard repeat saves, preserve control dimensions, resolve to success or a recoverable error. Read-only fields remain focusable and copyable; disabled fields explain why unavailable and are excluded from submission unless business rules explicitly handle them. Dependent fields keep their label, explain prerequisites, become enabled when satisfied and clear stale dependent values only after warning where needed. A dependency must never trap focus.

Multi-step forms validate the current step before Continue, retain prior values, permit correction from review, and require one explicit final commit. The component wizard is a minimal local three-step specimen. The specimen includes Back from review and retains the entered title; production adds remote validation and persistence for its real fields. Cancel opens a discard dialog when dirty; harmless pristine cancellation needs no confirmation. Internal navigation away from unsaved forms must route through the same guard. Native beforeunload is a supplemental browser safeguard, not a guaranteed dialog on every mobile lifecycle event.

Destructive confirmations state object name/count, consequences and recoverability; Cancel receives initial focus. Irreversible deletion should have a separate confirmation with no dangerous default. Reversible actions may offer Undo when backed by a real restoration mechanism. This package never claims actual production records were changed.

## Tables and interaction order

Query pipeline: search + all filters → sort → paginate. Fixture: 18 fictional records; page sizes 3/5 by specimen. Search matches name or stable ID, case-insensitively. Filters AND together status, location and on-or-after date. Changing criteria resets page 1. Sort by name uses localeCompare and toggles ascending/descending; aria-sort mirrors it.

Selection is a Set of stable IDs, retained across pagination/filter changes, with visible count “selected across pages.” Select-all affects visible current page only; indeterminate reflects some visible rows selected. Confirm selected updates those IDs, including selected records outside current filter, and clears selection. Production bulk actions must preview count/scope and return per-row errors for partial failure. Never silently affect all server records.

Column settings intentionally affect only supplementary service/amount; identity/status/date/actions remain. Row expansion has a dedicated button with aria-expanded and appends an associated information row. Inline editing has labeled select plus Save/Cancel; Cancel/Escape restores prior value and focus returns to Edit. Production saves must handle version conflicts, preserve attempted edits and offer reload/compare.

Empty query results keep the toolbar and offer Clear filters. Loading keeps context and status. Error is distinct from empty and includes Retry. The native table uses scroll for narrow viewports; no hidden mobile-only subset silently removes essential data. For very large datasets implement server-side pagination and query cancellation. Virtualization and an ARIA spreadsheet grid are not included.

## Import/export

Local sample exports CSV/JSON and table export includes the complete filtered fixture. Quotes are escaped. When exporting user-generated cells in production, prevent spreadsheet formulas by escaping/neutralizing fields beginning with =, +, -, @, tab or carriage return, according to the organization’s data exchange policy. Verify export authorization on the server; never export sensitive hidden columns merely because they exist in a client object.

Import sequence: select → client hints (type/size) → parse → server validation → preview added/changed/rejected rows → explicit confirm → progress → result with error report and retryable rows. Define maximum file size, accepted encoding/header names, duplicate policy, timezone/currency assumptions and rollback behavior. This reference validates file extension and 5MB size and retains it locally; it does not parse or upload it. Production must validate actual content, scan files where required, protect against malicious payloads and retain audit records. Provide keyboard file browsing alongside any drag interaction.

## Backend boundaries

No authentication, API, database, role enforcement, clinical processing or messaging is implemented. Page templates show proposed workflows, not verified Evercare operational policy. All people and records are fictional. Roles are illustrative Administrator/Coordinator/Viewer and require business approval before product adoption. Authorization must be enforced on every endpoint, not only hidden buttons. Audit events must be immutable server records; a frontend table cannot establish integrity. Use durable success criteria before announcing completion and never lose input on failure.
