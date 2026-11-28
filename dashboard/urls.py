from django.urls import path
from .views import DashboardStatsView, OccupancyHistoryView


urlpatterns = [
    path("stats/", DashboardStatsView.as_view(), name="dashboard_stats"),
    path(
        "occupancy-history/",
        OccupancyHistoryView.as_view(),
        name="occupancy_history"
    ),
]