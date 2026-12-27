import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  // Change this if the live domain is different. Canonical links and the sitemap use it.
  site: 'https://schneller.solutions',
  trailingSlash: 'always',
  // The stylesheet is small, so it ships inside each page: one request to first paint.
  build: { inlineStylesheets: 'always' },
  integrations: [sitemap({ filter: (page) => !page.includes('/contact/sent/') })],
});
