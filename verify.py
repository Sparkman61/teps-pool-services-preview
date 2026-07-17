#!/usr/bin/env python3
"""
Verification suite for Tep's Pool Services static preview.
Checks every HTML page for correctness requirements.
Run: python3 verify.py
Exits 0 on all-pass, 1 on any failure.
"""

import hashlib
import json
import re
import sys
from pathlib import Path

PUBLIC = Path(__file__).parent / "public"

EXPECTED_FILES = [
    "index.html", "about.html", "weekly.html", "remodeling.html",
    "repair.html", "specials.html", "gallery.html", "contact.html",
    "privacy-policy.html", "terms-of-service.html",
    "robots.txt", "sitemap.xml", "_redirects",
    "favicon.ico",
    "assets/favicon.ico",
    "assets/gallery_hero_1.jpg",
    "assets/gallery_hero_2.jpg",
    "assets/gallery_hero_3.jpg",
    "assets/logo-concept.svg",
    "assets/css/shared.css",
    "assets/js/shared.js",
]

HTML_FILES = [f for f in EXPECTED_FILES if f.endswith(".html")]

FAILURES = []
PASSES   = []

BASE_URL = "https://teps-pool-services-preview.pages.dev"
ORIGINAL_SITE_URL = "http://www.tepspoolservice.com/"


def fail(check: str, detail: str = ""):
    msg = f"FAIL: {check}" + (f" — {detail}" if detail else "")
    FAILURES.append(msg)
    print(msg)


def ok(check: str):
    PASSES.append(check)
    print(f"  ok: {check}")


def read_html(fname: str) -> str:
    p = PUBLIC / fname
    if not p.exists():
        fail(f"{fname} exists")
        return ""
    return p.read_text(encoding="utf-8")


# ── 1. File inventory ─────────────────────────────────────────────────────────
print("\n[1] File inventory")
for f in EXPECTED_FILES:
    p = PUBLIC / f
    if p.exists():
        ok(f"{f} exists")
    else:
        fail(f"{f} exists", "file not found")


# ── 2. Mandatory concept banner ───────────────────────────────────────────────
print("\n[2] Mandatory concept banner")
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    banners = re.findall(r'<div class="concept-banner">(.*?)</div>', html, re.I | re.S)
    if len(banners) != 1:
        fail(f"{fname}: concept banner count", f"found {len(banners)}")
        continue
    plain = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', banners[0])).strip()
    if "This is a free concept redesign — Tep's Pool Services' actual site is at" in plain:
        ok(f"{fname}: concept banner wording")
    else:
        fail(f"{fname}: concept banner wording", plain)
    links = re.findall(r'href="([^"]+)"', banners[0], re.I)
    if links == [ORIGINAL_SITE_URL]:
        ok(f"{fname}: exact original-site link")
    else:
        fail(f"{fname}: concept banner link", repr(links))
    if re.search(r'<body[^>]*>\s*<div class="concept-banner">', html, re.I):
        ok(f"{fname}: banner first in body")
    else:
        fail(f"{fname}: banner placement")

if '.concept-banner {' in (PUBLIC / 'assets/css/shared.css').read_text(encoding='utf-8'):
    ok("shared CSS: concept banner rule")
else:
    fail("shared CSS: concept banner rule missing")


# ── 2b. Authorized new-logo-concept lineage ───────────────────────────────────
print("\n[2b] New Tep's wordmark concept lineage")
source = json.loads((Path.home() / "pitch-pipeline/01_scraped/teps-pool-services.json").read_text())
if source.get("logo_path") is None:
    ok("Stage 1 logo_path remains null")
else:
    fail("Stage 1 logo_path must remain null", repr(source.get("logo_path")))
logo = (PUBLIC / "assets/logo-concept.svg").read_text(encoding="utf-8")
if "Tep's Pool Services wordmark concept" in logo and "Website Rescue design concept" in logo:
    ok("logo-concept.svg explicitly identifies its new-design origin")
else:
    fail("logo-concept.svg concept metadata missing")
for fname in HTML_FILES:
    html = read_html(fname)
    markers = (
        'src="assets/logo-concept.svg"',
        'data-asset-lineage="new-design-concept"',
        'New logo concept by Website Rescue',
        'alt="Tep\'s Pool Services — new logo concept by Website Rescue"',
        'aria-label="Tep\'s Pool Services — new logo concept by Website Rescue — Home"',
    )
    if all(marker in html for marker in markers):
        ok(f"{fname}: new logo concept is used and visibly labeled")
    else:
        fail(f"{fname}: new logo concept lineage or visible label missing")


