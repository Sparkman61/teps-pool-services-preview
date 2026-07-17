#!/usr/bin/env python3
"""
Stage 2 static-site builder for Tep's Pool Services.
Source of truth: ~/pitch-pipeline/01_scraped/teps-pool-services.json
All copy and assets are from the Stage 1 JSON and verified asset directory only.
"""

import json
import shutil
from pathlib import Path

# ── Paths ────────────────────────────────────────────────────────────────────
REPO_ROOT   = Path(__file__).parent
SRC_ASSETS  = Path.home() / "pitch-pipeline/01_scraped/teps-pool-services-assets"
JSON_FILE   = Path.home() / "pitch-pipeline/01_scraped/teps-pool-services.json"
PUBLIC      = REPO_ROOT / "public"

# ── Source data ──────────────────────────────────────────────────────────────
data = json.loads(JSON_FILE.read_text())

BUSINESS    = data["business_name"]          # "Tep's Pool Services"
ORIGINAL_SITE_URL = data["source_url"]
PRESENTATION_TIER = "casual"  # consumer pool-service vertical; structural only
PHONE       = data["phone"]                  # "(954) 527-1946"
PHONE_HREF  = "+1" + "".join(ch for ch in PHONE if ch.isdigit())
EMAIL       = data["contact_email"]          # "tepspoolserviceinc@gmail.com"
BILL_EMAIL  = data["billing_email"]          # "Billing@tepspoolservice.com"
ADDRESS     = data["address"]                # "Fort Lauderdale, FL 33316"
RATING      = data["rating"]                 # 4.9
REVIEW_CNT  = data["review_count"]           # 100
HOURS       = data["hours"]                  # "Open 24 hours"
SERVICE_AREA = data["service_area"]["display"]
LICENSE     = "CPC1461098"                   # stated on every page per domain_verification

# Exact saved-source palette plus the separately identified approximate nav gradient.
COLORS = {
    "bg":        "#FFFFFF",
    "footer":    "#2B2B2B",
    "accent":    "#495167",
    "text_blue": "#1164AC",
    "nav_a":     "#18B9DB",   # approx from browser screenshot (unverified exact hex)
    "nav_b":     "#0094B8",   # approx from browser screenshot (unverified exact hex)
}

SERVICES = data["services"]
TESTIMONIALS = data["testimonials"]

BASE_URL = "https://teps-pool-services-preview.pages.dev"

# ── Pages ─────────────────────────────────────────────────────────────────────
PAGES = [
    {
        "label":       "Home",
        "file":        "index.html",
        "canonical":   f"{BASE_URL}/",
        "title":       f"{BUSINESS} | Pool Cleaning & Repair — Fort Lauderdale, FL",
        "description": (
            "Tep's Pool Services offers weekly pool cleaning, remodeling, repair, "
            "and more in Fort Lauderdale, FL. 4.9 ★ rating with 100+ Google reviews. "
            "Call (954) 527-1946."
        ),
        "og_image":    f"{BASE_URL}/assets/gallery_hero_1.jpg",
        "is_home":     True,
    },
    {
        "label":       "About Us",
        "file":        "about.html",
        "canonical":   f"{BASE_URL}/about.html",
        "title":       f"About Us | {BUSINESS} — Fort Lauderdale Pool Experts",
        "description": (
            "Learn about Tep's Pool Services, founded by Tep in 1989 and serving the "
            "Fort Lauderdale area. Licensed contractor CPC1461098."
        ),
        "og_image":    f"{BASE_URL}/assets/gallery_hero_2.jpg",
        "is_home":     False,
    },
    {
        "label":       "Contact",
        "file":        "contact.html",
        "canonical":   f"{BASE_URL}/contact.html",
        "title":       f"Contact {BUSINESS} | Fort Lauderdale Pool Service",
        "description": (
            "Contact Tep's Pool Services in Fort Lauderdale by phone or email for pool "
            "cleaning, repair, remodeling, billing questions, or a free estimate."
        ),
        "og_image":    f"{BASE_URL}/assets/gallery_hero_1.jpg",
        "is_home":     False,
    },
    {
        "label":       "Weekly Clean",
        "file":        "weekly.html",
        "canonical":   f"{BASE_URL}/weekly.html",
        "title":       f"Weekly Pool Cleaning | {BUSINESS} — 20-Point Service",
        "description": (
            "Tep's Pool Services provides a thorough 20-point weekly pool cleaning "
            "program in Fort Lauderdale. Keep your pool sparkling all year."
        ),
        "og_image":    f"{BASE_URL}/assets/gallery_hero_1.jpg",
        "is_home":     False,
    },
    {
        "label":       "Remodeling",
        "file":        "remodeling.html",
        "canonical":   f"{BASE_URL}/remodeling.html",
        "title":       f"Pool Remodeling & Resurfacing | {BUSINESS}",
        "description": (
            "Pool remodeling specialists in Fort Lauderdale. Diamondbrite, Florida Stucco, "
            "glass tiles, travertine pavers, and patio decking by Tep's Pool Services."
        ),
        "og_image":    f"{BASE_URL}/assets/gallery_hero_3.jpg",
        "is_home":     False,
    },
    {
        "label":       "Repair",
        "file":        "repair.html",
        "canonical":   f"{BASE_URL}/repair.html",
        "title":       f"Pool Repair Services | {BUSINESS} — Pumps, Filters & More",
        "description": (
            "Expert pool repair in Fort Lauderdale: pumps, filters, salt systems, heaters, "
            "timers, automated controls, and leak detection. Call Tep's Pool Services."
        ),
        "og_image":    f"{BASE_URL}/assets/gallery_hero_1.jpg",
        "is_home":     False,
    },
    {
        "label":       "Specials",
        "file":        "specials.html",
        "canonical":   f"{BASE_URL}/specials.html",
        "title":       f"Specials & Referral Offer | {BUSINESS}",
        "description": (
            "Refer a friend to Tep's Pool Services and earn one free month of pool service. "
            "Free no-obligation estimates available in Fort Lauderdale, FL."
        ),
        "og_image":    f"{BASE_URL}/assets/gallery_hero_2.jpg",
        "is_home":     False,
    },
    {
        "label":       "Gallery",
        "file":        "gallery.html",
        "canonical":   f"{BASE_URL}/gallery.html",
        "title":       f"Photo Gallery | {BUSINESS} — Pool Work in Fort Lauderdale",
        "description": (
            "Browse photos of pool cleaning, remodeling, and repair work by "
            "Tep's Pool Services in Fort Lauderdale, FL."
        ),
        "og_image":    f"{BASE_URL}/assets/gallery_hero_1.jpg",
        "is_home":     False,
    },
    {
        "label":       "Privacy Policy",
        "file":        "privacy-policy.html",
        "canonical":   f"{BASE_URL}/privacy-policy.html",
        "title":       f"Privacy Policy | {BUSINESS} Concept Preview",
        "description": "Privacy information for the Tep's Pool Services concept preview.",
        "og_image":    f"{BASE_URL}/assets/gallery_hero_1.jpg",
        "is_home":     False,
        "main_nav":    False,
    },
    {
        "label":       "Terms of Service",
        "file":        "terms-of-service.html",
        "canonical":   f"{BASE_URL}/terms-of-service.html",
        "title":       f"Terms of Service | {BUSINESS} Concept Preview",
        "description": "Terms for using the Tep's Pool Services concept preview.",
        "og_image":    f"{BASE_URL}/assets/gallery_hero_1.jpg",
        "is_home":     False,
        "main_nav":    False,
    },
]

