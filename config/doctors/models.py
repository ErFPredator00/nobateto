from codecs import backslashreplace_errors

from django.conf import settings
from django.db import models
from django.db.models import TextField

class Doctor(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='doctor_profile'
    )

    specialty = models.CharField(max_length=100)

    bio = models.TextField(blank=True)

    licenese_number = models.CharField(
        max_length=30,
        unique=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Dr.{self.user.get_full_name()}"