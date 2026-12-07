
from django.db import models
from django.contrib.auth.models import User


class Venue(models.Model):

    VENUE_TYPES = [
        ('HALL', 'Hall'),
        ('LAWN', 'Lawn'),
        ('TERRACE', 'Terrace'),
    ]

    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)

    venue_type = models.CharField(
        max_length=20,
        choices=VENUE_TYPES
    )

    capacity = models.IntegerField()

    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    is_outdoor = models.BooleanField(default=False)

    owner = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='venues'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