# ── Shared CSS ────────────────────────────────────────────────────────────────
CSS = f"""
:root {{
  --bg:        {COLORS['bg']};
  --footer:    {COLORS['footer']};
  --accent:    {COLORS['accent']};
  --text-blue: {COLORS['text_blue']};
  --nav-a:     {COLORS['nav_a']};
  --nav-b:     {COLORS['nav_b']};
  --white:     #ffffff;
  --gray-light:#f4f6f8;
  --radius:    6px;
}}
*, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
html {{ scroll-behavior: smooth; max-width: 100%; overflow-x: clip; }}
body {{
  font-family: 'Segoe UI', Arial, sans-serif;
  background: var(--bg);
  color: #222;
  line-height: 1.6;
  max-width: 100%;
  overflow-x: clip;
}}

/* ── Concept disclaimer ── */
.concept-banner {{
  position: relative; z-index: 100;
  padding: .65rem 1rem;
  border-bottom: 1px solid #eadb8a;
  background: #fff3bf; color: #2b250d;
  text-align: center; font-size: .9rem; font-weight: 700;
  overflow-wrap: anywhere;
}}
.concept-banner a {{ color: var(--text-blue); font-weight: 900; }}

/* ── Skip link ── */
.skip-link {{
  position: absolute; top: -40px; left: 0;
  background: var(--text-blue); color: #fff;
  padding: .5rem 1rem; z-index: 9999;
  transition: top .2s;
}}
.skip-link:focus {{ top: 0; }}

/* ── Site header / wordmark ── */
.sticky-shell {{
  position: sticky; top: 0; z-index: 90;
  box-shadow: 0 4px 18px rgba(0,0,0,.12);
}}
.site-header {{
  background: var(--bg);
  padding: 1.25rem 22rem .85rem 1.5rem;
  display: flex; align-items: center; justify-content: space-between;
  flex-wrap: wrap; gap: .5rem;
  border-bottom: 2px solid {COLORS['footer']};
  position: relative;
  transition: padding .22s ease;
}}
.site-header.is-condensed {{ padding-top: .45rem; padding-bottom: .35rem; }}
.site-header.is-condensed .logo-concept-img {{ width: 166px; }}
.site-header.is-condensed .logo-concept-location {{ display: none; }}
.site-header.is-condensed .header-contact {{ top: .55rem; }}
.site-header.is-condensed .header-contact small {{ display: none; }}
.wordmark {{
  display: flex;
  align-items: center;
  gap: .75rem;
  text-decoration: none;
  min-width: 0;
}}
.logo-concept-img {{
  display: block;
  width: clamp(190px, 24vw, 265px);
  height: auto;
  transition: width .22s ease;
}}
.logo-concept-meta {{ display: grid; gap: .3rem; justify-items: start; }}
.logo-concept-label {{
  display: inline-block;
  padding: .22rem .5rem;
  border: 1px solid #8bcfdf;
  border-radius: 999px;
  background: #eaf9fc;
  color: #005b78;
  font-size: .66rem;
  font-weight: 800;
  line-height: 1.2;
}}
.logo-concept-location {{
  color: var(--accent);
  font-size: .78rem;
  line-height: 1.25;
}}
.header-contact {{
  font-size: .95rem;
  color: var(--accent);
  text-align: right;
  position: absolute;
  left: calc(100vw - 20.5rem);
  right: auto;
  top: 1.25rem;
  width: 19rem;
}}
.header-contact a {{
  color: var(--text-blue);
  font-weight: 700;
  text-decoration: none;
  font-size: 1.05rem;
}}
.header-contact a:hover {{ text-decoration: underline; }}

/* ── Nav: reusable progressive mobile-navigation capability ── */
.nav-bar {{
  position: relative;
  display: flex;
  align-items: stretch;
  background: linear-gradient(to bottom, var(--nav-a), var(--nav-b));
}}
.site-nav {{ flex: 1 1 auto; min-width: 0; }}
.site-nav ul {{
  list-style: none;
  display: flex; flex-wrap: wrap;
  max-width: 1140px; margin: 0 auto;
}}
.site-nav a {{
  display: block;
  padding: .75rem 1.1rem;
  color: #fff;
  text-decoration: none;
  font-weight: 600;
  font-size: .95rem;
  transition: background .15s;
}}
.site-nav a:hover,
.site-nav a[aria-current="page"] {{
  background: rgba(0,0,0,.2);
}}
.header-cta {{
  display: inline-flex;
  min-height: 44px;
  align-items: center;
  align-self: center;
  margin: .3rem max(.75rem, calc((100vw - 1140px) / 2));
  margin-left: .5rem;
  padding: .55rem 1rem;
  border: 2px solid #fff;
  border-radius: var(--radius);
  background: var(--text-blue);
  color: #fff;
  font-weight: 800;
  line-height: 1.2;
  text-decoration: none;
  white-space: nowrap;
}}
.header-cta:hover {{ filter: brightness(1.08); }}
.mobile-nav-toggle {{
  display: none;
  min-width: 44px;
  min-height: 44px;
  align-items: center;
  justify-content: center;
  border: 2px solid #fff;
  border-radius: .5rem;
  background: transparent;
  color: #fff;
  cursor: pointer;
}}
.mobile-nav-toggle__icon,
.mobile-nav-toggle__icon span {{ display: block; }}
.mobile-nav-toggle__icon {{ width: 1.5rem; }}
.mobile-nav-toggle__icon span {{ height: 2px; margin: .28rem 0; background: currentColor; }}
.site-header.is-condensed + .nav-bar .site-nav a {{ padding-top: .5rem; padding-bottom: .5rem; }}
main [id] {{ scroll-margin-top: 9rem; }}

/* ── Layout ── */
.container {{
  max-width: 1140px; margin: 0 auto; padding: 0 1.25rem;
}}
.section {{
  padding: 3.5rem 1.25rem;
  max-width: 1140px; margin: 0 auto;
}}
.section-alt {{
  background: var(--gray-light);
}}
.mt-05 {{ margin-top: .5rem; }}
.mt-15 {{ margin-top: 1.5rem; }}
.mt-2 {{ margin-top: 2rem; }}
.mt-25 {{ margin-top: 2.5rem; }}
.mt-3 {{ margin-top: 3rem; }}
.mb-1 {{ margin-bottom: 1rem; }}
.text-center {{ text-align: center; }}
.contact-link {{ color: var(--text-blue); }}
.contact-link-strong {{ color: var(--text-blue); font-weight: 700; }}

/* ── Hero ── */
.hero {{
  background: linear-gradient(135deg, var(--nav-a) 0%, var(--nav-b) 100%);
  color: #fff;
  padding: 4rem 1.25rem;
}}
.hero-inner {{
  max-width: 1140px;
  margin: 0 auto;
  display: grid;
  grid-template-columns: minmax(0, 1.05fr) minmax(280px, .95fr);
  gap: 2.5rem;
  align-items: center;
}}
.hero h1 {{
  font-size: clamp(1.8rem, 5vw, 3rem);
  margin-bottom: 1rem;
  line-height: 1.2;
}}
.hero p {{
  font-size: clamp(1rem, 2.5vw, 1.25rem);
  max-width: 640px; margin: 0 0 2rem;
  opacity: .92;
}}
.hero-media {{ margin: 0; }}
.hero-media img {{
  width: 100%;
  aspect-ratio: 4 / 3;
  object-fit: cover;
  border-radius: calc(var(--radius) * 1.5);
  box-shadow: 0 20px 45px rgba(0,0,0,.3);
}}
.btn {{
  display: inline-block;
  padding: .8rem 1.8rem;
  border-radius: var(--radius);
  font-weight: 700;
  text-decoration: none;
  font-size: 1rem;
  transition: filter .15s, transform .1s;
}}
.btn:hover {{ filter: brightness(1.1); transform: translateY(-1px); }}
.btn-primary {{
  background: var(--text-blue); color: #fff;
}}
.btn-outline {{
  background: transparent; color: #fff;
  border: 2px solid rgba(255,255,255,.8);
  margin-left: .5rem;
}}
.btn-accent {{
  background: var(--accent); color: #fff;
}}

/* ── Rating badge ── */
.rating-badge {{
  display: inline-flex; align-items: center; gap: .4rem;
  background: rgba(255,255,255,.15); border-radius: 2rem;
  padding: .3rem .9rem; margin-bottom: 1.5rem;
  font-size: .9rem;
}}
.stars {{ color: #FFCC00; letter-spacing: 1px; }}

/* ── Services grid ── */
.services-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 1.25rem;
  margin-top: 1.5rem;
}}
.service-card {{
  background: #fff;
  border: 1px solid #dde3ea;
  border-radius: var(--radius);
  padding: 1.25rem 1.5rem;
  border-left: 4px solid var(--nav-b);
}}
.service-card p {{ color: #444; }}

/* ── Why Tep's ── */
.why-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 1.5rem;
  margin-top: 1.5rem;
}}
.why-card {{
  text-align: center;
  padding: 1.5rem 1rem;
  background: #fff;
  border-radius: var(--radius);
  box-shadow: 0 2px 8px rgba(0,0,0,.07);
}}
.why-icon {{
  font-size: 2.5rem; margin-bottom: .75rem;
}}
.why-card h3 {{ color: var(--accent); margin-bottom: .4rem; }}

/* ── Testimonials ── */
.testimonials-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
  margin-top: 1.5rem;
}}
.testimonial {{
  background: #fff;
  border-radius: var(--radius);
  padding: 1.5rem;
  box-shadow: 0 2px 8px rgba(0,0,0,.06);
  border-top: 4px solid var(--nav-b);
}}
.testimonial blockquote {{
  font-style: italic;
  color: #444;
  margin-bottom: .75rem;
}}
.testimonial .reviewer {{
  font-weight: 700;
  color: var(--accent);
  font-size: .9rem;
}}
.testimonial .t-stars {{ color: #FFCC00; font-size: .9rem; margin-bottom: .5rem; }}

/* ── Section headings ── */
.section-heading {{
  font-size: clamp(1.4rem, 3vw, 2rem);
  color: var(--accent);
  margin-bottom: .5rem;
}}
.section-subhead {{
  color: #555;
  margin-bottom: 1.5rem;
  font-size: 1rem;
}}
.rule {{
  width: 60px; height: 4px;
  background: linear-gradient(to right, var(--nav-a), var(--nav-b));
  border-radius: 2px;
  margin: .5rem 0 1.5rem;
}}

/* ── Contact ── */
.contact-grid {{
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1.5rem;
  margin-top: 1.5rem;
  min-width: 0;
}}
.contact-card {{
  background: var(--accent);
  color: #fff;
  border-radius: var(--radius);
  padding: 1.5rem;
  min-width: 0;
  overflow-wrap: anywhere;
}}
.contact-card h3 {{ margin-bottom: .6rem; font-size: 1rem; letter-spacing: .5px; text-transform: uppercase; }}
.contact-card a {{
  color: #fff;
  text-decoration: none;
  font-weight: 700;
}}
.contact-card a:hover {{ text-decoration: underline; }}
.contact-card p {{ font-size: .97rem; line-height: 1.6; }}
.contact-card address {{ font-style: normal; }}
.contact-actions {{ display: flex; flex-wrap: wrap; gap: .75rem; margin-top: 2rem; padding-top: 1.5rem; border-top: 1px solid #cbd7df; }}
.estimate-panel {{
  margin-top: 1.5rem;
  padding: clamp(1.25rem, 3vw, 2rem);
  border: 1px solid #cbd7df;
  border-left: 5px solid var(--nav-b);
  border-radius: var(--radius);
  background: #fff;
  box-shadow: 0 8px 24px rgba(0,0,0,.07);
}}
.estimate-panel h3 {{ color: var(--accent); margin-bottom: .35rem; }}
.inquiry-form {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  margin-top: 1.25rem;
}}
.form-field {{ display: grid; gap: .35rem; }}
.form-field-full {{ grid-column: 1 / -1; }}
.form-field label {{ color: var(--accent); font-weight: 700; }}
.form-field input,
.form-field select,
.form-field textarea {{
  width: 100%;
  padding: .78rem;
  border: 1px solid #9eb5c4;
  border-radius: var(--radius);
  background: #fff;
  color: #222;
  font: inherit;
}}
.form-field textarea {{ min-height: 140px; resize: vertical; }}
.form-field input:focus,
.form-field select:focus,
.form-field textarea:focus {{ outline: 3px solid rgba(24,185,219,.24); border-color: var(--nav-b); }}
.form-note {{ grid-column: 1 / -1; color: #555; font-size: .9rem; }}
.inquiry-form .btn {{ justify-self: start; border: 0; cursor: pointer; }}

/* ── Gallery ── */
.gallery-grid {{
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.25rem;
  margin-top: 1.5rem;
}}
.gallery-grid figure {{
  margin: 0;
  border-radius: var(--radius);
  overflow: hidden;
  box-shadow: 0 2px 10px rgba(0,0,0,.1);
}}
.gallery-grid img {{
  width: 100%; height: 225px;
  object-fit: cover; display: block;
}}
.gallery-grid figcaption {{
  padding: .6rem 1rem;
  background: var(--gray-light);
  font-size: .85rem;
  color: #555;
}}

/* ── Specials ── */
.special-card {{
  background: linear-gradient(135deg, var(--nav-a), var(--nav-b));
  color: #fff;
  border-radius: var(--radius);
  padding: 2.5rem;
  text-align: center;
  margin-top: 1.5rem;
}}
.special-card h2 {{
  font-size: clamp(1.4rem, 3vw, 1.8rem);
  margin-bottom: .75rem;
}}
.special-card p {{
  font-size: 1.05rem;
  max-width: 580px;
  margin: 0 auto 1.5rem;
  opacity: .95;
}}

/* ── Page-level content ── */
.page-hero {{
  background: linear-gradient(135deg, var(--nav-a) 0%, var(--nav-b) 100%);
  color: #fff;
  padding: 3rem 1.25rem;
  text-align: center;
}}
.page-hero h1 {{
  font-size: clamp(1.6rem, 4vw, 2.4rem);
  line-height: 1.2;
}}
.page-hero p {{
  margin-top: .75rem;
  font-size: 1.05rem;
  opacity: .9;
  max-width: 600px;
  margin-left: auto; margin-right: auto;
}}
.policy-copy {{ max-width: 820px; }}
.policy-copy h2 {{ color: var(--accent); margin: 2rem 0 .5rem; }}
.policy-copy p {{ margin-bottom: 1rem; }}
.policy-copy ul {{ margin: 0 0 1rem 1.4rem; }}

/* ── Repair / list content ── */
.content-list {{
  list-style: none;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 1rem;
  margin-top: 1.5rem;
}}
.content-list li {{
  padding: .9rem 1.1rem .9rem 2.2rem;
  border-radius: var(--radius);
  background: #fff;
  border: 1px solid #dde3ea;
  border-left: 4px solid var(--nav-b);
  position: relative;
  color: #333;
}}
.content-list li::before {{
  content: "✓";
  position: absolute; left: .7rem;
  color: var(--nav-b);
  font-weight: 700;
}}

/* ── Casual-tier wave and progressive reveal ── */
.hero-divider {{
  height: 36px; overflow: hidden; line-height: 0;
  background: linear-gradient(135deg, var(--nav-a), var(--nav-b));
}}
.hero-divider svg {{ display: block; width: 100%; height: 100%; }}
.hero-divider path {{ fill: var(--bg); }}
.reveal {{ opacity: 1; transform: none; }}
.reveal.reveal-pending {{
  opacity: 0; transform: translateY(14px);
  transition: opacity .42s ease, transform .42s ease;
}}
.reveal.is-visible {{ opacity: 1; transform: none; }}
@media (prefers-reduced-motion: reduce) {{
  html {{ scroll-behavior: auto; }}
  .site-header, .logo-concept-img, .reveal.reveal-pending {{ transition: none; }}
  .reveal.reveal-pending {{ opacity: 1; transform: none; }}
}}

/* ── Footer ── */
.site-footer {{
  background: var(--footer);
  color: #ccc;
  padding: 2rem 1.25rem;
  text-align: center;
  font-size: .88rem;
  margin-top: 3rem;
}}
.site-footer a {{ color: #adc8e8; }}
.site-footer .footer-inner {{
  max-width: 1140px; margin: 0 auto;
  display: flex; flex-wrap: wrap; gap: 1rem;
  justify-content: center; align-items: flex-start;
}}
.footer-col {{ flex: 1 1 200px; text-align: left; }}
.footer-col h4 {{ color: #fff; margin-bottom: .5rem; font-size: .9rem; }}
.footer-col p, .footer-col a {{ color: #bbb; line-height: 1.8; display: block; }}
.footer-col a:hover {{ color: #fff; }}
.footer-bottom {{
  margin-top: 1.5rem;
  padding-top: 1rem;
  border-top: 1px solid #444;
  font-size: .8rem;
  color: #888;
}}

/* ── Responsive ── */
@media (max-width: 900px) {{
  .site-header {{ flex-direction: column; align-items: flex-start; padding-right: 1.5rem; }}
  .header-contact {{ position: static; text-align: left; width: 100%; overflow-wrap: anywhere; }}
}}
@media (max-width: 800px) {{
  .contact-grid {{ grid-template-columns: minmax(0, 1fr); }}
  .hero-inner {{ grid-template-columns: 1fr; }}
  .hero-media {{ max-width: 620px; width: 100%; }}
}}
@media (max-width: 768px) {{
  .nav-bar {{
    min-height: 52px;
    flex-wrap: wrap;
    justify-content: flex-end;
    gap: .5rem;
    padding: .25rem .75rem;
  }}
  /* Without JavaScript, the complete primary navigation remains visible. */
  .site-nav {{ flex: 1 1 100%; order: 3; }}
  .site-nav ul {{ justify-content: center; }}
  .site-nav a {{ min-height: 44px; display: flex; align-items: center; }}
  .header-cta {{ order: 2; margin: 0; }}
  /* Collapse only after JavaScript proves the toggle is operable. */
  .mobile-nav-enhanced .mobile-nav-toggle {{ display: inline-flex; order: 1; }}
  .mobile-nav-enhanced .site-nav {{
    position: absolute;
    inset-inline: 0;
    top: 100%;
    z-index: 1000;
    display: none;
    padding: .5rem .75rem .75rem;
    background: var(--nav-b);
    border-block-start: 1px solid rgba(255,255,255,.35);
    box-shadow: 0 .75rem 1.5rem rgba(0,0,0,.18);
  }}
  .mobile-nav-enhanced .site-nav[data-mobile-open="true"] {{ display: block; }}
  .mobile-nav-enhanced .site-nav ul {{ flex-direction: column; align-items: stretch; }}
  .mobile-nav-enhanced .site-nav a {{ min-height: 44px; display: flex; align-items: center; }}
  .mobile-nav-enhanced .header-cta {{ display: inline-flex; }}
}}
@media (max-width: 640px) {{
  .wordmark {{ align-items: flex-start; flex-direction: column; max-width: 100%; }}
  .logo-concept-img {{ width: min(250px, 100%); }}
  .inquiry-form {{ grid-template-columns: 1fr; }}
  .form-field-full {{ grid-column: auto; }}
  .site-nav a {{ padding: .6rem .8rem; font-size: .88rem; }}
  .btn-outline {{ margin-left: 0; margin-top: .5rem; }}
  main [id] {{ scroll-margin-top: 12.5rem; }}
}}
"""

