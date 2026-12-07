from django.db import models


class Professional(models.Model):
    social_name = models.CharField(max_length=150)
    profession = models.CharField(max_length=100)
    address = models.TextField()
    contact = models.CharField(max_length=30)

    def __str__(self):
        return self.social_name
