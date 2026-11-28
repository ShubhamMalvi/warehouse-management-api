
from django.urls import path
from .views import (
    WarehouseLocationListView,
    ShuttleListView,
)

urlpatterns = [
    path(
        "",
        WarehouseLocationListView.as_view(),
        name="warehouse_locations"
    ),
    path(
        "shuttles/",
        ShuttleListView.as_view(),
        name="shuttle_list"
    ),
]