JS = r"""(() => {
  const header = document.querySelector('[data-sticky-header]');
  if (header) {
    const syncHeader = () => header.classList.toggle('is-condensed', window.scrollY > 48);
    syncHeader();
    window.addEventListener('scroll', syncHeader, { passive: true });
  }

  document.querySelectorAll('.mobile-nav-toggle[aria-controls]').forEach((toggle) => {
    const panel = document.getElementById(toggle.getAttribute('aria-controls'));
    if (!panel) return;

    const mobileQuery = window.matchMedia('(max-width: 768px)');
    const closeMenu = ({ restoreFocus = false } = {}) => {
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', 'Open navigation menu');
      panel.dataset.mobileOpen = 'false';
      if (restoreFocus) toggle.focus();
    };

    document.documentElement.classList.add('mobile-nav-enhanced');
    closeMenu();

    toggle.addEventListener('click', () => {
      const opening = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(opening));
      toggle.setAttribute('aria-label', opening ? 'Close navigation menu' : 'Open navigation menu');
      panel.dataset.mobileOpen = String(opening);
    });

    panel.addEventListener('click', (event) => {
      if (event.target.closest('a') && mobileQuery.matches) closeMenu();
    });

    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
        closeMenu({ restoreFocus: true });
      }
    });

    document.addEventListener('click', (event) => {
      if (mobileQuery.matches && toggle.getAttribute('aria-expanded') === 'true' &&
          !panel.contains(event.target) && !toggle.contains(event.target)) closeMenu();
    });

    mobileQuery.addEventListener?.('change', () => closeMenu());
  });

  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reducedMotion || !('IntersectionObserver' in window)) return;

  const targets = [...document.querySelectorAll('main > section:not(.hero), main > .section')];
  const pending = new Set(targets);
  targets.forEach((target) => target.classList.add('reveal', 'reveal-pending'));

  const reveal = (target) => {
    if (!pending.delete(target)) return;
    target.classList.remove('reveal-pending');
    target.classList.add('is-visible');
    observer.unobserve(target);
    if (!pending.size) {
      window.removeEventListener('scroll', revealPassed);
      window.removeEventListener('hashchange', revealPassed);
    }
  };
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) reveal(entry.target);
    });
  }, { threshold: 0.08, rootMargin: '0px 0px -24px' });
  const revealPassed = () => pending.forEach((target) => {
    if (target.getBoundingClientRect().top < window.innerHeight * 0.92) reveal(target);
  });

  targets.forEach((target) => observer.observe(target));
  revealPassed();
  window.addEventListener('scroll', revealPassed, { passive: true });
  window.addEventListener('hashchange', revealPassed);
})();
"""

