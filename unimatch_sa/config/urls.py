"""
Root URL configuration for UniMatch SA.
This file connects the project-level URLs to the admissions app URLs.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Django admin panel — accessible at /admin/
    path('admin/', admin.site.urls),

    # All admissions app URLs — accessible at the root /
    path('', include('admissions.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
