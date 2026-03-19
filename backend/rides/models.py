from django.db import models
from django.conf import settings

class Ride(models.Model):

    STATUS_CHOICES = (
        ('OPEN', 'Open'),
        ('FULL', 'Full'),
        ('COMPLETED', 'Completed'),
    )

    rider = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    source_name = models.CharField(max_length=255)

    source_lat = models.FloatField()

    source_lng = models.FloatField()

    destination_name = models.CharField(max_length=255)

    destination_lat = models.FloatField()

    destination_lng = models.FloatField()

    distance = models.FloatField()

    petrol_price = models.FloatField()

    cost_per_person = models.FloatField()

    available_seats = models.IntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='OPEN'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.source_name} → {self.destination_name}"
class Booking(models.Model):

    ride = models.ForeignKey(
        Ride,
        on_delete=models.CASCADE,
        related_name='bookings'
    )

    rider = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    booked_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):

        return f"{self.rider.username} booked {self.ride}"

# Create your models here.