WAVE_DIVIDER = """<div class="hero-divider hero-divider--wave" aria-hidden="true">
  <svg viewBox="0 0 1440 72" preserveAspectRatio="none" focusable="false">
    <path d="M0,24 C240,72 480,0 720,30 C960,60 1200,6 1440,36 L1440,72 L0,72 Z"></path>
  </svg>
</div>"""


# ── Helpers ───────────────────────────────────────────────────────────────────

def nav_html(current_file: str) -> str:
    is_home = (current_file == "index.html")
    items = []
    for page in PAGES:
        if not page.get("main_nav", True):
            continue
        label = page["label"]
        f = page["file"]
        if f == "index.html":
            href = "#top" if is_home else "index.html#top"
        else:
            href = f
        aria = ' aria-current="page"' if f == current_file else ""
        items.append(f'<li><a href="{href}"{aria}>{label}</a></li>')
    estimate_href = "#contact" if is_home else "index.html#contact"
    return f'''<div class="nav-bar">
  <button class="mobile-nav-toggle" type="button" aria-expanded="false" aria-controls="primary-navigation" aria-label="Open navigation menu">
    <span class="mobile-nav-toggle__icon" aria-hidden="true"><span></span><span></span><span></span></span>
  </button>
  <nav class="site-nav" id="primary-navigation" aria-label="Main navigation"><ul>{''.join(items)}</ul></nav>
  <a class="header-cta" href="{estimate_href}">Get a Free Estimate</a>
</div>'''


