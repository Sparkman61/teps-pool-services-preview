# Tep's Pool Services — Stage 2 Static Preview

Concept redesign for **Tep's Pool Services** (Fort Lauderdale, FL) built as part of
the Website Rescue pitch pipeline.

## Overview

| Field | Value |
|---|---|
| Business | Tep's Pool Services |
| Phone | (954) 527-1946 |
| Location | Fort Lauderdale, FL 33316 |
| License | CPC1461098 |
| Rating | 4.9 ★ · 100+ Google reviews |
| Source JSON | `~/pitch-pipeline/01_scraped/teps-pool-services.json` |
| Preview URL | https://teps-pool-services-preview.pages.dev |

## Pages

| Label | File | Notes |
|---|---|---|
| Home | `index.html` | Hero, services, why Tep's, testimonials, Get a Free Estimate form |
| About Us | `about.html` | History, credentials, license |
| Contact | `contact.html` | Verified phone, emails, location, hours, and service area; links to the separate estimate form |
| Weekly Clean | `weekly.html` | 20-point service program detail |
| Remodeling | `remodeling.html` | Diamondbrite, tile, pavers, decking |
| Repair | `repair.html` | Pumps, filters, salt systems, heaters, automation |
| Specials | `specials.html` | Referral program + free estimates |
| Gallery | `gallery.html` | 3 verified iPhone 6s photos |
| Privacy Policy | `privacy-policy.html` | Preview-scoped privacy disclosures |
| Terms of Service | `terms-of-service.html` | Preview-scoped use terms |

## Build

```bash
python3 build.py
```

Reads Stage 1 JSON and verified assets → regenerates `public/` from scratch.

## Verify

```bash
python3 verify.py
```

Runs 22 check groups (408 assertions at the time of this retrofit):
- File inventory (all 21 expected files)
- Dedicated About and Contact main-nav pages; policy pages linked from every footer
- Exactly 1 H1 per page
- Unique title + meta description per page
- Canonical, OG, Twitter tags
- Favicon link in `<head>`
- No `javascript:` or empty `href` attributes
- All internal hrefs/srcs/fragments resolve
- Homepage fragment IDs: `#top`, `#services`, `#why-teps`, `#contact`
- Subpage Home nav uses `index.html#top`
- No analytics beacon in source HTML
- `_redirects`: `/scan / 302` rule present
- `/scan` absent from sitemap
- Verified contact info (phone, emails, address, license, rating, reviews)
- robots.txt well-formed
- JSON-LD: `LocalBusiness`, lat/lng omitted
- Non-empty alt text on all images

## Audit Findings Addressed

| Finding | Addressed |
|---|---|
| Zero H1/H2 headings | ✓ One H1 per page, semantic H2 sections |
| Image-only navigation | ✓ Plain text nav links throughout |
| `javascript:;` Home href | ✓ Homepage uses `#top`, subpages use `index.html#top` |
| No favicon in `<head>` | ✓ `<link rel="icon">` on every page |
| Fixed-pixel layout (1120px) | ✓ Responsive fluid CSS grid |
| Emails image-only | ✓ Visible text email addresses in nav, footer, contact cards |
| No copyright | ✓ Footer copyright line |

## Campaign Path

`_redirects` contains:
```
/scan / 302
```
`/scan` is excluded from `sitemap.xml`. Stage 3 QR codes/letters should use
`https://teps-pool-services-preview.pages.dev/scan`.

## Assets

All assets copied from verified Stage 1 sources only:
- `assets/favicon.ico` — MS Windows ICO, 16×16
- `assets/gallery_hero_1.jpg` — 500×375 JPEG (iPhone 6s, 2019-10-21)
- `assets/gallery_hero_2.jpg` — 500×375 JPEG (iPhone 6s, 2020-04-22)
- `assets/gallery_hero_3.jpg` — 500×375 JPEG (iPhone 6s, 2020-05-11)

No standalone logo asset exists on the source site. This concept uses an original
`logo-concept.svg` wordmark suggestion with visible and accessible Website Rescue lineage labels;
Stage 1 `logo_path` remains null.

## Limitations

- Nav gradient colors (`#18B9DB` / `#0094B8`) are estimates from browser screenshot
  (CSS files returned HTTP 406); marked `unverified` in Stage 1 JSON.
- Testimonials sourced from GBP review snippets (not on-site copy); anonymous snippets
  omitted (reviewer name not captured).
- Exact lat/lng omitted (not extractable per Stage 1); plus code noted in JSON only.
- Hours shown as "Open 24 hours" per GBP listing; no per-day breakdown available.
