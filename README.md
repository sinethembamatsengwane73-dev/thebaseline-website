# The Baseline — website

A fast, static, SEO-ready one-page site built from the Figma Make design "Video Learning Platform"
and the client brief. Plain HTML/CSS with a tiny script, no framework, no build server needed.

## What's in here
| Path | Purpose |
| --- | --- |
| `index.html` | The site (generated, do not edit directly) |
| `src/index.template.html` | Page template — edit copy here |
| `build.py` | Generates `index.html`, `sitemap.xml`, `robots.txt`. Domain, phone, email, city live at the top |
| `css/styles.css`, `js/main.js` | Styles (incl. self-hosted fonts) and interactions (menu, accordion, dialogs) |
| `images/`, `fonts/` | Optimised AVIF/WebP/JPG hero + social image, self-hosted fonts |
| `404.html`, `site.webmanifest`, icons | Error page, app/favicons |
| `vercel.json` | Caching + security headers for Vercel |

After editing, run `python3 build.py`.

## SEO included
- Johannesburg-focused `<title>` ("Luxury Home Cleaning in Johannesburg"), meta description, canonical URL, `en-ZA` language
- Open Graph + Twitter cards with a 1200×630 share image
- Structured data (JSON-LD): WebSite, WebPage, LocalBusiness (Johannesburg, Gauteng) with founder, contact point and the three services
- `sitemap.xml` (with image), `robots.txt`, semantic headings (one H1, H2 per section, H3 per item)
- All content is in the HTML (crawlable without JavaScript), including the service detail dialogs
- Lighthouse (local): Performance 99 mobile / 100 desktop, SEO 100, Best practices 96–100, Accessibility 96

## Launch checklist
1. **Domain** — point `www.baselineco.co.za` (and the bare domain, redirecting to www) at the host.
   If the domain differs, change `SITE` in `build.py` and rebuild.
2. **Deploy** — upload this folder to Vercel (or Netlify/Cloudflare Pages). No build command; output dir is the folder root.
3. **Google Search Console** — add a *Domain* property for `baselineco.co.za`, verify via the DNS TXT record
   (or paste the HTML tag into `src/index.template.html` where marked and rebuild), then submit
   `https://www.baselineco.co.za/sitemap.xml` and request indexing of the home page.
4. **Google Business Profile** — create a service-area business profile with the same name, phone and website.
   This drives "near me" / Maps results more than anything on the page.
5. **Optional but recommended** — add social profile URLs (city is already set to Johannesburg) at the top of `build.py`, rebuild.
   Test with https://search.google.com/test/rich-results and https://pagespeed.web.dev after launch.
