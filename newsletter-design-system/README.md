# Newsletter design system assets

Open [`index.html`](index.html) for the visual reference and [`design-spec.md`](design-spec.md) for the extracted written specification.

## Social icon catalog

All icons below are extracted from the SVGs embedded in the supplied newsletter. Each social mark is white, 22 × 22px, and intended for the newsletter's deep navy footer. Link each icon to its corresponding social profile and give the link an accessible name.

| Name | Local SVG | Profile URL in sample |
|---|---|---|
| TikTok | [`assets/icons/tiktok.svg`](assets/icons/tiktok.svg) | https://www.tiktok.com/@evercaresa |
| X | [`assets/icons/x.svg`](assets/icons/x.svg) | https://x.com/Evercaresa |
| Snapchat | [`assets/icons/snapchat.svg`](assets/icons/snapchat.svg) | https://www.snapchat.com/@evercaresa |
| YouTube | [`assets/icons/youtube.svg`](assets/icons/youtube.svg) | https://www.youtube.com/@evercaresa |
| LinkedIn | [`assets/icons/linkedin.svg`](assets/icons/linkedin.svg) | https://www.linkedin.com/company/evercaresa/posts/?feedView=all |
| Instagram | [`assets/icons/instagram.svg`](assets/icons/instagram.svg) | https://www.instagram.com/Evercaresa |
| Facebook | [`assets/icons/facebook.svg`](assets/icons/facebook.svg) | https://www.facebook.com/p/Evercaresa-61556741938716/ |

The sample contains social profile links, not Shopify CDN image URLs for icons. If the source SVGs are uploaded to Shopify, replace the local icon `src` with the resulting asset URL. Keep the profile destination in the anchor `href`; it is a different URL.

## Logo variants

| Asset | Intended use | Display size |
|---|---|---:|
| [`assets/icons/evercare-masthead.svg`](assets/icons/evercare-masthead.svg) | Masthead; blue and logo-ink mark | About 120px wide |
| [`assets/icons/evercare-footer.svg`](assets/icons/evercare-footer.svg) | Footer variant | About 130–140px wide |

## Shopify-hosted sources in the sample

The guide uses the supplied font URLs directly and shows the supplied editorial and product images. These are image/font assets, not icons.

- Fonts: `TheSansArabic-Light.otf`, `TheSansArabic-SemiLight.otf`, `TheSansArabic-SemiBold.otf`, `TheSansArabic-Bold.otf`, `TheSansArabic-ExtraBold.otf`, and `TheSansArabic-Black.otf` under `cdn.shopify.com/s/files/1/0628/7933/4505/files/`.
- Editorial images: `section1_image.png`, `section2_image.jpg`, `section3_image.jpg`.
- Product images: the Shopify file URLs are visible in the product grid example in `index.html`.

Email support for SVG varies. Treat the local SVGs as the reference artwork and use verified Shopify-hosted PNG fallbacks for production clients that do not render SVG reliably.
