
from rest_framework import serializers
from .models import WarehouseLocation


class WarehouseLocationSerializer(serializers.ModelSerializer):
    occupancy_status = serializers.SerializerMethodField()
    pallet = serializers.SerializerMethodField()

    class Meta:
        model = WarehouseLocation
        fields = [
            "id",
            "code",
            "row",
            "column",
            "is_transfer_point",
            "occupancy_status",
            "pallet",
        ]

    def get_occupancy_status(self, obj):
        if obj.is_transfer_point:
            return "TRANSFER_POINT"

        pallet = getattr(obj, "pallet", None)

        if pallet and pallet.status == "IN_STOCK":
            return "OCCUPIED"

        return "FREE"

    def get_pallet(self, obj):
        pallet = getattr(obj, "pallet", None)

        if not pallet or pallet.status != "IN_STOCK":
            return None

        return {
            "id": pallet.id,
            "pallet_number": pallet.pallet_number,
            "barcode": pallet.barcode,
            "product_name": pallet.product_name,
            "quantity": pallet.quantity,
            "status": pallet.status,
        }



from .models import Shuttle


class ShuttleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shuttle
        fields = [
            "id",
            "identifier",
            "status",
            "battery_percentage",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "updated_at",
        ]
