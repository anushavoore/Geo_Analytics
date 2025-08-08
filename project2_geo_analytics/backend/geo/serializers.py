from rest_framework import serializers
from .models import CityIncident

class CityIncidentSerializer(serializers.ModelSerializer):
    class Meta:
        model = CityIncident
        fields = ["id", "city", "lat", "lng", "count", "created_at"]