# ── 3. Shared CSS and no inline presentation/behavior ─────────────────────────
print("\n[3] Shared CSS and no inline presentation/behavior")
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    stylesheets = re.findall(
        r'<link\b[^>]*rel=["\']stylesheet["\'][^>]*href=["\']([^"\']+)["\'][^>]*>',
        html, re.I,
    )
    if stylesheets == ["assets/css/shared.css"]:
        ok(f"{fname}: exactly one shared stylesheet")
    else:
        fail(f"{fname}: stylesheet links", repr(stylesheets))

    external_scripts = re.findall(
        r'<script\b[^>]*src=["\']([^"\']+)["\'][^>]*></script>', html, re.I,
    )
    if external_scripts == ["assets/js/shared.js"]:
        ok(f"{fname}: exactly one shared behavior script")
    else:
        fail(f"{fname}: shared behavior scripts", repr(external_scripts))

    inline_styles = re.findall(r'<style\b[^>]*>.*?</style>', html, re.I | re.S)
    if inline_styles:
        fail(f"{fname}: inline <style> forbidden", f"found {len(inline_styles)}")
    else:
        ok(f"{fname}: no inline <style>")

    style_attributes = re.findall(r'\sstyle=["\'][^"\']*["\']', html, re.I)
    if style_attributes:
        fail(f"{fname}: presentation style= attributes forbidden", repr(style_attributes))
    else:
        ok(f"{fname}: no presentation style= attributes")

    scripts = re.findall(r'<script\b([^>]*)>(.*?)</script>', html, re.I | re.S)
    bad_inline_scripts = []
    for attrs, body in scripts:
        if re.search(r'\bsrc=["\'][^"\']+["\']', attrs, re.I):
            continue
        script_type = re.search(r'\btype=["\']([^"\']+)["\']', attrs, re.I)
        if script_type and script_type.group(1).lower() == "application/ld+json":
            continue
        if body.strip():
            bad_inline_scripts.append(body.strip()[:80])
    if bad_inline_scripts:
        fail(f"{fname}: inline behavior <script> forbidden", repr(bad_inline_scripts))
    else:
        ok(f"{fname}: no inline behavior scripts (JSON-LD allowed)")


# ── 4. Casual-tier UX polish and progressive enhancement ──────────────────────
print("\n[4] Casual-tier UX polish")
shared_css = (PUBLIC / "assets/css/shared.css").read_text(encoding="utf-8")
shared_js = (PUBLIC / "assets/js/shared.js").read_text(encoding="utf-8")
for marker in ("overflow-x: clip", "grid-template-columns: repeat(2, minmax(0, 1fr))", ".contact-grid { grid-template-columns: minmax(0, 1fr); }", "overflow-wrap: anywhere"):
    if marker in shared_css:
        ok(f"responsive contact layout: {marker}")
    else:
        fail("responsive contact layout", f"missing {marker}")
for fname in HTML_FILES:
    html = read_html(fname)
    if 'data-presentation-tier="casual"' in html:
        ok(f"{fname}: casual tier declared")
    else:
        fail(f"{fname}: casual tier missing")
    if html.count('class="hero-divider hero-divider--wave"') == 1 and '<svg viewBox="0 0 1440 72"' in html:
        ok(f"{fname}: one SVG wave divider")
    else:
        fail(f"{fname}: casual wave divider missing or duplicated")
    if html.count("data-sticky-header") == 1:
        ok(f"{fname}: one condensing-header target")
    else:
        fail(f"{fname}: condensing-header target count")

ux_requirements = {
    "sticky header CSS": ".sticky-shell {",
    "condensed header CSS": ".site-header.is-condensed {",
    "no-JS reveal visibility": ".reveal { opacity: 1; transform: none; }",
    "reduced-motion CSS": "prefers-reduced-motion: reduce",
}
for label, marker in ux_requirements.items():
    if marker in shared_css:
        ok(label)
    else:
        fail(label, f"missing {marker!r}")

js_requirements = {
    "header scroll behavior": "classList.toggle('is-condensed'",
    "scroll reveal observer": "new IntersectionObserver",
    "reduced-motion behavior": "prefers-reduced-motion: reduce",
    "reveal progressive class": "classList.add('reveal', 'reveal-pending')",
    "skipped-content reveal guard": "const revealPassed = () =>",
}
for label, marker in js_requirements.items():
    if marker in shared_js:
        ok(label)
    else:
        fail(label, f"missing {marker!r}")


