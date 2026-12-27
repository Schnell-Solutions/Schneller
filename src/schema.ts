// Facts about each page for search engines and AI assistants (schema.org).
import { site } from './site';

const url = (path: string) => new URL(path, import.meta.env.SITE).href;
const organisation = { '@type': 'Organization', '@id': url('/#organisation'), name: site.name, url: url('/') };

export const organisationSchema = {
  ...organisation, '@type': 'ProfessionalService', legalName: site.legalName,
  email: site.email, image: url('/og.png'), foundingDate: '2025', areaServed: 'KE', sameAs: site.socials.map((s) => s.url),
  address: { '@type': 'PostalAddress', addressLocality: 'Nairobi', addressCountry: 'KE' },
};

export const breadcrumbSchema = (...trail: [name: string, path: string][]) => ({
  '@type': 'BreadcrumbList',
  itemListElement: trail.map(([name, path], i) => ({ '@type': 'ListItem', position: i + 1, name, item: url(path) })),
});

export const faqSchema = (faqs: { q: string; a: string }[]) => ({
  '@type': 'FAQPage',
  mainEntity: faqs.map(({ q, a }) => ({ '@type': 'Question', name: q, acceptedAnswer: { '@type': 'Answer', text: a } })),
});

export const serviceSchema = (service: { name: string; type?: string; description: string; path: string; price?: string }) => ({
  '@type': 'Service', name: service.name, serviceType: service.type ?? service.name, description: service.description,
  url: url(service.path), areaServed: 'KE', provider: organisation,
  ...(service.price && {
    offers: {
      '@type': 'Offer', url: url(service.path), description: service.price,
      priceSpecification: { '@type': 'PriceSpecification', priceCurrency: 'KES', minPrice: Number(service.price.match(/[\d,]+/)![0].replaceAll(',', '')) },
    },
  }),
});

export const articleSchema = (post: { title: string; excerpt: string; date: Date; path: string }) => ({
  '@type': 'BlogPosting', headline: post.title, description: post.excerpt, datePublished: post.date.toISOString().slice(0, 10),
  mainEntityOfPage: url(post.path), image: url('/og.png'), author: organisation, publisher: organisation,
});
