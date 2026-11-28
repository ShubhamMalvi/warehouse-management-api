
from django.db import models
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator
)


class OccupancyHistory(models.Model):

    date = models.DateField(
        unique=True
    )

    occupied_count = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(24)
        ]
    )

    free_count = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(24)
        ]
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ['date']

        verbose_name_plural = 'Occupancy histories'

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.occupied_count + self.free_count != 24:
            raise ValidationError(
                'Occupied and free locations must total 24.'
            )

    def __str__(self):
        return (
            f'{self.date}: '
            f'{self.occupied_count} occupied, '
            f'{self.free_count} free'
        )