# ── 4b. Accessible progressive mobile navigation ─────────────────────────────
print("\n[4b] Accessible progressive mobile navigation")
for fname in HTML_FILES:
    html = read_html(fname)
    toggle_match = re.search(
        r'<button class="mobile-nav-toggle"[^>]*aria-expanded="false"[^>]*'
        r'aria-controls="([^"]+)"[^>]*>',
        html,
        re.I,
    )
    if toggle_match and toggle_match.group(1) == "primary-navigation":
        ok(f"{fname}: toggle controls the primary navigation")
    else:
        fail(f"{fname}: accessible mobile navigation toggle missing or miswired")

    nav_match = re.search(
        r'<nav class="site-nav" id="primary-navigation" aria-label="Main navigation">'
        r'(.*?)</nav>',
        html,
        re.I | re.S,
    )
    cta_match = re.search(
        r'<a class="header-cta" href="([^"]+)">Get a Free Estimate</a>',
        html,
        re.I,
    )
    expected_cta = "#contact" if fname == "index.html" else "index.html#contact"
    if nav_match and cta_match and cta_match.group(1) == expected_cta:
        nav_end = nav_match.end()
        cta_start = cta_match.start()
        if nav_end < cta_start and "header-cta" not in nav_match.group(0):
            ok(f"{fname}: estimate CTA is persistent and outside collapsible nav")
        else:
            fail(f"{fname}: estimate CTA must be a sibling after the collapsible nav")
    else:
        fail(f"{fname}: persistent estimate CTA missing or points to wrong destination")

    if nav_match and re.search(r'href="contact\.html"[^>]*>Contact</a>', nav_match.group(0), re.I):
        ok(f"{fname}: Contact page remains distinct in primary navigation")
    else:
        fail(f"{fname}: Contact page missing from primary navigation")

mobile_css_requirements = {
    "768px mobile breakpoint": "@media (max-width: 768px)",
    "toggle 44px target width": "min-width: 44px",
    "toggle 44px target height": "min-height: 44px",
    "collapse requires JS enhancement": ".mobile-nav-enhanced .site-nav",
    "open panel state": '.mobile-nav-enhanced .site-nav[data-mobile-open="true"]',
    "mobile nav links are 44px targets": ".mobile-nav-enhanced .site-nav a { min-height: 44px;",
    "persistent mobile estimate CTA": ".mobile-nav-enhanced .header-cta { display: inline-flex;",
}
for label, marker in mobile_css_requirements.items():
    if marker in shared_css:
        ok(label)
    else:
        fail(label, f"missing {marker!r}")

mobile_js_requirements = {
    "enhancement class added only by JavaScript": "classList.add('mobile-nav-enhanced')",
    "toggle synchronizes aria-expanded": "toggle.setAttribute('aria-expanded', String(opening))",
    "Escape closes and restores focus": "event.key === 'Escape'",
    "focus restoration targets toggle": "closeMenu({ restoreFocus: true })",
    "link activation closes menu": "event.target.closest('a')",
    "outside click closes menu": "!panel.contains(event.target) && !toggle.contains(event.target)",
    "breakpoint changes reset menu": "mobileQuery.addEventListener?.('change', () => closeMenu())",
}
for label, marker in mobile_js_requirements.items():
    if marker in shared_js:
        ok(label)
    else:
        fail(label, f"missing {marker!r}")


# ── 5. Exactly one H1 per page ────────────────────────────────────────────────
print("\n[2] H1 count (must be exactly 1 per page)")
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    h1s = re.findall(r"<h1[\s>]", html, re.IGNORECASE)
    if len(h1s) == 1:
        ok(f"{fname}: 1 H1")
    else:
        fail(f"{fname}: H1 count", f"found {len(h1s)}")


# ── 3. Title and meta description ─────────────────────────────────────────────
print("\n[3] Title and meta description present")
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    titles = re.findall(r"<title>(.+?)</title>", html, re.IGNORECASE | re.DOTALL)
    descs  = re.findall(r'<meta\s+name=["\']description["\'][^>]+content=["\']([^"\']+)', html, re.IGNORECASE)
    if not descs:
        descs = re.findall(r'<meta\s+content=["\']([^"\']+)["\'][^>]+name=["\']description', html, re.IGNORECASE)
    if titles and titles[0].strip():
        ok(f"{fname}: title = {titles[0][:60]!r}")
    else:
        fail(f"{fname}: title missing or empty")
    if descs and descs[0].strip():
        ok(f"{fname}: description present")
    else:
        fail(f"{fname}: meta description missing")


