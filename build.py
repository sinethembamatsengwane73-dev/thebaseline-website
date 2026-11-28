#!/usr/bin/env python3
"""Builds index.html, sitemap.xml and robots.txt from src/ and site settings below.

Usage:  python3 build.py
Edit SITE / business details here, re-run, then deploy the folder (everything except src/ and build.py).
"""
import datetime
import json
import pathlib
from urllib.parse import quote

# ---- Site settings -------------------------------------------------------
SITE = "https://www.baselineco.co.za"  # final domain, no trailing slash
PHONE_E164 = "+27662283113"  # call number
PHONE_DISPLAY = "+27 66 228 3113"
WHATSAPP_NUMBER = "27792956814"  # business WhatsApp, +27 79 295 6814
INSTAGRAM = "https://www.instagram.com/thebaselineco.za"
EMAIL = "hello@baselineco.co.za"  # forwards privately to the owner's inbox; never publish the personal address
# Optional: fill these once known, they strengthen local search results.
CITY = "Johannesburg"
PROVINCE = "Gauteng"
SOCIAL_PROFILES = [INSTAGRAM]
# --------------------------------------------------------------------------

ROOT = pathlib.Path(__file__).parent
TODAY = datetime.date.today()


def wa(service="a private residence walkthrough"):
    msg = (
        f"Hello The Baseline, I’m interested in {service}. "
        "Could we discuss my space and arrange a tailored quote?"
    )
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(msg, safe='')}"


WA_ICON = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
    '<path d="M20.5 11.7a8.5 8.5 0 0 1-12.6 7.5L3 20.5l1.3-4.8a8.5 8.5 0 1 1 16.2-4Z" '
    'stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/>'
    '<path d="M8.2 7.5c-.5 0-1 1-1 1.7 0 2.5 3.8 6.2 6.5 6.2.9 0 1.9-.7 1.9-1.3 0-.3-1.8-1.2-2-1.1l-.8.8c-1.3-.5-2.5-1.6-3.1-2.9l.6-.9c.2-.3-.7-2.5-1.1-2.5h-1Z" '
    'fill="currentColor"/></svg>'
)


def arrow(diagonal=False):
    d = "M6 18 18 6M6 6h12v12" if diagonal else "M4 12h15m-6-6 6 6-6 6"
    return (
        f'<svg width="19" height="19" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
        f'<path d="{d}" stroke="currentColor" stroke-width="1.3"/></svg>'
    )


def datum(small=False):
    cls = "datum small" if small else "datum"
    size = 'width="68" height="62"' if small else 'width="320" height="285"'
    return (
        f'<svg class="{cls}" {size} viewBox="0 0 320 285" fill="none" aria-hidden="true">'
        '<path d="M53 235V45h214v190H53Z" stroke="#bcbcaf" stroke-width=".8"/>'
        '<path d="M88 235V126a72 72 0 0 1 144 0v109" stroke="#6b7b6e" stroke-width="1.3"/>'
        '<path d="M124 235V92m72 143V92M88 177h144" stroke="#bcbcaf" stroke-width=".8"/>'
        '<path d="M40 144h240" stroke="#a89c83" stroke-width="1.3"/>'
        '<circle cx="160" cy="144" r="3.5" fill="#f6f5ef" stroke="#a89c83"/>'
        '<path d="M105 250v5h110v-5m-82 5v-3m27 3v-7m28 7v-3" stroke="#64675c" stroke-width="1"/>'
        "</svg>"
    )


