// Business details used across the site. Edit them here once.
export const site = {
  name: 'Schneller',
  legalName: 'Schneller Media & Technologies',
  email: 'info@schneller.solutions',
  location: 'Nairobi, Kenya',
  // Add a profile to show it in the footer and on the contact page, for example:
  // { name: 'LinkedIn', url: 'https://www.linkedin.com/company/your-page' }
  socials: [] as { name: string; url: string }[],
};

export const nav = [
  { label: 'Work', href: '/work/' },
  { label: 'Services', href: '/expertise/' },
  { label: 'Process', href: '/process/' },
  { label: 'About', href: '/about/' },
  { label: 'Journal', href: '/journal/' },
];