def head_html(page: dict) -> str:
    title = page["title"]
    desc  = page["description"]
    canon = page["canonical"]
    og_img = page["og_image"]
    return f"""<!DOCTYPE html>
<html lang="en" data-presentation-tier="{PRESENTATION_TIER}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canon}">
  <link rel="icon" href="assets/favicon.ico" type="image/x-icon">
  <!-- Open Graph -->
  <meta property="og:type"        content="website">
  <meta property="og:url"         content="{canon}">
  <meta property="og:title"       content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image"       content="{og_img}">
  <meta property="og:site_name"   content="{BUSINESS}">
  <!-- Twitter Card -->
  <meta name="twitter:card"        content="summary_large_image">
  <meta name="twitter:title"       content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image"       content="{og_img}">
  <link rel="stylesheet" href="assets/css/shared.css">
</head>"""


def site_header_html(current_file: str) -> str:
    return f"""<div class="sticky-shell">
<header class="site-header" data-sticky-header>
  <a href="{'#top' if current_file == 'index.html' else 'index.html#top'}" class="wordmark" aria-label="{BUSINESS} — new logo concept by Website Rescue — Home">
    <img class="logo-concept-img" src="assets/logo-concept.svg" alt="Tep's Pool Services — new logo concept by Website Rescue" width="420" height="128" data-asset-lineage="new-design-concept">
    <span class="logo-concept-meta">
      <span class="logo-concept-label">New logo concept by Website Rescue</span>
      <span class="logo-concept-location">Fort Lauderdale, FL &mdash; Licensed &amp; Insured</span>
    </span>
  </a>
  <div class="header-contact">
    <a href="tel:{PHONE_HREF}">{PHONE}</a><br>
    <small>{HOURS}</small>
  </div>
</header>
{nav_html(current_file)}
</div>"""


def element_end(content: str, start: int, tag: str) -> int:
    """Return the index after a balanced HTML element's closing tag."""
    if start < 0:
        raise ValueError(f"page is missing its {tag} hero")
    cursor = start
    depth = 0
    opener = f"<{tag}"
    closer = f"</{tag}>"
    while True:
        next_open = content.find(opener, cursor)
        next_close = content.find(closer, cursor)
        if next_close < 0:
            raise ValueError(f"page has an unclosed {tag} hero")
        if 0 <= next_open < next_close:
            depth += 1
            cursor = content.find(">", next_open) + 1
            continue
        depth -= 1
        cursor = next_close + len(closer)
        if depth == 0:
            return cursor


def add_casual_wave(content: str) -> str:
    """Place one casual-tier SVG wave immediately after the first hero."""
    hero_start = content.find('<section class="hero">')
    tag = "section"
    if hero_start < 0:
        hero_start = content.find('<div class="page-hero">')
        tag = "div"
    insert_at = element_end(content, hero_start, tag)
    return content[:insert_at] + "\n" + WAVE_DIVIDER + content[insert_at:]


def concept_banner_html() -> str:
    domain = ORIGINAL_SITE_URL.removeprefix("https://").removeprefix("http://").rstrip("/")
    return f'''<div class="concept-banner">📋 This is a free concept redesign — {BUSINESS}' actual site is at <a href="{ORIGINAL_SITE_URL}" target="_blank" rel="noopener">{domain}</a></div>'''


def footer_html() -> str:
    return f"""<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-col">
      <h4>Tep's Pool Services</h4>
      <p>{ADDRESS}</p>
      <a href="tel:{PHONE_HREF}">{PHONE}</a>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="mailto:{BILL_EMAIL}">{BILL_EMAIL}</a>
    </div>
    <div class="footer-col">
      <h4>Services</h4>
      <a href="weekly.html">Weekly Pool Cleaning</a>
      <a href="remodeling.html">Pool Remodeling</a>
      <a href="repair.html">Pool Repair</a>
      <a href="specials.html">Referral Special</a>
    </div>
    <div class="footer-col">
      <h4>Info</h4>
      <p>License: {LICENSE}</p>
      <p>Rating: {RATING} &#9733; ({REVIEW_CNT}+ reviews)</p>
      <a href="about.html">About Us</a>
      <a href="gallery.html">Gallery</a>
      <a href="contact.html">Contact</a>
    </div>
    <div class="footer-col">
      <h4>Policies</h4>
      <a href="privacy-policy.html">Privacy Policy</a>
      <a href="terms-of-service.html">Terms of Service</a>
    </div>
  </div>
  <div class="footer-bottom">
    Tep's Pool Services Inc. &nbsp;&bull;&nbsp; License {LICENSE}
  </div>
</footer>
<script src="assets/js/shared.js" defer></script>"""


def jsonld_local_business() -> str:
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": BUSINESS,
        "telephone": PHONE,
        "email": EMAIL,
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Fort Lauderdale",
            "addressRegion": "FL",
            "postalCode": "33316",
            "addressCountry": "US"
        },
        "url": BASE_URL,
        "aggregateRating": {
            "@type": "AggregateRating",
            "ratingValue": str(RATING),
            "reviewCount": str(REVIEW_CNT),
            "bestRating": "5"
        },
        "openingHours": "Mo-Su 00:00-23:59",
        "priceRange": "$$",
        "image": f"{BASE_URL}/assets/gallery_hero_1.jpg"
    }, indent=2)


def stars(n: int) -> str:
    return "★" * n + "☆" * (5 - n)


# ── Page builders ─────────────────────────────────────────────────────────────

