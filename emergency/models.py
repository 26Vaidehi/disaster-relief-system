

# Create your models here.
from django.db import models
from django.conf import settings


class HelpRequest(models.Model):
    image = models.ImageField(upload_to='disaster_images/', null=True, blank=True)
    class DisasterType(models.TextChoices):
        FLOOD = 'FLOOD', 'Flood'
        FIRE = 'FIRE', 'Fire'
        EARTHQUAKE = 'EARTHQUAKE', 'Earthquake'
        LANDSLIDE = 'LANDSLIDE', 'Landslide'
        OTHER = 'OTHER', 'Other'

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        ACCEPTED = 'ACCEPTED', 'Accepted'
        RESOLVED = 'RESOLVED', 'Resolved'

    victim = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='help_requests'
    )
    volunteer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True, blank=True,
        related_name='assigned_requests'
    )

    volunteer_latitude = models.FloatField(null=True, blank=True)
    volunteer_longitude = models.FloatField(null=True, blank=True)

    disaster_type = models.CharField(max_length=20, choices=DisasterType.choices)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)

    latitude = models.FloatField()
    longitude = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.victim.username} - {self.disaster_type} ({self.status})"