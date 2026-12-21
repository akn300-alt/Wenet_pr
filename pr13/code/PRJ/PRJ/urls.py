from django.contrib import admin
from django.urls import path
from WAPI import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("Login/<str:username>/<str:password>/", views.Login, name="Login"),
]
