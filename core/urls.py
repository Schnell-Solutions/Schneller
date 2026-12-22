from django.urls import path
from . import views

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
]