SERVICES = [
    {
        "number": "01",
        "slug": "monthly-baseline",
        "name": "The Monthly Baseline",
        "tag": "REGULAR HOME CARE",
        "description": "Thoughtful ongoing cleaning and care for well-maintained homes and apartments. A fresh, ordered home, without the rush.",
        "features": [
            "HEPA vacuuming & gentle floor care",
            "Detailed kitchen & bathroom cleaning",
            "Wardrobe tidying & surface alignment",
        ],
        "detail": "A half-to-full-day visit dedicated to keeping your home beautifully maintained. Includes HEPA vacuuming, pH-neutral floor care, detailed kitchen and bathroom cleaning, wardrobe and surface alignment, and a considered botanical finish. We begin with a private walkthrough to understand your home and prepare a tailored quote.",
        "serviceType": "Regular home cleaning",
    },
    {
        "number": "02",
        "slug": "deep-sanctuary-cleanse",
        "name": "The Deep Sanctuary Cleanse",
        "tag": "DEEP CLEANING & SEASONAL RESETS",
        "description": "A dedicated, top-to-bottom deep clean for family homes and seasonal resets, with extra attention to fabrics, finishes, and hidden details.",
        "features": [
            "Mattress, sofa & rug steam extraction",
            "Pantry, fridge & window-track detailing",
            "Natural stone care & linen pressing",
        ],
        "detail": "A full day devoted to renewing your home. Includes The Monthly Baseline, with deeper care for mattresses, headboards, sofas and rugs; pantry and refrigerator cleaning; window-track and joinery detailing; brass and natural stone conditioning; and linen steam-pressing. Methods are selected for the materials in your home, with the scope agreed before we begin.",
        "serviceType": "Deep cleaning",
    },
    {
        "number": "03",
        "slug": "homecoming-suite-residency",
        "name": "Homecoming & Suite Residency",
        "tag": "ARRIVAL PREPARATION & HANDOVERS",
        "description": "Complete preparation for your return, a newly finished home, or a boutique suite. Every room ready for a considered arrival.",
        "features": [
            "Post-travel & post-renovation resets",
            "Wardrobe, linen & exterior glass care",
            "Personalised pre-arrival finishing",
        ],
        "detail": "A multi-day service for larger residences, post-renovation handovers and boutique hospitality suites. Includes detailed cleaning across the property, wardrobe and linen rotation, exterior glass detailing and personalised arrival staging. Tell us about your property, timing and preferences on WhatsApp so we can arrange a walkthrough and prepare your quote.",
        "serviceType": "Post-renovation and arrival preparation cleaning",
    },
]

STEPS = [
    ("A personal conversation", "Message us on WhatsApp with your location, the service you have in mind, and your preferred timing. No forms or packages to navigate—just a conversation about your home."),
    ("Your walkthrough & tailored quote", "A brief, discreet walkthrough helps us assess your space, finishes and preferences. You receive a personal quote and a clear scope of work before making any commitment."),
    ("Quiet, precise execution", "A small, dedicated team works methodically and without unnecessary disruption, respecting your privacy and every object in your home."),
    ("The return to baseline", "A final, thoughtful review brings every detail into alignment. Your home is left settled, restored, and ready to be lived in."),
]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def service_cards():
    out = []
    for s in SERVICES:
        feats = "\n".join(
            f'              <li><span aria-hidden="true">—</span>{esc(f)}</li>' for f in s["features"]
        )
        out.append(f"""          <article class="service-card" id="{s['slug']}">
            <div class="service-card-top" aria-hidden="true">
              <span>{s['number']}</span>
              {arrow(True)}
            </div>
            <div class="eyebrow service-tag">{esc(s['tag'])}</div>
            <h3>{esc(s['name'])}</h3>
            <p>{esc(s['description'])}</p>
            <ul>
{feats}
            </ul>
            <button class="text-link" type="button" data-open="dialog-{s['slug']}">
              Discover the details {arrow()}
            </button>
            <a class="service-whatsapp" href="{wa(s['name'])}" target="_blank" rel="noopener noreferrer">
              Request a private quote {WA_ICON}
            </a>
          </article>""")
    return "\n".join(out)


def steps():
    out = []
    for i, (title, body) in enumerate(STEPS):
        open_ = i == 0
        out.append(f"""          <div class="step{' active' if open_ else ''}">
            <h3>
              <button type="button" aria-expanded="{'true' if open_ else 'false'}" aria-controls="step-{i}">
                <span class="step-number">0{i + 1}</span>
                {esc(title)}
                <span class="plus" aria-hidden="true">{'−' if open_ else '+'}</span>
              </button>
            </h3>
            <div id="step-{i}"{'' if open_ else ' hidden'}>
              <p>{esc(body)}</p>
            </div>
          </div>""")
    return "\n".join(out)


def dialogs():
    out = []
    for s in SERVICES:
        feats = "\n".join(f"        <li>— {esc(f)}</li>" for f in s["features"])
        out.append(f"""    <dialog class="detail-dialog" id="dialog-{s['slug']}" aria-labelledby="dialog-{s['slug']}-title">
      <button class="dialog-close" type="button" aria-label="Close dialog" data-close>×</button>
      <div class="eyebrow muted">A CONSIDERED COMMISSION — {s['number']}</div>
      <h2 id="dialog-{s['slug']}-title">{esc(s['name'])}</h2>
      <p>{esc(s['detail'])}</p>
      <ul class="dialog-features">
{feats}
      </ul>
      <div class="private-quote-note">YOUR HOME IS UNIQUE. YOUR QUOTE SHOULD BE, TOO.</div>
      <a class="button button-dark" href="{wa(s['name'])}" target="_blank" rel="noopener noreferrer">
        Discuss your quote on WhatsApp {WA_ICON}
      </a>
    </dialog>""")
    return "\n".join(out)


AREA_SERVED = [
    {"@type": "City", "name": "Johannesburg", "containedInPlace": {"@type": "AdministrativeArea", "name": "Gauteng"}},
    {"@type": "AdministrativeArea", "name": "Gauteng"},
]