# ── 4. Unique titles ──────────────────────────────────────────────────────────
print("\n[4] Unique titles across pages")
titles_seen = {}
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    ts = re.findall(r"<title>(.+?)</title>", html, re.IGNORECASE | re.DOTALL)
    t = ts[0].strip() if ts else ""
    if t in titles_seen:
        fail(f"Duplicate title", f"{fname!r} shares title with {titles_seen[t]!r}: {t!r}")
    else:
        titles_seen[t] = fname
if len(titles_seen) == len(HTML_FILES):
    ok(f"All {len(HTML_FILES)} pages have unique titles")


# ── 5. Canonical URLs ─────────────────────────────────────────────────────────
print("\n[5] Canonical tags")
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    canonicals = re.findall(r'<link\s+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)', html, re.IGNORECASE)
    if not canonicals:
        canonicals = re.findall(r'<link\s+href=["\']([^"\']+)["\'][^>]+rel=["\']canonical', html, re.IGNORECASE)
    if canonicals:
        ok(f"{fname}: canonical = {canonicals[0]}")
    else:
        fail(f"{fname}: canonical tag missing")


# ── 6. OG / Twitter tags ─────────────────────────────────────────────────────
print("\n[6] OG and Twitter tags")
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    has_og    = bool(re.search(r'property=["\']og:', html, re.IGNORECASE))
    has_tw    = bool(re.search(r'name=["\']twitter:', html, re.IGNORECASE))
    if has_og:
        ok(f"{fname}: OG tags present")
    else:
        fail(f"{fname}: OG tags missing")
    if has_tw:
        ok(f"{fname}: Twitter tags present")
    else:
        fail(f"{fname}: Twitter tags missing")


# ── 7. Favicon link ───────────────────────────────────────────────────────────
print("\n[7] Favicon link in <head>")
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    favicons = re.findall(r'rel=["\']icon["\']', html, re.IGNORECASE)
    if favicons:
        ok(f"{fname}: favicon link present")
    else:
        fail(f"{fname}: favicon link missing")


# ── 8. No javascript: or empty href ──────────────────────────────────────────
print("\n[8] No javascript: or empty href=\"\" in links")
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    bad_js    = re.findall(r'href=["\']javascript:', html, re.IGNORECASE)
    bad_empty = re.findall(r'href=["\']["\']', html)  # href="" or href=''
    if bad_js:
        fail(f"{fname}: javascript: href found", str(bad_js[:3]))
    else:
        ok(f"{fname}: no javascript: hrefs")
    if bad_empty:
        fail(f"{fname}: empty href found", str(bad_empty[:3]))
    else:
        ok(f"{fname}: no empty hrefs")


# ── 9. Internal href/src targets exist ────────────────────────────────────────
print("\n[9] Internal href/src targets resolve")
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue

    # Collect all hrefs and srcs that are internal (not http, not mailto:, not tel:)
    all_links = re.findall(r'(?:href|src)=["\']([^"\']+)["\']', html, re.IGNORECASE)
    errors = []
    for link in all_links:
        # Skip external, mailto, tel, data
        if link.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#")):
            continue
        # Split fragment
        parts = link.split("#", 1)
        path_part = parts[0]
        frag_part  = parts[1] if len(parts) > 1 else None

        if path_part:
            target = PUBLIC / path_part
            if not target.exists():
                errors.append(f"  missing file: {link!r}")
            elif frag_part:
                # Check fragment exists in the target HTML
                if target.suffix == ".html":
                    target_html = target.read_text(encoding="utf-8")
                    if not re.search('id=["\']' + re.escape(frag_part) + '["\']', target_html, re.IGNORECASE):
                        errors.append(f"  fragment #{frag_part} not found in {path_part}")
        else:
            # Pure fragment #xxx — check in self
            if frag_part:
                if not re.search(f'id=["\']' + re.escape(frag_part) + r'["\']', html, re.IGNORECASE):
                    errors.append(f"  self-fragment #{frag_part} not found in {fname}")

    if errors:
        for e in errors:
            fail(f"{fname}: broken link", e)
    else:
        ok(f"{fname}: all internal links resolve")


# ── 10. Fragment IDs exist for homepage same-page links ───────────────────────
print("\n[10] Homepage fragment IDs: #top, #services, #why-teps, #contact")
index_html = read_html("index.html")
for frag_id in ["top", "services", "why-teps", "contact"]:
    pat = f'id=["\']' + re.escape(frag_id) + r'["\']'
    if re.search(pat, index_html, re.IGNORECASE):
        ok(f"index.html has id={frag_id!r}")
    else:
        fail(f"index.html missing id={frag_id!r}")


