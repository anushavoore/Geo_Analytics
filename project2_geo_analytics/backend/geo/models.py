from django.db import models

class CityIncident(models.Model):
    city = models.CharField(max_length=120)
    lat = models.FloatField()
    lng = models.FloatField()
    count = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["city"]
