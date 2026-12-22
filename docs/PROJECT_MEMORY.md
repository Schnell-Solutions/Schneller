# Project memory

Short, dated notes for whoever works on this next. Update as things change.

- 2026-12-22: Business renamed from Schnell Solutions (trademark blocked the domain) to Schneller Solutions;
  legal name Schneller Media and Technology; domain schneller.solutions (registered at Cloudflare).
- 2026-12-22: Copy rewritten around outcomes (hero "Grow online. Stay secure."). Service copy in update_services.
- 2026-12-22: 32 package landing pages added from `core/packages.py`. Only the 11 public "from" prices from the
  website copy doc are shown; the rest say "Quoted per project" until the team approves public prices.
- 2026-12-22: SEO basics added: per-page title and description, canonical, Open Graph, schema.org JSON-LD,
  /sitemap.xml, /robots.txt.
- Open: logo files are still named schnell-*.png and show the old logo; a Schneller logo is needed.
- Open: enquiry pop-up form, Cloudflare Turnstile, rate limiting, privacy policy and terms (from the design brief).
- Open: Tailwind is loaded from cdn.tailwindcss.com, which is meant for development and slows the first paint;
  build CSS at deploy time before launch.
