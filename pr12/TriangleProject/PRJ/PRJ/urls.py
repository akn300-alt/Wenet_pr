from django.contrib import admin
from django.urls import path

from WAPI.views import (
    TrianglePerimeterByURL
)

urlpatterns = [
    path("admin/", admin.site.urls),

    # New API endpoint: receives coordinates through the URL.
    path(
        "TrianglePerimeterByURL/<str:lat1>/<str:lon1>/<str:lat2>/<str:lon2>/<str:lat3>/<str:lon3>/",
        TrianglePerimeterByURL,
        name="TrianglePerimeterByURL"
    ),
]
