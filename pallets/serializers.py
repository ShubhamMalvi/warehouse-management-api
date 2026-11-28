
from rest_framework import serializers
from .models import Pallet
from warehouse.models import WarehouseLocation


class PalletSerializer(serializers.ModelSerializer):
    location = serializers.PrimaryKeyRelatedField(
        queryset=WarehouseLocation.objects.filter(
            is_transfer_point=False
        ),
        allow_null=True,
        required=False
    )

    location_code = serializers.SerializerMethodField()

    created_by_username = serializers.CharField(
        source="created_by.username",
        read_only=True
    )

    class Meta:
        model = Pallet
        fields = [
            "id",
            "pallet_number",
            "barcode",
            "product_name",
            "quantity",
            "location",
            "location_code",
            "status",
            "created_by",
            "created_by_username",
            "created_at",
            "unloaded_at",
        ]

        read_only_fields = [
            "id",
            "status",
            "created_by",
            "created_at",
            "unloaded_at",
        ]

    def get_location_code(self, obj):
        if obj.location:
            return obj.location.code
        return None

    def validate(self, attrs):
        if self.instance is None and not attrs.get("location"):
            raise serializers.ValidationError({
                "location": "A storage location is required."
            })

        return attrs
