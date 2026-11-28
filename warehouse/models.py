
from django.db import models
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator
)


class WarehouseLocation(models.Model):

    code = models.CharField(
        max_length=2,
        unique=True
    )

    row = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )

    column = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5)
        ]
    )

    is_transfer_point = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['row', 'column']

        constraints = [
            models.UniqueConstraint(
                fields=['row', 'column'],
                name='unique_warehouse_grid_position'
            )
        ]

    def clean(self):
        from django.core.exceptions import ValidationError

        expected_code = (
            f'{chr(64 + self.column)}{self.row}'
        )

        if self.code != expected_code:
            raise ValidationError({
                'code': 'Location code does not match its row and column.'
            })

        if self.is_transfer_point != (self.code == 'A1'):
            raise ValidationError({
                'is_transfer_point':
                    'Only A1 can be the transfer point.'
            })

    def __str__(self):
        return self.code


class Shuttle(models.Model):

    class Status(models.TextChoices):
        IDLE = 'IDLE', 'Idle'
        MOVING = 'MOVING', 'Moving'
        MAINTENANCE = 'MAINTENANCE', 'Maintenance'

    identifier = models.CharField(
        max_length=50,
        unique=True
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.IDLE
    )

    battery_percentage = models.PositiveSmallIntegerField(
        default=100,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ]
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.identifier