def jsonld():
    address = {"@type": "PostalAddress", "addressCountry": "ZA"}
    if CITY:
        address["addressLocality"] = CITY
    if PROVINCE:
        address["addressRegion"] = PROVINCE
    business = {
        "@type": ["LocalBusiness", "ProfessionalService"],
        "@id": f"{SITE}/#business",
        "name": "The Baseline",
        "alternateName": "The Baseline — Private Spatial Recalibration & Sensory Care",
        "description": "Private, unhurried luxury home cleaning, deep cleaning, natural material care and arrival preparation for private residences, architects and boutique hospitality suites in Johannesburg and across Gauteng, South Africa.",
        "url": f"{SITE}/",
        "logo": f"{SITE}/icon-512.png",
        "image": [f"{SITE}/images/og-image.jpg", f"{SITE}/images/baseline-residence-1536.jpg"],
        "telephone": PHONE_E164,
        "email": EMAIL,
        "address": address,
        "areaServed": AREA_SERVED,
        "slogan": "Restore. Realign. Return.",
        "knowsAbout": [
            "Luxury home cleaning",
            "Luxury home cleaning in Johannesburg",
            "Deep cleaning",
            "Natural stone care",
            "Timber and oak care",
            "Linen care",
            "Post-renovation cleaning",
            "Plant-based, pH-neutral cleaning",
        ],
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": PHONE_E164,
            "email": EMAIL,
            "contactType": "customer service",
            "areaServed": "ZA-GP",
            "availableLanguage": ["English"],
        },
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Residency services",
            "itemListElement": [
                {
                    "@type": "Offer",
                    "itemOffered": {
                        "@type": "Service",
                        "@id": f"{SITE}/#{s['slug']}",
                        "name": s["name"],
                        "serviceType": s["serviceType"],
                        "description": s["detail"],
                        "provider": {"@id": f"{SITE}/#business"},
                        "areaServed": AREA_SERVED,
                    },
                }
                for s in SERVICES
            ],
        },
    }
    if SOCIAL_PROFILES:
        business["sameAs"] = SOCIAL_PROFILES
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": f"{SITE}/#website",
                "url": f"{SITE}/",
                "name": "The Baseline",
                "inLanguage": "en-ZA",
                "publisher": {"@id": f"{SITE}/#business"},
            },
            {
                "@type": "WebPage",
                "@id": f"{SITE}/#webpage",
                "url": f"{SITE}/",
                "name": "Luxury Home Cleaning in Johannesburg | The Baseline",
                "isPartOf": {"@id": f"{SITE}/#website"},
                "about": {"@id": f"{SITE}/#business"},
                "primaryImageOfPage": f"{SITE}/images/og-image.jpg",
                "inLanguage": "en-ZA",
                "dateModified": TODAY.isoformat(),
            },
            business,
        ],
    }
    return json.dumps(graph, indent=2, ensure_ascii=False)


def main():
    version = TODAY.strftime("%Y%m%d")
    html = (ROOT / "src/index.template.html").read_text()
    replacements = {
        "{{SERVICE_CARDS}}": service_cards(),
        "{{STEPS}}": steps(),
        "{{DIALOGS}}": dialogs(),
        "{{JSONLD}}": jsonld(),
        "{{WA_TRADE}}": wa("a trade & atelier partnership"),
        "{{WA_ICON}}": WA_ICON,
        "{{WA}}": wa(),
        "{{INSTAGRAM}}": INSTAGRAM,
        "{{TEL}}": PHONE_E164,
        "{{TEL_DISPLAY}}": PHONE_DISPLAY,
        "{{ARROW_D}}": arrow(True),
        "{{ARROW}}": arrow(),
        "{{DATUM_SMALL}}": datum(True),
        "{{DATUM}}": datum(),
        "{{EMAIL}}": EMAIL,
        "{{SITE}}": SITE,
        "{{YEAR}}": str(TODAY.year),
        "{{VERSION}}": version,
    }
    for k, v in replacements.items():
        html = html.replace(k, v)
    # wa() links contain raw '&' only inside encoded text, so none to escape; guard anyway
    assert "{{" not in html, "unreplaced placeholder"
    (ROOT / "index.html").write_text(html)

    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f"  <url>\n    <loc>{SITE}/</loc>\n    <lastmod>{TODAY.isoformat()}</lastmod>\n"
        f"    <image:image><image:loc>{SITE}/images/baseline-residence-1536.jpg</image:loc></image:image>\n"
        "  </url>\n</urlset>\n"
    )
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {SITE}/sitemap.xml\n"
    )
    print("Built index.html, sitemap.xml, robots.txt for", SITE)


if __name__ == "__main__":
    main()
