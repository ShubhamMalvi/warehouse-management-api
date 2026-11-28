from django.contrib import admin
from .models import WarehouseLocation, Shuttle


@admin.register(WarehouseLocation)
class WarehouseLocationAdmin(admin.ModelAdmin):
    list_display = ("code", "row", "column", "is_transfer_point")
    list_filter = ("is_transfer_point",)
    search_fields = ("code",)


@admin.register(Shuttle)
class ShuttleAdmin(admin.ModelAdmin):
    list_display = ("identifier", "status", "battery_percentage", "updated_at")
    list_filter = ("status",)
    search_fields = ("identifier",)