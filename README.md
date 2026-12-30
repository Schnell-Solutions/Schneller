# Schneller website

The site at https://schneller.solutions. Pages are static [Astro](https://astro.build), all content is Markdown, and it runs on Cloudflare. A small Worker saves enquiries to a database.

## Run it and publish it

Needs Node 22.23.4 or later.

| Command | What it does |
| --- | --- |
| `npm install` | Once, after downloading the project |
| `npm run dev` | Live preview while you edit, at http://localhost:4321. Enquiries don't send here |
| `npm run preview` | The full site with a test database, at http://localhost:8787 |
| `npm run audit:pages` | Opens every page and checks accessibility, links, errors and search tags. Needs `npm run preview` running |
| `npm run deploy` | Tests, builds and publishes to schneller.solutions. Run `npx wrangler login` first |

Saving a file or pushing to GitHub does not change the live site. Only `npm run deploy` does. GitHub runs the tests and the page checks on every pull request.

## Where to edit things

### Words and pages

| To change | Edit |
| --- | --- |
| Email, location, social links, menu, company name | `src/site.ts` |
| Homepage | `src/pages/index.astro` |
| About page, team list | `src/pages/about.astro` |
| The project stages, first meeting to handoff | `src/process.ts` |
| Privacy policy. It repeats the email address and has a date to update | `src/content/privacy.md` |
| Contact page | `src/pages/contact/index.astro` |
| Services overview | `src/pages/expertise/index.astro` |
| A service page (text, steps, FAQs) | `src/content/services/*.md` |
| A package or its price | `src/content/packages/*.md` |
| Steps and FAQs shared by every package | `src/pages/[group]/[slug].astro` |
| A case study | `src/content/work/*.md` |
| An article | `src/content/journal/*.md` |

- **The file name is the address.** `src/content/work/new-project.md` becomes `/work/new-project/`. Renaming a file breaks links to it.
- **To add a page,** copy a file in the same folder and change it. Lists, menus, the sitemap and the AI guide update themselves.
- **To hide a case study or article,** add `draft: true` at the top.
- **Packages** are grouped in families, one file each. `slug: business-site` in `websites.md` becomes `/websites/business-site/`. Only public "From KES" prices are accepted. Never put minimum fees in this repository.
- **To use a photo** instead of a drawing, put it in `src/content/work/images/` and add `image: ./images/photo.jpg` to the case study. It is resized for you.

### Design

| To change | Edit |
| --- | --- |
| Colours, type sizes, spacing | The list at the top of `src/styles/global.css` |
| Header, footer | `src/layouts/Base.astro` |
| Logo | `src/components/Sprite.astro` (shapes), `src/components/Logo.astro` (layout) |
| Line drawings | `src/components/Art.astro` |
| Browser tab icon, sharing image | `public/favicon.ico`, `public/og.png` |

### Enquiries and leads

| To change | Edit |
| --- | --- |
| The questions and their order | `src/components/EnquiryDialog.astro` |
| Budget and timing choices, points, what counts as hot, spam words | `src/lead-options.js` |
| What is saved, and how the score is added up | `worker/leads.js` |
| The database | Add a numbered file to `migrations/`. Never edit an old one |

### Search and AI assistants

| To change | Edit |
| --- | --- |
| Title and description of a page | The `<Base title=… description=…>` line in that page, or `description` in the service's file |
| Structured data for Google | `src/schema.ts` |
| Who may crawl the site | `public/robots.txt` |
| Sitemap | Nothing to edit. It is rebuilt with every publish, at `/sitemap-index.xml` |
| The guide AI assistants read, `/llms.txt` | `src/pages/llms.txt.ts` |
| What assistants can do, `/mcp` | `worker/mcp.js` |
| The web address of the site | `astro.config.mjs`, `public/robots.txt` and `routes` in `wrangler.jsonc` |

## Leads

```sh
npm run leads       # latest 50, best first, without spam
npm run leads:hot   # only hot leads, newest first
npm run leads:cleanup   # delete old enquiries for good
```

You can also see them in the Cloudflare dashboard under D1, `schneller-enquiries`. No email is sent when one arrives.

**Run the cleanup every month.** The privacy policy promises that unfinished enquiries go after 90 days and the rest after 12 months, and nothing deletes them automatically. It can't be undone, so first copy the details of anyone who became a client.

**Grades.** Points come from timing (0 to 3), budget (0 to 3), a phone number (1) and a suggested call time (1).

| Grade | Points |
| --- | --- |
| hot | 5 or more |
| warm | 3 or 4 |
| cold | 0 to 2 |
| spam | Any score, with three or more links or a word on the spam list |

**Status.** `partial` means the person gave a name and email but did not finish. `complete` means they sent the request.

**Source.** `website` is the form. `chatbot` is an AI assistant or another program.

Junk is also stopped before it is saved: a hidden field that only bots fill in, email domains that don't exist, and more than 20 requests a minute from one address.

## How AI assistants book a call

They read `/llms.txt`, which explains three ways:

1. **A link with the answers filled in.** Works with any chatbot. The person checks the form and sends it.
   `https://schneller.solutions/contact/#service=websites/business-site&message=Hello`
2. **A connection (MCP).** Add `https://schneller.solutions/mcp` as a custom connector in an assistant that supports MCP. It can then list services and send a request.
3. **A web request.** `POST` JSON to `/api/enquiry`.

All three send a request for a call. A person still confirms the time by email.
