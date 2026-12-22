from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import JournalPost, Project, Service
from .packages import all_packages


class StaticSitemap(Sitemap):
    priority = 0.8

    def items(self):
        return ['home', 'services', 'archive', 'about', 'journal', 'contact']

    def location(self, item):
        return reverse(item)


class ServiceSitemap(Sitemap):
    priority = 0.9

    def items(self):
        return Service.objects.all()

    def location(self, item):
        return reverse('service_detail', args=[item.slug])


class PackageSitemap(Sitemap):
    priority = 0.9

    def items(self):
        return all_packages()

    def location(self, item):
        return reverse('package_detail', args=[item['group'], item['slug']])


class ProjectSitemap(Sitemap):
    def items(self):
        return Project.objects.order_by('pk')

    def location(self, item):
        return reverse('project_detail', args=[item.slug])


class JournalSitemap(Sitemap):
    def items(self):
        return JournalPost.objects.filter(is_published=True)

    def location(self, item):
        return reverse('journal_detail', args=[item.slug])

    def lastmod(self, item):
        return item.published_at


SITEMAPS = {
    'static': StaticSitemap,
    'services': ServiceSitemap,
    'packages': PackageSitemap,
    'work': ProjectSitemap,
    'journal': JournalSitemap,
}
