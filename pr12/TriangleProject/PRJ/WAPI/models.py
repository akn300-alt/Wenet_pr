from django.db import models

# Create your models here.

class GeoPoint:

    def __init__(self, id, latitude, longitude):

        self.ID = id

        self.Latitude = latitude

        self.Longitude = longitude
