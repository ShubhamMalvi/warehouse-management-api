
from django.db import transaction
from django.utils import timezone
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated, BasePermission

from .models import Pallet
from .serializers import PalletSerializer


class CanViewOrManagePallets(BasePermission):
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        if request.method in ("GET", "HEAD", "OPTIONS"):
            return True

        return request.user.role in ["ADMIN", "TECHNICIAN"]


class PalletListCreateView(APIView):
    permission_classes = [CanViewOrManagePallets]

    def get(self, request):
        pallets = Pallet.objects.select_related(
            "location", "created_by"
        ).all()

        serializer = PalletSerializer(pallets, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PalletSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        with transaction.atomic():
            location = serializer.validated_data["location"]

            # Lock the selected location to prevent simultaneous loading.
            from warehouse.models import WarehouseLocation

            locked_location = WarehouseLocation.objects.select_for_update().get(
                pk=location.pk
            )

            if Pallet.objects.filter(
                location=locked_location,
                status=Pallet.Status.IN_STOCK
            ).exists():
                return Response(
                    {"detail": "This location is already occupied."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            pallet = serializer.save(
                location=locked_location,
                created_by=request.user
            )

        return Response(
            PalletSerializer(pallet).data,
            status=status.HTTP_201_CREATED
        )


class PalletUnloadView(APIView):
    permission_classes = [CanViewOrManagePallets]

    def post(self, request, pk):
        with transaction.atomic():
            pallet = get_object_or_404(
                Pallet.objects.select_for_update(),
                pk=pk
            )

            if pallet.status == Pallet.Status.UNLOADED:
                return Response(
                    {"detail": "This pallet has already been unloaded."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            pallet.location = None
            pallet.status = Pallet.Status.UNLOADED
            pallet.unloaded_at = timezone.now()

            pallet.full_clean()
            pallet.save(
                update_fields=[
                    "location",
                    "status",
                    "unloaded_at"
                ]
            )

        return Response({
            "message": "Pallet unloaded successfully.",
            "pallet": PalletSerializer(pallet).data
        })
