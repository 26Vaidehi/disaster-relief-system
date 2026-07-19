from django.db import models
from django.conf import settings


class Shelter(models.Model):
    ngo = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='shelters')
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=300)
    latitude = models.FloatField()
    longitude = models.FloatField()
    capacity = models.IntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Supply(models.Model):
    class SupplyType(models.TextChoices):
        FOOD = 'FOOD', 'Food'
        MEDICAL = 'MEDICAL', 'Medical'

    ngo = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='supplies')
    supply_type = models.CharField(max_length=20, choices=SupplyType.choices)
    item_name = models.CharField(max_length=200)
    quantity = models.IntegerField()
    shelter = models.ForeignKey(Shelter, on_delete=models.SET_NULL, null=True, blank=True, related_name='supplies')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item_name} ({self.quantity})"