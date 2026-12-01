from django.db import models

class Service(models.Model):
    name = models.CharField(max_length=150)

    description = models.TextField(blank=True)

    price = models.PositiveIntegerField()

    duration = models.PositiveIntegerField()

    doctors = models.ManyToManyField(
        'doctors.Doctor',
        related_name='services',
        blank=True
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name