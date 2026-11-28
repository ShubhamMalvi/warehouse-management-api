
from django.db import models
from django.conf import settings

from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError


class Pallet(models.Model):

    class Status(models.TextChoices):
        IN_STOCK = 'IN_STOCK', 'In Stock'
        UNLOADED = 'UNLOADED', 'Unloaded'

    pallet_number = models.CharField(
        max_length=50,
        unique=True
    )

    barcode = models.CharField(
        max_length=100,
        unique=True
    )

    product_name = models.CharField(
        max_length=200
    )

    quantity = models.PositiveIntegerField(
        validators=[
            MinValueValidator(1)
        ]
    )

    location = models.OneToOneField(
        'warehouse.WarehouseLocation',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='pallet'
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.IN_STOCK
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_pallets'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    unloaded_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        ordering = ['-created_at']

        constraints = [
            models.CheckConstraint(
                condition=models.Q(quantity__gte=1),
                name='pallet_quantity_at_least_one'
            )
        ]

    def clean(self):
        if self.status == self.Status.IN_STOCK:
            if self.location is None:
                raise ValidationError(
                    'An in-stock pallet must have a storage location.'
                )

            if self.location.is_transfer_point:
                raise ValidationError(
                    'Pallets cannot remain in transfer point A1.'
                )

            if self.unloaded_at is not None:
                raise ValidationError(
                    'An in-stock pallet cannot have an unload time.'
                )

        elif self.status == self.Status.UNLOADED:
            if self.location is not None:
                raise ValidationError(
                    'An unloaded pallet cannot occupy a storage location.'
                )

            if self.unloaded_at is None:
                raise ValidationError(
                    'An unloaded pallet must have an unload time.'
                )

    def __str__(self):
        return self.pallet_number
