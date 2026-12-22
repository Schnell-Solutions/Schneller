# Decisions

## Package pages from one data file (2026-12-22)
The design brief asks for 32 landing pages that can be added or retired without new code. A Python data file
(`core/packages.py`) and one template do that with no migration and no admin work. If the team later wants to
edit packages in the Django admin, move the data into a `Package` model with the same fields.

## Package addresses: /<group>/<package>/ (2026-12-22)
Matches the brief (`/social-media/starter`) and reads well in ads and WhatsApp. The catch-all route is last in
`core/urls.py`, so `work/`, `expertise/` and `journal/` always win; unknown groups return 404.

## Service names unchanged (2026-12-22)
Slugs come from service names, so renaming a service would break its URL. The outcome sits in the description
and the hero instead.

## Hosting (2026-12-22)
The site needs a server: the Django admin edits work and journal posts, and the contact form saves to the
database. Recommended: run it on the existing Contabo VPS (gunicorn behind Caddy or nginx) with Cloudflare
proxying the domain in front for free caching, SSL and bot protection. Cloudflare Pages alone would mean
pre-rendering the site to static files and rebuilding the form as a Pages Function, and losing admin editing.
