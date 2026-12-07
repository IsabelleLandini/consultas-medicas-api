from django.db import models

from professionals.models import Professional


class Appointment(models.Model):
    date = models.DateTimeField()
    professional = models.ForeignKey(
        Professional,
        on_delete=models.CASCADE,
        related_name="appointments",    
    )

    def __str__(self):
        return f"Consulta - {self.professional.social_name} - {self.date}"
    