# ── 11. Subpage nav uses index.html#top, never bare # or javascript: ──────────
print("\n[11] Subpage Home nav href = index.html#top")
for fname in HTML_FILES:
    if fname == "index.html":
        continue
    html = read_html(fname)
    if not html:
        continue
    # Find the Home nav item href
    home_nav = re.findall(r'href=["\']([^"\']*)["\'][^>]*>\s*Home\s*</a>', html, re.IGNORECASE)
    if not home_nav:
        # Try opposite attribute order
        home_nav = re.findall(r'>\s*Home\s*</a>', html, re.IGNORECASE)
        if home_nav:
            # Extract nearby href
            home_nav = re.findall(r'href=["\']([^"\']+)["\'][^>]*>Home', html, re.IGNORECASE)
    if home_nav:
        href = home_nav[0]
        if href in ("index.html#top", "#top"):
            ok(f"{fname}: Home nav href = {href!r}")
        else:
            fail(f"{fname}: Home nav href", f"got {href!r}, expected 'index.html#top' or '#top'")
    else:
        fail(f"{fname}: Home nav link not found")


# ── 12. Homepage Home href is #top ────────────────────────────────────────────
print("\n[12] Homepage Home nav href is #top")
if index_html:
    home_nav = re.findall(r'href=["\']([^"\']*)["\'][^>]*>\s*Home\s*</a>', index_html, re.IGNORECASE)
    if not home_nav:
        home_nav = re.findall(r'href=["\']([^"\']+)["\'][^>]*>Home', index_html, re.IGNORECASE)
    if home_nav:
        href = home_nav[0]
        if href == "#top":
            ok(f"index.html: Home nav href = {href!r}")
        else:
            fail(f"index.html: Home nav href", f"got {href!r}, expected '#top'")
    else:
        fail("index.html: Home nav link not found")


# ── 13. No analytics beacon ───────────────────────────────────────────────────
print("\n[13] No analytics beacon in source HTML")
# Per task: no analytics beacon embedded in source (Pages-managed only at deploy time)
beacon_patterns = [
    r'beacon\.min\.js',
    r'cloudflareinsights\.com',
    r'gtag\(',
    r'google-analytics\.com',
    r'analytics\.js',
    r'googletagmanager\.com',
    r'_paq',
    r'plausible',
]
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    found_beacons = []
    for pat in beacon_patterns:
        if re.search(pat, html, re.IGNORECASE):
            found_beacons.append(pat)
    if found_beacons:
        fail(f"{fname}: analytics beacon found", str(found_beacons))
    else:
        ok(f"{fname}: no analytics beacon")


# ── 14. /scan rule in _redirects ─────────────────────────────────────────────
print("\n[14] _redirects contains /scan rule")
redir_file = PUBLIC / "_redirects"
if redir_file.exists():
    redir_content = redir_file.read_text()
    if re.search(r'^/scan\s+/\s+302', redir_content, re.MULTILINE):
        ok("_redirects: /scan / 302 rule present")
    else:
        fail("_redirects: /scan / 302 rule not found", repr(redir_content))
else:
    fail("_redirects: file not found")


# ── 15. /scan absent from sitemap ────────────────────────────────────────────
print("\n[15] /scan absent from sitemap.xml")
sitemap_file = PUBLIC / "sitemap.xml"
if sitemap_file.exists():
    sitemap_content = sitemap_file.read_text()
    if "/scan" in sitemap_content:
        fail("sitemap.xml: /scan should not appear in sitemap")
    else:
        ok("sitemap.xml: /scan correctly absent")
else:
    fail("sitemap.xml: file not found")


# ── 16. Authorized page inventory ─────────────────────────────────────────────
print("\n[16] Page inventory: seven sourced pages plus Contact and policy pages")
actual_html = sorted(f.name for f in PUBLIC.glob("*.html"))
expected_html = sorted(HTML_FILES)
if actual_html == expected_html:
    ok(f"Exactly {len(actual_html)} HTML files: {actual_html}")
else:
    fail("HTML file inventory mismatch",
         f"expected {expected_html}, got {actual_html}")


# ── 17. Verified contact info present ─────────────────────────────────────────
print("\n[17] Verified contact info in index.html")
contact_checks = {
    "phone (954) 527-1946":         r'\(954\)\s*527-1946',
    "email tepspoolserviceinc":     r'tepspoolserviceinc@gmail\.com',
    "billing email":                r'Billing@tepspoolservice\.com',
    "address Fort Lauderdale":      r'Fort Lauderdale',
    "license CPC1461098":           r'CPC1461098',
    "rating 4.9":                   r'4\.9',
    "review count 100":             r'100\+',
}
for label, pattern in contact_checks.items():
    if re.search(pattern, index_html, re.IGNORECASE):
        ok(f"index.html: {label} present")
    else:
        fail(f"index.html: {label} missing")

