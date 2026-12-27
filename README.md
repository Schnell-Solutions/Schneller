# Schneller website

A static [Astro](https://astro.build) site on Cloudflare Workers. All content is Markdown. A small Worker saves contact form messages to a Cloudflare D1 database.

## Run it

Needs Node 22.23.4 or later.

```sh
npm install
npm run dev       # live preview while editing (the contact form does not send)
npm run preview   # the real thing: built site, Worker and a local database
```

## Edit content

| To change | Edit |
| --- | --- |
| A service landing page | `src/content/services/*.md` |
| A package or its price | `src/content/packages/*.md` |
| A case study | `src/content/work/*.md` |
| An article | `src/content/journal/*.md` |
| Email, location, social links, menu | `src/site.ts` |
| Colours, type, spacing | `src/styles/global.css` |

- The file name is the address: `src/content/work/new-project.md` becomes `/work/new-project/`.
- Each file in `packages` is a family. Its packages become pages such as `/websites/business-site/`. Only public "From KES" prices are accepted, never minimum fees.
- `draft: true` at the top of a case study or article takes it off the site.
- To use a photo in place of a drawing, put it in `src/content/work/images/` and add `image: ./images/photo.jpg` to the case study. It is resized and compressed for you.

## Deploy

```sh
npx wrangler login
npm run deploy
```

This publishes to https://schneller.solutions. Edits in this repository go live only when you run it.

## Read enquiries

```sh
npm run enquiries
```

This lists the latest 50. They are also in the Cloudflare dashboard under D1, `schneller-enquiries`. No email is sent when one arrives.
