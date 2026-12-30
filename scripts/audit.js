// Opens every page in the sitemap on a wide and a narrow screen. Fails on accessibility problems, errors,
// sideways scrolling, missing search tags or broken links. Needs "npm run preview" running in another window.
import AxeBuilder from '@axe-core/playwright';
import { chromium } from '@playwright/test';

const base = 'http://localhost:8787';
const live = 'https://schneller.solutions';
const xml = await (await fetch(`${base}/sitemap-0.xml`)).text();
const pages = [...xml.matchAll(/<loc>([^<]+)/g)].map(([, url]) => url.replace(live, ''));
if (!pages.length) throw new Error('The sitemap is empty.');

const problems = [];
const links = new Set();
// CHROME_PATH: use a browser that is already installed.
const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH });
for (const viewport of [{ width: 1280, height: 800 }, { width: 360, height: 740 }]) {
  const page = await (await browser.newContext({ viewport, reducedMotion: 'reduce' })).newPage();
  let at = '';
  const report = (text) => problems.push(`${at} at ${viewport.width}px: ${text}`);
  page.on('pageerror', (e) => report(e.message));
  page.on('console', (m) => m.type() === 'error' && report(m.text()));
  page.on('response', (r) => r.status() >= 400 && report(`${r.status()} ${r.url()}`));
  for (at of pages) {
    await page.goto(base + at, { waitUntil: 'networkidle' });
    const { violations } = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice']).analyze();
    for (const v of violations) report(`${v.id}: ${v.nodes[0].html.slice(0, 150)}`);
    const found = await page.evaluate(() => ({
      tooWide: document.documentElement.scrollWidth > innerWidth + 1,
      headings: document.querySelectorAll('h1').length,
      tags: ['meta[name=description][content]', 'link[rel=canonical]', 'meta[property="og:image"]'].filter((s) => !document.querySelector(s)),
      links: [...document.querySelectorAll('a[href^="/"]')].map((a) => a.getAttribute('href').split('#')[0]),
    }));
    if (found.tooWide) report('scrolls sideways');
    if (found.headings !== 1) report(`${found.headings} main headings`);
    for (const tag of found.tags) report(`no ${tag}`);
    for (const link of found.links) if (link) links.add(link);
  }
}
await browser.close();
for (const link of links) {
  const { status } = await fetch(base + link, { redirect: 'manual' });
  if (status !== 200) problems.push(`Link to ${link} answers ${status}`);
}
console.log(problems.length ? problems.join('\n') : `${pages.length} pages and ${links.size} links are fine.`);
if (problems.length) process.exitCode = 1;