contact_html = read_html("contact.html")
for marker in (
    "Contact Tep&rsquo;s Pool Services",
    "(954) 527-1946",
    "tepspoolserviceinc@gmail.com",
    "Billing@tepspoolservice.com",
    "Fort Lauderdale, FL 33316",
    "Open 24 hours",
    "Fort Lauderdale, Davie, Pembroke Pines, and Broward County",
    "Service Area",
    'href="index.html#contact"',
):
    if marker in contact_html:
        ok(f"contact.html: {marker[:48]} present")
    else:
        fail("contact.html: required verified contact content missing", marker)

tel_hrefs = re.findall(r'href="(tel:[^"]+)"', contact_html, re.I)
if tel_hrefs and all(re.fullmatch(r"tel:\+[0-9]+", href) for href in tel_hrefs):
    ok("contact.html: all telephone links are digit-only and dialable")
else:
    fail("contact.html: malformed or missing telephone link", repr(tel_hrefs))
if '<form' not in contact_html and 'href="index.html#contact"' in contact_html:
    ok("contact.html: formal business-information page remains distinct from estimate form")
else:
    fail("contact.html: must remain distinct from the homepage Get a Free Estimate form")

print("\n[17a] Dedicated navigation and policy structure")
for fname in HTML_FILES:
    html = read_html(fname)
    nav_match = re.search(r'<nav class="site-nav".*?</nav>', html, re.I | re.S)
    nav = nav_match.group(0) if nav_match else ""
    for label, target in (("About Us", "about.html"), ("Contact", "contact.html")):
        if re.search(rf'href="{re.escape(target)}"[^>]*>{re.escape(label)}</a>', nav):
            ok(f"{fname}: dedicated {label} nav page")
        else:
            fail(f"{fname}: dedicated {label} nav page missing")
    if "Privacy Policy" in nav or "Terms of Service" in nav:
        fail(f"{fname}: policy links should remain in footer, not main nav")
    else:
        ok(f"{fname}: policy links excluded from main nav")
    for label, target in (("Privacy Policy", "privacy-policy.html"), ("Terms of Service", "terms-of-service.html")):
        if f'href="{target}">{label}</a>' in html:
            ok(f"{fname}: footer links {label}")
        else:
            fail(f"{fname}: footer missing {label}")

for fname, heading in (("privacy-policy.html", "Privacy Policy"), ("terms-of-service.html", "Terms of Service")):
    html = read_html(fname)
    if f"<h1>{heading}</h1>" in html and "concept preview" in html.lower():
        ok(f"{fname}: formal concept-specific policy content")
    else:
        fail(f"{fname}: formal concept-specific policy content missing")
    if html.count('data-content-lineage="approved-preview-policy"') == 1:
        ok(f"{fname}: approved preview-policy lineage declared once")
    else:
        fail(f"{fname}: approved preview-policy lineage missing or duplicated")
    if html.count('data-preview-hostname="teps-pool-services-preview.pages.dev"') == 1:
        ok(f"{fname}: preview hostname scope declared once")
    else:
        fail(f"{fname}: preview hostname scope missing or duplicated")

service_area = source.get("service_area", {})
service_area_source = Path.home() / "pitch-pipeline" / service_area.get("saved_source_path", "")
if service_area_source.is_file() and "We serve Ft Lauderdale, Davie, Pembroke Pines and Broward County." in service_area_source.read_text(encoding="utf-8"):
    ok("Stage 1 saved source proves Contact service area")
else:
    fail("Stage 1 saved source missing Contact service-area evidence")

about_html = read_html("about.html")
about_evidence = source.get("about_source", {})
about_source_path = Path.home() / "pitch-pipeline" / about_evidence.get("saved_source_path", "")
if about_source_path.is_file():
    saved_about = about_source_path.read_text(encoding="utf-8")
    required_saved_claims = (
        "started Teps Pool Service back in 1989 with one customer",
        "As Broward County has grown throughout the years, so have we",
        "the same person, the same day",
    )
    if all(claim in saved_about for claim in required_saved_claims):
        ok("Stage 1 saved About source proves the generated history claims")
    else:
        fail("Stage 1 saved About source is missing required claim evidence")
else:
    fail("Stage 1 saved About source path missing", str(about_source_path))
if "residential and commercial customers" not in about_html.lower():
    ok("about.html: unsupported residential/commercial claim absent")