def build_index() -> str:
    page = next(p for p in PAGES if p["file"] == "index.html")

    # Build named testimonials only (skip anonymous ones)
    named_tests = [t for t in TESTIMONIALS if not t["reviewer"].startswith("(GBP snippet")]
    testimonial_cards = ""
    for t in named_tests:
        testimonial_cards += f"""
        <article class="testimonial">
          <p class="t-stars">{stars(t['rating'])}</p>
          <blockquote>&ldquo;{t['text']}&rdquo;</blockquote>
          <p class="reviewer">&mdash; {t['reviewer']}</p>
        </article>"""

    service_cards = ""
    # Show first 9 services (key ones)
    key_services = SERVICES[:9]
    for svc in key_services:
        service_cards += f'<div class="service-card"><p>{svc}</p></div>'

    return f"""{head_html(page)}
<body id="top">
  {concept_banner_html()}
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {site_header_html("index.html")}

  <main id="main-content">
    <!-- Hero -->
    <section class="hero">
      <div class="hero-inner">
        <div class="hero-copy">
          <div class="rating-badge">
            <span class="stars">{stars(5)}</span>
            <span>{RATING} rating &bull; {REVIEW_CNT}+ Google reviews</span>
          </div>
          <h1>Fort Lauderdale&rsquo;s Trusted Pool Service Experts</h1>
          <p>Professional weekly cleaning, full remodeling, and expert repairs &mdash;
             serving South Florida since 1989.</p>
          <a href="#services" class="btn btn-primary">Our Services</a>
          <a href="#contact" class="btn btn-outline">Get a Free Estimate</a>
        </div>
        <figure class="hero-media">
          <img src="assets/gallery_hero_3.jpg"
               alt="Completed pool project shown in Tep's Pool Services gallery"
               width="500" height="375">
        </figure>
      </div>
    </section>

    <!-- Services -->
    <section id="services">
      <div class="section">
        <h2 class="section-heading">What We Do</h2>
        <div class="rule"></div>
        <p class="section-subhead">
          From routine weekly maintenance to full pool transformations &mdash;
          Tep&rsquo;s Pool Services covers everything your pool needs.
        </p>
        <div class="services-grid">
          {service_cards}
        </div>
        <p class="mt-15">
          <a href="weekly.html" class="btn btn-accent">Weekly Cleaning Details</a>
          &nbsp;
          <a href="repair.html" class="btn btn-accent mt-05">Repair Services</a>
        </p>
      </div>
    </section>

    <!-- Why Tep's -->
    <section id="why-teps" class="section-alt">
      <div class="section">
        <h2 class="section-heading">Why Choose Tep&rsquo;s?</h2>
        <div class="rule"></div>
        <div class="why-grid">
          <div class="why-card">
            <div class="why-icon">⭐</div>
            <h3>4.9-Star Rated</h3>
            <p>{RATING} stars across {REVIEW_CNT}+ verified Google reviews.</p>
          </div>
          <div class="why-card">
            <div class="why-icon">📅</div>
            <h3>Serving South Florida Since 1989</h3>
            <p>Consistent service with the same trusted technicians.</p>
          </div>
          <div class="why-card">
            <div class="why-icon">🏅</div>
            <h3>Licensed &amp; Insured</h3>
            <p>State Contractor License {LICENSE} &mdash; your protection and peace of mind.</p>
          </div>
          <div class="why-card">
            <div class="why-icon">📞</div>
            <h3>Always Available</h3>
            <p>{HOURS} &mdash; reach us whenever you need help.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Testimonials -->
    <section>
      <div class="section">
        <h2 class="section-heading">What Our Customers Say</h2>
        <div class="rule"></div>
        <div class="testimonials-grid">
          {testimonial_cards}
        </div>
      </div>
    </section>

    <!-- Contact -->
    <section id="contact" class="section-alt">
      <div class="section">
        <h2 class="section-heading">Get a Free Estimate</h2>
        <div class="rule"></div>
        <p class="section-subhead">Tell Tep&rsquo;s what your pool needs. Free no-obligation estimates. {HOURS}.</p>
        <div class="estimate-panel">
          <h3>Request Pool Service</h3>
          <p>Send a cleaning, repair, or remodeling inquiry to Tep&rsquo;s published general email.</p>
          <form class="inquiry-form" action="mailto:{EMAIL}?subject=Free%20Estimate%20Request%20from%20Website%20Preview" method="post" enctype="text/plain">
            <div class="form-field">
              <label for="estimate-name">Name</label>
              <input id="estimate-name" name="Name" type="text" autocomplete="name" maxlength="120" required>
            </div>
            <div class="form-field">
              <label for="estimate-phone">Phone</label>
              <input id="estimate-phone" name="Phone" type="tel" autocomplete="tel" maxlength="40" required>
            </div>
            <div class="form-field form-field-full">
              <label for="estimate-email">Email</label>
              <input id="estimate-email" name="Email" type="email" autocomplete="email" maxlength="254" required>
            </div>
            <div class="form-field form-field-full">
              <label for="estimate-service">Service Needed</label>
              <select id="estimate-service" name="Service Needed" required>
                <option value="">Choose a service</option>
                <option>Weekly Pool Cleaning</option>
                <option>Pool Repair</option>
                <option>Pool Remodeling or Resurfacing</option>
                <option>Other Pool Service</option>
              </select>
            </div>
            <div class="form-field form-field-full">
              <label for="estimate-message">How can Tep&rsquo;s help?</label>
              <textarea id="estimate-message" name="Message" maxlength="4000" required></textarea>
            </div>
            <p class="form-note">Submitting opens your email app with this request addressed to Tep&rsquo;s published general email. This preview does not store your information.</p>
            <button class="btn btn-primary" type="submit">Email My Estimate Request</button>
          </form>
        </div>
        <div class="contact-grid">
          <div class="contact-card">
            <h3>Phone</h3>
            <p><a href="tel:{PHONE_HREF}">{PHONE}</a></p>
          </div>
          <div class="contact-card">
            <h3>General Email</h3>
            <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
          </div>
          <div class="contact-card">
            <h3>Billing Email</h3>
            <p><a href="mailto:{BILL_EMAIL}">{BILL_EMAIL}</a></p>
          </div>
          <div class="contact-card">
            <h3>Location</h3>
            <p>{ADDRESS}</p>
          </div>
        </div>
      </div>
    </section>
  </main>

  {footer_html()}
  <script type="application/ld+json">
  {jsonld_local_business()}
  </script>
</body>
</html>"""


def build_about() -> str:
    page = next(p for p in PAGES if p["file"] == "about.html")
    return f"""{head_html(page)}
<body id="top">
  {concept_banner_html()}
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {site_header_html("about.html")}

  <main id="main-content">
    <div class="page-hero">
      <h1>About Tep&rsquo;s Pool Services</h1>
      <p>Founded by Tep in 1989 and serving the Fort Lauderdale area.</p>
    </div>

    <div class="section">
      <h2 class="section-heading">Our Story</h2>
      <div class="rule"></div>
      <p class="mb-1">
        Tep became a licensed pool contractor and started Tep&rsquo;s Pool Services in 1989
        with one customer. Referrals helped the company grow as Broward County grew.
      </p>
      <p class="mb-1">
        The source site says the company is licensed and insured and that customers receive
        service from the same person on the same day. Its Florida contractor license is
        <strong>{LICENSE}</strong>.
      </p>
      <p>
        From routine weekly maintenance to full pool remodeling projects, our team brings expertise,
        reliability, and a 4.9-star reputation to every job.
      </p>

      <div class="mt-25">
        <h2 class="section-heading">Our Credentials</h2>
        <div class="rule"></div>
        <div class="contact-grid">
          <div class="contact-card">
            <h3>License</h3>
            <p>State Contractor License<br><strong>{LICENSE}</strong></p>
          </div>
          <div class="contact-card">
            <h3>Rating</h3>
            <p>{RATING} ★ on Google<br>{REVIEW_CNT}+ verified reviews</p>
          </div>
          <div class="contact-card">
            <h3>Category</h3>
            <p>Pool Cleaning Service<br>Fort Lauderdale, FL</p>
          </div>
          <div class="contact-card">
            <h3>Hours</h3>
            <p>{HOURS}</p>
          </div>
        </div>
      </div>

      <div class="mt-25 text-center">
        <a href="contact.html" class="btn btn-primary">Contact Us</a>
        &nbsp;
        <a href="index.html#services" class="btn btn-accent">View Services</a>
      </div>
    </div>
  </main>

  {footer_html()}
</body>
</html>"""


def build_contact() -> str:
    page = next(p for p in PAGES if p["file"] == "contact.html")
    return f"""{head_html(page)}
<body id="top">
  {concept_banner_html()}
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {site_header_html("contact.html")}

  <main id="main-content">
    <div class="page-hero">
      <h1>Contact Tep&rsquo;s Pool Services</h1>
      <p>Reach Tep&rsquo;s directly for pool service, repairs, remodeling, or billing questions.</p>
    </div>

    <div class="section">
      <h2 class="section-heading">Contact Information</h2>
      <div class="rule"></div>
      <div class="contact-grid">
        <div class="contact-card">
          <h3>Phone</h3>
          <p><a href="tel:{PHONE_HREF}">{PHONE}</a></p>
        </div>
        <div class="contact-card">
          <h3>General Email</h3>
          <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
        <div class="contact-card">
          <h3>Billing Email</h3>
          <p><a href="mailto:{BILL_EMAIL}">{BILL_EMAIL}</a></p>
        </div>
        <div class="contact-card">
          <h3>Location</h3>
          <address>{ADDRESS}</address>
        </div>
        <div class="contact-card">
          <h3>Hours</h3>
          <p>{HOURS}</p>
        </div>
        <div class="contact-card">
          <h3>Service Area</h3>
          <p>{SERVICE_AREA}</p>
        </div>
      </div>
      <div class="contact-actions">
        <a href="index.html#contact" class="btn btn-primary">Get a Free Estimate</a>
        <a href="tel:{PHONE_HREF}" class="btn btn-accent">Call Tep&rsquo;s</a>
      </div>
    </div>
  </main>

  {footer_html()}
</body>
</html>"""


