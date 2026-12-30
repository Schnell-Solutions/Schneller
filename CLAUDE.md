# CLAUDE.md: Schneller website

Read `PROJECT_MEMORY.md`, then `README.md`, which says where everything is edited.

- Plain Astro pages with as little script as possible. No React or component library.
- Never invent clients, results, reviews or figures. A project appears only if it is real and the client agreed.
- Only public "From KES" prices belong here. **This repository is public:** no minimum fees, private notes or keys.
- Never edit an old file in `migrations/`. Add a new one.
- Saving or pushing does not publish. `npm run deploy` does.
- Before pushing: `npm test`, `npm run check`, then `npm run preview` with `npm run audit:pages`.
- If the site starts loading anything from another address, add it to the Content-Security-Policy in `public/_headers`.