else:
    fail("about.html: unsupported residential/commercial claim remains")


# ── 17b. Mandatory functional vertical-specific inquiry form ──────────────────
print("\n[17b] Functional Get a Free Estimate form")
form_match = re.search(r'<form class="inquiry-form"([\s\S]*?)</form>', index_html, re.I)
if not form_match:
    fail("index.html: inquiry form missing")
else:
    form = form_match.group(0)
    expected_action = 'action="mailto:tepspoolserviceinc@gmail.com?subject=Free%20Estimate%20Request%20from%20Website%20Preview"'
    for marker in (expected_action, 'method="post"', 'enctype="text/plain"', 'type="submit">Email My Estimate Request</button>'):
        if marker in form:
            ok(f"index.html form: {marker[:48]}")
        else:
            fail("index.html form wiring", marker)
    for field in ("Name", "Phone", "Email", "Service Needed", "Message"):
        if re.search(rf'name="{re.escape(field)}"[^>]*required', form, re.I):
            ok(f"index.html form: required {field} field")
        else:
            fail(f"index.html form: required {field} field missing")
    if "Get a Free Estimate" in index_html and "Request Pool Service" in index_html:
        ok("index.html: vertical-specific form naming")
    else:
        fail("index.html: vertical-specific form naming missing")
    if "published general email" in form and "This preview does not store your information" in form:
        ok("index.html: submission routing and privacy note disclosed")
    else:
        fail("index.html: submission routing/privacy disclosure missing")
    shared_behavior = (PUBLIC / "assets/js/shared.js").read_text(encoding="utf-8")
    if "preventDefault" not in index_html and "preventDefault" not in shared_behavior:
        ok("index.html: form submission is not intercepted")
    else:
        fail("index.html: form submission is intercepted")


# ── 18. robots.txt present and well-formed ────────────────────────────────────
print("\n[18] robots.txt")
robots_file = PUBLIC / "robots.txt"
if robots_file.exists():
    robots_content = robots_file.read_text()
    if "User-agent" in robots_content:
        ok("robots.txt: User-agent directive present")
    else:
        fail("robots.txt: User-agent directive missing")
    if "sitemap" in robots_content.lower():
        ok("robots.txt: Sitemap reference present")
    else:
        fail("robots.txt: Sitemap reference missing")
else:
    fail("robots.txt: file not found")


# ── 19. JSON-LD in index.html (verified fields only) ─────────────────────────
print("\n[19] JSON-LD structured data in index.html")
if index_html:
    jsonld_blocks = re.findall(r'<script type=["\']application/ld\+json["\']>(.*?)</script>',
                               index_html, re.DOTALL | re.IGNORECASE)
    if jsonld_blocks:
        ok(f"index.html: JSON-LD block present ({len(jsonld_blocks)} block(s))")
        import json as _json
        try:
            ld = _json.loads(jsonld_blocks[0])
            if ld.get("@type") == "LocalBusiness":
                ok("JSON-LD: @type = LocalBusiness")
            else:
                fail("JSON-LD: unexpected @type", str(ld.get("@type")))
            if "lat" not in str(jsonld_blocks[0]) and "lng" not in str(jsonld_blocks[0]):
                ok("JSON-LD: lat/lng correctly omitted")
            else:
                fail("JSON-LD: lat/lng should be omitted")
        except Exception as e:
            fail("JSON-LD: parse error", str(e))
    else:
        fail("index.html: JSON-LD block missing")


# ── 20. Image alt text non-empty ─────────────────────────────────────────────
print("\n[20] Image alt text non-empty")
for fname in HTML_FILES:
    html = read_html(fname)
    if not html:
        continue
    imgs = re.findall(r'<img([^>]+)>', html, re.IGNORECASE)
    bad_alts = []
    for img_attrs in imgs:
        alt_match = re.search(r'alt=["\']([^"\']*)["\']', img_attrs, re.IGNORECASE)
        if not alt_match:
            bad_alts.append(f"missing alt: <img{img_attrs[:60]}>")
        elif not alt_match.group(1).strip():
            bad_alts.append(f"empty alt: <img{img_attrs[:60]}>")
    if bad_alts:
        for b in bad_alts:
            fail(f"{fname}: {b}")
    else:
        ok(f"{fname}: all images have non-empty alt text")


# ── 21. Verified source image is present in the homepage hero ─────────────────
print("\n[21] Homepage hero image")
hero_match = re.search(
    r'<section class="hero">.*?<figure class="hero-media">.*?'
    r'<img[^>]+src="assets/gallery_hero_3\.jpg"[^>]+alt="([^"]+)"',
    index_html,
    re.DOTALL | re.IGNORECASE,
)
if hero_match and hero_match.group(1).strip():
    ok("index.html: verified gallery image appears in hero with alt text")