def build_weekly() -> str:
    page = next(p for p in PAGES if p["file"] == "weekly.html")
    return f"""{head_html(page)}
<body id="top">
  {concept_banner_html()}
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {site_header_html("weekly.html")}

  <main id="main-content">
    <div class="page-hero">
      <h1>Weekly Pool Cleaning</h1>
      <p>Our comprehensive 20-point service program keeps your pool sparkling all year long.</p>
    </div>

    <div class="section">
      <h2 class="section-heading">The 20-Point Service Program</h2>
      <div class="rule"></div>
      <p class="section-subhead">
        Every weekly visit from Tep&rsquo;s Pool Services is a thorough, professional inspection
        and cleaning &mdash; not just a quick skim. Our 20-point program ensures your pool is
        safe, balanced, and beautiful week after week.
      </p>

      <ul class="content-list">
        <li>Test and balance water chemistry</li>
        <li>Adjust pH and alkalinity levels</li>
        <li>Shock treatment as needed</li>
        <li>Add algaecide and clarifier as needed</li>
        <li>Skim surface debris</li>
        <li>Brush walls and steps</li>
        <li>Vacuum pool floor</li>
        <li>Empty skimmer baskets</li>
        <li>Empty pump basket</li>
        <li>Inspect pump for proper operation</li>
        <li>Inspect filter pressure</li>
        <li>Backwash or clean filter as needed</li>
        <li>Inspect salt system (if applicable)</li>
        <li>Inspect heater (if applicable)</li>
        <li>Inspect pool cleaner (if applicable)</li>
        <li>Inspect timer settings</li>
        <li>Inspect lighting</li>
        <li>Check automated controls (if applicable)</li>
        <li>Note any visible leak or equipment issues</li>
        <li>Leave written service report</li>
      </ul>

      <p class="mt-2">
        Consistent service from the same trusted technician means we know your equipment and
        catch problems early &mdash; before they become costly repairs.
      </p>

      <div class="mt-2 text-center">
        <a href="index.html#contact" class="btn btn-primary">Request a Free Estimate</a>
        &nbsp;
        <a href="specials.html" class="btn btn-accent">See Our Specials</a>
      </div>
    </div>
  </main>

  {footer_html()}
</body>
</html>"""


def build_remodeling() -> str:
    page = next(p for p in PAGES if p["file"] == "remodeling.html")
    return f"""{head_html(page)}
<body id="top">
  {concept_banner_html()}
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {site_header_html("remodeling.html")}

  <main id="main-content">
    <div class="page-hero">
      <h1>Pool Remodeling &amp; Resurfacing</h1>
      <p>Transform your pool with professional resurfacing, tile work, and patio decking.</p>
    </div>

    <div class="section">
      <h2 class="section-heading">Remodeling Services</h2>
      <div class="rule"></div>
      <p class="section-subhead">
        Whether your pool needs a fresh surface, new tile accents, or a completely revamped patio,
        Tep&rsquo;s Pool Services delivers quality craftsmanship using proven materials.
      </p>

      <ul class="content-list">
        <li>Pool resurfacing &mdash; Diamondbrite finish</li>
        <li>Pool resurfacing &mdash; Florida Stucco</li>
        <li>Acid wash</li>
        <li>Glass tile installation</li>
        <li>Porcelain tile installation</li>
        <li>Travertine paver installation</li>
        <li>Coral rock installation</li>
        <li>Patio decking</li>
        <li>Free no-obligation estimates</li>
      </ul>

      <div class="mt-25">
        <h2 class="section-heading">See Our Work</h2>
        <div class="rule"></div>
        <p class="section-subhead">Browse real project photos in our gallery.</p>
        <a href="gallery.html" class="btn btn-accent">View Gallery</a>
        &nbsp;
        <a href="index.html#contact" class="btn btn-primary">Request a Free Estimate</a>
      </div>
    </div>
  </main>

  {footer_html()}
</body>
</html>"""


def build_repair() -> str:
    page = next(p for p in PAGES if p["file"] == "repair.html")
    # Filter repair-related services from JSON
    repair_services = [
        "Acid wash",
        "Leak detection",
        "Pump repair and installation (variable speed pumps)",
        "Filter cleaning and installation",
        "Salt system repair and installation",
        "Pool heater repair and installation",
        "Timer repair and replacement",
        "Automated control panel installation (smartphone-compatible)",
        "Lighting repair and installation",
        "Pool cleaner repair and installation",
    ]
    items = "".join(f"<li>{s}</li>" for s in repair_services)
    return f"""{head_html(page)}
<body id="top">
  {concept_banner_html()}
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {site_header_html("repair.html")}

  <main id="main-content">
    <div class="page-hero">
      <h1>Pool Repair Services</h1>
      <p>Expert diagnosis and repair for pumps, filters, salt systems, heaters, and more.</p>
    </div>

    <div class="section">
      <h2 class="section-heading">What We Repair &amp; Install</h2>
      <div class="rule"></div>
      <p class="section-subhead">
        When something breaks &mdash; or stops working its best &mdash; Tep&rsquo;s Pool Services
        provides fast, professional diagnosis and repair. We also install upgrades like variable-speed
        pumps and smartphone-compatible automation panels.
      </p>

      <ul class="content-list">
        {items}
      </ul>

      <p class="mt-2">
        Not sure what&rsquo;s wrong? Call us at <a href="tel:{PHONE_HREF}">{PHONE}</a>.
        We&rsquo;ll diagnose the issue and give you a straight answer.
      </p>

      <div class="mt-2 text-center">
        <a href="index.html#contact" class="btn btn-primary">Request Service</a>
        &nbsp;
        <a href="weekly.html" class="btn btn-accent">Explore Weekly Cleaning</a>
      </div>
    </div>
  </main>

  {footer_html()}
</body>
</html>"""


def build_specials() -> str:
    page = next(p for p in PAGES if p["file"] == "specials.html")
    return f"""{head_html(page)}
<body id="top">
  {concept_banner_html()}
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {site_header_html("specials.html")}

  <main id="main-content">
    <div class="page-hero">
      <h1>Specials &amp; Offers</h1>
      <p>Referral rewards and free estimates for new and existing customers.</p>
    </div>

    <div class="section">
      <h2 class="section-heading">Tep&rsquo;s Special &mdash; Referral Offer</h2>
      <div class="rule"></div>

      <div class="special-card">
        <h2>Refer a Friend, Get One Month Free</h2>
        <p>
          Know someone whose pool could use professional care? Refer them to Tep&rsquo;s Pool Services
          and receive <strong>one free month of service</strong> as our thank-you.
          There&rsquo;s no limit &mdash; every successful referral earns another free month.
        </p>
        <a href="index.html#contact" class="btn btn-outline">Contact Us to Learn More</a>
      </div>

      <div class="mt-3">
        <h2 class="section-heading">Free No-Obligation Estimates</h2>
        <div class="rule"></div>
        <p class="mb-1">
          Whether you&rsquo;re interested in weekly pool cleaning, remodeling, or a repair,
          Tep&rsquo;s Pool Services provides free estimates with no pressure and no obligation.
        </p>
        <p>
          Call us at <a href="tel:{PHONE_HREF}" class="contact-link-strong">{PHONE}</a>
          or email <a href="mailto:{EMAIL}" class="contact-link">{EMAIL}</a>.
        </p>
      </div>
    </div>
  </main>

  {footer_html()}
</body>
</html>"""


