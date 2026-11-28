
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import WarehouseLocation
from .serializers import WarehouseLocationSerializer


class WarehouseLocationListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        locations = (
            WarehouseLocation.objects
            .prefetch_related("pallet")
            .order_by("row", "column")
        )

        serializer = WarehouseLocationSerializer(
            locations,
            many=True
        )

        return Response(serializer.data)



from .models import Shuttle
from .serializers import ShuttleSerializer


class ShuttleListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        shuttles = Shuttle.objects.all().order_by("identifier")

        serializer = ShuttleSerializer(
            shuttles,
            many=True
        )

        return Response(serializer.data)
