from django.conf import settings
from django.db import models

class ProducerProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    farm_name = models.CharField(max_length=255)

    def __str__(self):
        return self.farm_name
