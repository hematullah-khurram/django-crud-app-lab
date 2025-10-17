# doghouse/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("dogs.urls")),                   # Your app routes
    path("", include("django.contrib.auth.urls")),    # Built-in auth (login/logout)
]
