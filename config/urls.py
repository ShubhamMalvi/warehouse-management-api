
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),

    path("api/auth/", include("accounts.urls")),
    path("api/dashboard/", include("dashboard.urls")),
    path("api/pallets/", include("pallets.urls")),
    path("api/warehouse/", include("warehouse.urls")),
]
