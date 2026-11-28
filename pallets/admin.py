from django.contrib import admin
from .models import Pallet


@admin.register(Pallet)
class PalletAdmin(admin.ModelAdmin):
    list_display = (
        "pallet_number",
        "barcode",
        "product_name",
        "quantity",
        "location",
        "status",
    )
    list_filter = ("status",)
    search_fields = ("pallet_number", "barcode", "product_name")