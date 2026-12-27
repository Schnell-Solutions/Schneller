import { defineCollection, reference } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const titled = z.array(z.object({ title: z.string(), text: z.string() }));

const services = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/services' }),
  schema: z.object({
    name: z.string(),
    short: z.string(),
    order: z.number(),
    art: z.string(),
    headline: z.string(),
    lede: z.string(),
    /** Shown in search results. */
    description: z.string(),
    summary: z.string(),
    includes: titled,
    signs: z.array(z.string()),
    steps: titled,
    faqs: z.array(z.object({ q: z.string(), a: z.string() })),
    article: reference('journal').optional(),
  }),
});

const work = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/work' }),
  schema: ({ image }) =>
    z.object({
      title: z.string(),
      client: z.string(),
      service: reference('services'),
      year: z.number(),
      order: z.number(),
      accent: z.string(),
      /** Line drawing shown until a photo or screenshot is added. */
      art: z.string(),
      /** Optional photo or screenshot, for example ./images/project.jpg */
      image: image().optional(),
      summary: z.string(),
      liveLink: z.string().optional(),
      specs: z.record(z.string(), z.string()).default({}),
      outcomes: z.array(z.object({ figure: z.string(), text: z.string() })).default([]),
      /** Set to true to take a project off the site without deleting it. */
      draft: z.boolean().default(false),
    }),
});

const journal = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/journal' }),
  schema: z.object({
    title: z.string(),
    category: z.string(),
    date: z.coerce.date(),
    accent: z.string(),
    excerpt: z.string(),
    draft: z.boolean().default(false),
  }),
});

export const collections = { services, work, journal };
