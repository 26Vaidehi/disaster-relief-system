from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        VICTIM = 'VICTIM', 'Victim'
        VOLUNTEER = 'VOLUNTEER', 'Volunteer'
        NGO = 'NGO', 'NGO'
        ADMIN = 'ADMIN', 'Admin'

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.VICTIM)
    phone_number = models.CharField(max_length=15, blank=True)
    is_verified = models.BooleanField(default=False)  # Volunteers/NGOs ke liye — admin approve karega

    def __str__(self):
        return f"{self.username} ({self.role})"