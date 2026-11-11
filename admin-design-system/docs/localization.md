# Localization and bidirectional content

Source material is Arabic-first. This reference documents English and includes Arabic specimens, locale formatting examples and a direction preview. It is **not a fully translated Arabic product**. Translation and terminology review remain a product integration step.

Set `<html lang="ar" dir="rtl">` for a translated Arabic page. Use lang on language islands. The reference toolbar’s RTL toggle changes layout only and leaves English document language unchanged. Use logical CSS properties. Navigation and side panels mirror; directional chevrons/arrows mirror. Logos, checkmarks, settings icons, chart time order and identifiers do not mirror. Keep natural DOM order; never reorder content solely with CSS to repair source order.

Typography: 16px body/forms, 14px minimum metadata, Arabic line-height 1.7 and normal tracking. Tahoma/Arial fallback is intentionally shipped without font binaries. Add licensed TheSansArabic via local @font-face only after rights confirmation; test all actual available weights and Arabic shaping. Do not synthesize missing heavy weights without visual review.

Allow at least 40% text expansion. Wrap labels, titles, breadcrumbs and action groups. Never concatenate translated fragments around numbers, names or gender-dependent strings; use complete translation messages with plural rules. Use Intl.PluralRules for counts and language-specific zero/one/two/few/many handling as needed.

Use Intl.NumberFormat(locale,{style:'currency',currency:'SAR'}) for money and Intl.DateTimeFormat with explicit timezone for instants. Default sample locale en-SA; Arabic demonstration ar-SA. Region alone does not establish user-preferred numbering system/calendar. Allow explicit options (e.g. calendar:'gregory', numberingSystem:'latn') when business rules require them, and document the choice. Store monetary amounts as integer minor units or a decimal-safe representation, not binary floating point business arithmetic.

Date-only values remain YYYY-MM-DD without invented timezone shifts. Store appointment instants with offset/UTC plus IANA timezone. Asia/Riyadh is the **sample clinic timezone**, not the execution machine timezone. Show absolute date/time and timezone on audit entries. Relative times must offer an absolute equivalent. Missing values display — with an accessible Not available label; zero is a real value. Percentages identify denominator and comparison period.

Use `<bdi>` for IDs, emails, URLs, mixed-language names and formatted values whose direction differs from surrounding content. Keep email/telephone controls direction=ltr when necessary. Preserve source input and avoid transliterating names. Currency symbols do not substitute for clear currency identification in multi-currency screens.