def build_gallery() -> str:
    page = next(p for p in PAGES if p["file"] == "gallery.html")
    imgs = data["images"]
    figures = ""
    captions = [
        "Pool service project — Fort Lauderdale, FL (October 2019)",
        "Pool restoration work by Tep's Pool Services (April 2020)",
        "Completed pool project by Tep's Pool Services (May 2020)",
    ]
    for i, img in enumerate(imgs):
        fname = Path(img["local_path"]).name
        cap = captions[i] if i < len(captions) else f"Pool project {i+1}"
        figures += f"""
        <figure>
          <img src="assets/{fname}" alt="{cap}" width="500" height="375" loading="lazy">
          <figcaption>{cap}</figcaption>
        </figure>"""

    return f"""{head_html(page)}
<body id="top">
  {concept_banner_html()}
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {site_header_html("gallery.html")}

  <main id="main-content">
    <div class="page-hero">
      <h1>Photo Gallery</h1>
      <p>A look at our pool cleaning, remodeling, and restoration work in Fort Lauderdale.</p>
    </div>

    <div class="section">
      <h2 class="section-heading">Our Work</h2>
      <div class="rule"></div>
      <div class="gallery-grid">
        {figures}
      </div>

      <div class="mt-25 text-center">
        <a href="remodeling.html" class="btn btn-accent">Remodeling Services</a>
        &nbsp;
        <a href="index.html#contact" class="btn btn-primary">Request a Free Estimate</a>
      </div>
    </div>
  </main>

  {footer_html()}
</body>
</html>"""


def build_privacy() -> str:
    page = next(p for p in PAGES if p["file"] == "privacy-policy.html")
    return f"""{head_html(page)}
<body id="top">
  {concept_banner_html()}
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {site_header_html("privacy-policy.html")}

  <main id="main-content">
    <div class="page-hero">
      <h1>Privacy Policy</h1>
      <p>How this concept preview handles information.</p>
    </div>
    <div class="section policy-copy" data-content-lineage="approved-preview-policy" data-preview-hostname="teps-pool-services-preview.pages.dev">
      <h2>Concept Preview</h2>
      <p>This website is a free concept redesign, not Tep&rsquo;s Pool Services&rsquo; actual website. The banner at the top of every page links to the actual site.</p>
      <h2>Estimate Requests</h2>
      <p>The Get a Free Estimate form opens your email application and addresses your message to Tep&rsquo;s published general email. The preview does not receive, store, or process the form fields.</p>
      <h2>Calls and Email Links</h2>
      <p>Phone and email links hand the requested action to your device or email application. Any information you then send goes directly to Tep&rsquo;s Pool Services through that service.</p>
      <h2>Technical Information</h2>
      <p>The services that host and measure visits to this preview may process limited technical request information needed to deliver and understand use of the site. This static preview does not set up user accounts or accept payments.</p>
      <h2>Questions</h2>
      <p>For questions about Tep&rsquo;s pool services or information you send to the business, use the verified details on the <a href="contact.html">Contact page</a>.</p>
    </div>
  </main>
  {footer_html()}
</body>
</html>"""


def build_terms() -> str:
    page = next(p for p in PAGES if p["file"] == "terms-of-service.html")
    return f"""{head_html(page)}
<body id="top">
  {concept_banner_html()}
  <a class="skip-link" href="#main-content">Skip to main content</a>
  {site_header_html("terms-of-service.html")}

  <main id="main-content">
    <div class="page-hero">
      <h1>Terms of Service</h1>
      <p>Terms for using this concept preview.</p>
    </div>
    <div class="section policy-copy" data-content-lineage="approved-preview-policy" data-preview-hostname="teps-pool-services-preview.pages.dev">
      <h2>Preview Purpose</h2>
      <p>This website is a free concept redesign provided for demonstration. It is not Tep&rsquo;s Pool Services&rsquo; actual website and does not itself provide or sell pool services.</p>
      <h2>Business Information</h2>
      <p>The preview presents contact details, services, credentials, offers, and other information sourced from Tep&rsquo;s Pool Services&rsquo; existing public materials. Contact Tep&rsquo;s directly to confirm availability, scope, pricing, scheduling, and the terms for any service.</p>
      <h2>Estimate Form</h2>
      <p>The Get a Free Estimate form is an email handoff. Submitting it opens your email application; an inquiry is not sent until you choose to send it there. Sending an inquiry does not create a service agreement.</p>
      <h2>External Services</h2>
      <p>Links that open a phone call, email application, or Tep&rsquo;s actual website are handled by services outside this static preview. Their own terms apply.</p>
      <h2>Contact</h2>
      <p>Use the <a href="contact.html">Contact page</a> to reach Tep&rsquo;s Pool Services directly.</p>
    </div>
  </main>
  {footer_html()}
</body>
</html>"""


# ── Static files ──────────────────────────────────────────────────────────────

def build_robots() -> str:
    return f"""User-agent: *
Allow: /
Sitemap: {BASE_URL}/sitemap.xml
"""


def build_sitemap() -> str:
    # /scan is excluded as per spec
    urls = []
    for page in PAGES:
        canon = page["canonical"]
        urls.append(f"  <url><loc>{canon}</loc><changefreq>monthly</changefreq><priority>0.8</priority></url>")
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{"".join(urls)}
</urlset>"""


def build_redirects() -> str:
    return "/scan / 302\n"


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    # Reset public/
    if PUBLIC.exists():
        shutil.rmtree(PUBLIC)
    PUBLIC.mkdir(parents=True)

    # Copy verified assets
    assets_dir = PUBLIC / "assets"
    assets_dir.mkdir()
    css_dir = assets_dir / "css"
    css_dir.mkdir()
    js_dir = assets_dir / "js"
    js_dir.mkdir()

    asset_files = [
        SRC_ASSETS / "favicon.ico",
        SRC_ASSETS / "gallery_hero_1.jpg",
        SRC_ASSETS / "gallery_hero_2.jpg",
        SRC_ASSETS / "gallery_hero_3.jpg",
    ]
    for src in asset_files:
        if not src.exists():
            raise FileNotFoundError(f"Required asset missing: {src}")
        shutil.copy2(src, assets_dir / src.name)
    concept_logo = REPO_ROOT / "logo-concept.svg"
    if not concept_logo.exists():
        raise FileNotFoundError(f"Required new-design-concept asset missing: {concept_logo}")
    shutil.copy2(concept_logo, assets_dir / concept_logo.name)
    print(f"  Copied {len(asset_files) + 1} assets to public/assets/")

    # Copy favicon to root (for browsers that look for /favicon.ico)
    shutil.copy2(SRC_ASSETS / "favicon.ico", PUBLIC / "favicon.ico")

    # Generated shared presentation and progressive behavior assets.
    (css_dir / "shared.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (js_dir / "shared.js").write_text(JS.strip() + "\n", encoding="utf-8")
    print("  Built public/assets/css/shared.css and public/assets/js/shared.js")

    # Build pages
    page_builders = [
        ("index.html",      build_index()),
        ("about.html",      build_about()),
        ("contact.html",    build_contact()),
        ("weekly.html",     build_weekly()),
        ("remodeling.html", build_remodeling()),
        ("repair.html",     build_repair()),
        ("specials.html",   build_specials()),
        ("gallery.html",    build_gallery()),
        ("privacy-policy.html",    build_privacy()),
        ("terms-of-service.html",      build_terms()),
    ]
    for filename, content in page_builders:
        (PUBLIC / filename).write_text(add_casual_wave(content), encoding="utf-8")
        print(f"  Built public/{filename}")

    # Static files
    (PUBLIC / "robots.txt").write_text(build_robots(), encoding="utf-8")
    (PUBLIC / "sitemap.xml").write_text(build_sitemap(), encoding="utf-8")
    (PUBLIC / "_redirects").write_text(build_redirects(), encoding="utf-8")
    print("  Built robots.txt, sitemap.xml, _redirects")

    print(f"\nBuild complete → {PUBLIC}/")
    print(f"  Pages:  {len(page_builders)}")
    print(f"  Assets: {len(asset_files) + 1} + favicon root copy + shared CSS/JS")


if __name__ == "__main__":
    main()
