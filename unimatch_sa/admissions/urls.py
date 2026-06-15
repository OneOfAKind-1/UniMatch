"""
admissions/urls.py — URL patterns for the admissions app.

All routes for UniMatch SA are defined here.
"""

from django.urls import path
from . import views

urlpatterns = [
    # Home / Landing Page
    path('', views.home, name='home'),

    # APS Calculator — enter marks
    path('calculator/', views.calculator, name='calculator'),

    # Results — show qualification results
    path('results/', views.results, name='results'),

    # Browse universities
    path('universities/', views.universities, name='universities'),

    # Single university detail
    path('universities/<int:pk>/', views.university_detail, name='university_detail'),

    # Browse courses
    path('courses/', views.courses, name='courses'),

    # About page
    path('about/', views.about, name='about'),
]
