import { getCollection } from 'astro:content';

export const getServices = async () =>
  (await getCollection('services')).sort((a, b) => a.data.order - b.data.order);

export const getWork = async () =>
  (await getCollection('work', (p) => !p.data.draft)).sort((a, b) => a.data.order - b.data.order);

export const getPosts = async () =>
  (await getCollection('journal', (p) => !p.data.draft)).sort(
    (a, b) => b.data.date.valueOf() - a.data.date.valueOf(),
  );

export const formatDate = (date: Date) =>
  date.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
