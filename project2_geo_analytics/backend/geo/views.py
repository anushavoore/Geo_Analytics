from math import radians, cos, sin, asin, sqrt
from collections import defaultdict
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import viewsets
from .models import CityIncident
from .serializers import CityIncidentSerializer

class CityIncidentViewSet(viewsets.ModelViewSet):
    queryset = CityIncident.objects.all()
    serializer_class = CityIncidentSerializer

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = radians(lat2-lat1); dlon = radians(lon2-lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1))*cos(radians(lat2))*sin(dlon/2)**2
    return 2*R*asin(sqrt(a))

@api_view(["GET"])
def coverage(request):
    # simple clustering by city name and output centroid + total count
    by_city = defaultdict(lambda: {"lat":0,"lng":0,"count":0})
    for r in CityIncident.objects.all():
        agg = by_city[r.city]
        agg["lat"] += r.lat * r.count
        agg["lng"] += r.lng * r.count
        agg["count"] += r.count
    result = []
    for city, agg in by_city.items():
        c = agg["count"]
        result.append({
            "city": city,
            "centroid": {"lat": agg["lat"]/c, "lng": agg["lng"]/c},
            "count": c
        })
    return Response(result)
