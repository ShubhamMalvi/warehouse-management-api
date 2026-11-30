
from datetime import timedelta

from django.utils import timezone

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from warehouse.models import WarehouseLocation, Shuttle
from pallets.models import Pallet
from .models import OccupancyHistory
from .serializers import OccupancyHistorySerializer


class DashboardStatsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        total_locations = WarehouseLocation.objects.filter(
            is_transfer_point=False
        ).count()

        occupied_locations = Pallet.objects.filter(
            status=Pallet.Status.IN_STOCK,
            location__isnull=False
        ).count()

        free_locations = total_locations - occupied_locations

        total_pallets = Pallet.objects.count()

        in_stock_pallets = Pallet.objects.filter(
            status=Pallet.Status.IN_STOCK
        ).count()

        unloaded_pallets = Pallet.objects.filter(
            status=Pallet.Status.UNLOADED
        ).count()

        total_shuttles = Shuttle.objects.count()

        return Response({
            "total_locations": total_locations,
            "occupied_locations": occupied_locations,
            "free_locations": free_locations,
            "total_pallets": total_pallets,
            "in_stock_pallets": in_stock_pallets,
            "unloaded_pallets": unloaded_pallets,
            "total_shuttles": total_shuttles,
        })


class OccupancyHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        today = timezone.localdate()
        start_date = today - timedelta(days=6)

        history = OccupancyHistory.objects.filter(
            date__range=[start_date, today]
        ).order_by("date")

        serializer = OccupancyHistorySerializer(
            history,
            many=True
        )

        return Response(serializer.data)
