from io import StringIO

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .management.commands.update_services import SERVICES
from .packages import GROUPS, PACKAGES, all_packages, get_package, related_packages


class PackageDataTests(TestCase):
    def test_every_package_has_a_known_group_and_unique_address(self):
        keys = [(p['group'], p['slug']) for p in PACKAGES]
        self.assertEqual(len(keys), len(set(keys)))
        for package in PACKAGES:
            self.assertIn(package['group'], GROUPS)
            self.assertTrue(package['includes'])

    def test_groups_point_at_real_services(self):
        from django.utils.text import slugify
        service_slugs = {slugify(s['name']) for s in SERVICES}
        for group in GROUPS.values():
            self.assertIn(group['service_slug'], service_slugs)

    def test_no_minimum_fees_on_the_site(self):
        for package in all_packages():
            text = ' '.join(str(v) for v in package.values()).lower()
            self.assertNotIn('minimum', text)
            if package['price']:
                self.assertTrue(package['price'].startswith('From '), package['price'])

    def test_related_packages_exclude_the_package_itself(self):
        package = get_package('websites', 'business-site')
        related = related_packages(package)
        self.assertEqual(len(related), 2)
        self.assertNotIn(('websites', 'business-site'), [(p['group'], p['slug']) for p in related])


class PageTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('update_services', stdout=StringIO())

    def test_package_page_renders_with_outcome_and_quote_link(self):
        response = self.client.get(reverse('package_detail', args=['websites', 'business-site']))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Grow your online presence and win customers')
        self.assertContains(response, 'From KES 90,000')
        self.assertContains(response, 'package=websites/business-site')
        self.assertContains(response, '<meta name="description"')
        self.assertContains(response, '"@type": "Service"')

    def test_package_without_price_says_quoted(self):
        response = self.client.get(reverse('package_detail', args=['apps', 'platform']))
        self.assertContains(response, 'Quoted per project')

    def test_unknown_package_is_404(self):
        response = self.client.get('/websites/does-not-exist/')
        self.assertEqual(response.status_code, 404)

    def test_service_page_lists_its_packages(self):
        response = self.client.get(reverse('service_detail', args=['networking-security-it-infrastructure']))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, reverse('package_detail', args=['security', 'home']))

    def test_home_page_leads_with_value(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Grow your business digitally')
        self.assertNotContains(response, 'Schnell —')

    def test_contact_prefills_package(self):
        response = self.client.get(reverse('contact') + '?package=security/home')
        self.assertContains(response, 'Security and CCTV Home package')

    def test_contact_ignores_unknown_package(self):
        response = self.client.get(reverse('contact') + '?package=nope')
        self.assertEqual(response.status_code, 200)

    def test_sitemap_lists_packages(self):
        response = self.client.get('/sitemap.xml')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '/social-media/starter/')
        self.assertContains(response, '/expertise/software-web-development/')

    def test_robots_txt(self):
        response = self.client.get('/robots.txt')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Disallow: /admin/')
        self.assertContains(response, 'sitemap.xml')
