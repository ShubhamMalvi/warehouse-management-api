from rest_framework import serializers
from .models import OccupancyHistory


class OccupancyHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = OccupancyHistory
        fields = [
            "date",
            "occupied_count",
            "free_count",
        ]