else:
    fail("index.html: verified gallery hero image missing or lacks alt text")

hero_evidence = source.get("homepage_hero", {})
expected_hero_path = "01_scraped/teps-pool-services-assets/gallery_hero_3.jpg"
if (
    hero_evidence.get("local_path") == expected_hero_path
    and hero_evidence.get("selection_role") == "approved homepage hero"
    and hero_evidence.get("source_url") == "http://www.tepspoolservice.com/index_htm_files/748.jpg"
    and hero_evidence.get("saved_source_path") == "01_scraped/teps-pool-services-assets/source/gallery.html"
):
    ok("Stage 1 explicitly approves gallery_hero_3.jpg for the homepage hero")
else:
    fail("Stage 1 homepage hero approval/provenance is incomplete", repr(hero_evidence))
stage1_hero = Path.home() / "pitch-pipeline" / expected_hero_path
published_hero = PUBLIC / "assets/gallery_hero_3.jpg"
if stage1_hero.is_file() and published_hero.is_file() and hashlib.sha256(stage1_hero.read_bytes()).digest() == hashlib.sha256(published_hero.read_bytes()).digest():
    ok("published homepage hero bytes match the approved Stage 1 asset")
else:
    fail("published homepage hero bytes do not match approved Stage 1 asset")


# ── 22. Original bright palette and prominent authorized logo concept ─────────
print("\n[22] Brand palette and logo-concept prominence")
build_source = (Path(__file__).parent / "build.py").read_text(encoding="utf-8")
for color in ("#18B9DB", "#0094B8", "#1164AC", "#495167"):
    if color in build_source:
        ok(f"build.py: verified Stage 1 color {color} present")
    else:
        fail(f"build.py: verified Stage 1 color {color} missing")
if "background: linear-gradient(135deg, var(--nav-a) 0%, var(--nav-b) 100%)" in build_source:
    ok("build.py: hero and page heroes use the original aqua/teal gradient")
else:
    fail("build.py: hero still uses the dark template gradient")
if "width: clamp(190px, 24vw, 265px)" in build_source and 'class="logo-concept-img"' in build_source:
    ok("build.py: new logo concept is prominently sized")
else:
    fail("build.py: new logo concept is missing or undersized")

exact_color_evidence = source.get("color_evidence", [])
expected_exact_colors = {"#FFFFFF", "#2B2B2B", "#495167", "#1164AC"}
observed_exact_colors = {item.get("value") for item in exact_color_evidence}
if observed_exact_colors == expected_exact_colors:
    ok("Stage 1 exact color evidence inventory is complete")
else:
    fail("Stage 1 exact color evidence inventory", repr(observed_exact_colors))
for item in exact_color_evidence:
    value = item.get("value", "")
    evidence_path = Path.home() / "pitch-pipeline" / item.get("saved_source_path", "")
    required_fields = (item.get("selector"), item.get("property"), item.get("intended_role"))
    if evidence_path.is_file() and all(required_fields) and value in evidence_path.read_text(encoding="utf-8"):
        ok(f"Stage 1 {value}: selector/property/path/role evidence verified")
    else:
        fail(f"Stage 1 {value}: incomplete or invalid exact color evidence")
approx = source.get("approximate_color_evidence", [])
if (
    len(approx) == 1
    and approx[0].get("values") == ["#18B9DB", "#0094B8"]
    and "approximate and unverified" in approx[0].get("verification", "")
):
    ok("nav gradient remains explicitly approximate/unverified")
else:
    fail("nav gradient approximation status is missing or overstated")
active_color_markers = {
    "#FFFFFF": "--bg:        #FFFFFF;",
    "#2B2B2B": "--footer:    #2B2B2B;",
    "#495167": "--accent:    #495167;",
    "#1164AC": "--text-blue: #1164AC;",
}
for color, marker in active_color_markers.items():
    if marker in shared_css:
        ok(f"generated shared CSS actively maps exact source color {color}")
    else:
        fail("generated shared CSS exact source color mapping missing", marker)


# ── Summary ───────────────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print(f"RESULTS: {len(PASSES)} passed, {len(FAILURES)} failed")
print("=" * 60)
if FAILURES:
    print("\nFailed checks:")
    for f in FAILURES:
        print(f"  {f}")
    sys.exit(1)
else:
    print("\nAll checks passed ✓")
    sys.exit(0)
