from django.contrib import admin
from django.urls import path
from WAPI import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("BrowserLogin/", views.BrowserLogin, name="BrowserLogin"),
    path("BrowserSum/", views.BrowserSum, name="BrowserSum"),
]
