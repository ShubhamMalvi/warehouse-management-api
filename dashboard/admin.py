from django.contrib import admin
from .models import OccupancyHistory


@admin.register(OccupancyHistory)
class OccupancyHistoryAdmin(admin.ModelAdmin):
    list_display = ("date", "occupied_count", "free_count")
    ordering = ("-date",)