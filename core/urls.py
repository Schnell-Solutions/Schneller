from django.contrib.sitemaps.views import sitemap
from django.urls import path

from . import views
from .sitemaps import SITEMAPS

urlpatterns = [
    # The Homepage
    path('', views.home, name='home'),

    # The Archive (List of all work)
    path('work/', views.project_archive, name='archive'),

    # The Project Detail (Dynamic Slug)
    path('work/<slug:slug>/', views.project_detail, name='project_detail'),

    path('expertise/', views.services, name='services'),
    path('expertise/<slug:slug>/', views.service_detail, name='service_detail'),
    path('about/', views.about, name='about'),
    path('journal/', views.journal, name='journal'),
    path('journal/<slug:slug>/', views.journal_detail, name='journal_detail'),
    path('contact/', views.contact, name='contact'),

    path('sitemap.xml', sitemap, {'sitemaps': SITEMAPS}, name='sitemap'),
    path('robots.txt', views.robots_txt, name='robots_txt'),

    # Package landing pages, e.g. /websites/business-site/. Keep last: the
    # fixed prefixes above (work/, expertise/, journal/) must match first.
    path('<slug:group>/<slug:slug>/', views.package_detail, name='package_detail'),
]
