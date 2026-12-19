
import json
import math

from django.http import JsonResponse

from pyproj import Geod

from .models import GeoPoint


# Define the WGS84 ellipsoid.
geod = Geod(ellps="WGS84")


def calculate_distance(point1, point2):

    # Calculate geodesic distance between two points.
    azimuth1, azimuth2, distance = geod.inv(
        point1.Longitude,
        point1.Latitude,
        point2.Longitude,
        point2.Latitude
    )

    return distance


def TrianglePerimeterByURL(
    request,
    lat1, lon1,
    lat2, lon2,
    lat3, lon3
):
    # Accept only GET requests.
    if request.method != "GET":
        return JsonResponse(
            {"error": "Only GET requests are allowed."},
            status=405
        )

    try:
        # Convert URL parameters to floating-point numbers.
        coordinates = [
            float(lat1), float(lon1),
            float(lat2), float(lon2),
            float(lat3), float(lon3)
        ]

        # Check that all coordinates are finite.
        if not all(math.isfinite(value) for value in coordinates):
            raise ValueError("Coordinates must be finite.")

        # Separate latitude and longitude values.
        latitudes = [coordinates[0], coordinates[2], coordinates[4]]
        longitudes = [coordinates[1], coordinates[3], coordinates[5]]

        # Validate latitude and longitude ranges.
        for latitude in latitudes:
            if not -90 <= latitude <= 90:
                raise ValueError("Latitude must be between -90 and 90.")

        for longitude in longitudes:
            if not -180 <= longitude <= 180:
                raise ValueError("Longitude must be between -180 and 180.")

        # Create the three geographic points.
        points = [
            GeoPoint(1, latitudes[0], longitudes[0]),
            GeoPoint(2, latitudes[1], longitudes[1]),
            GeoPoint(3, latitudes[2], longitudes[2])
        ]

        # Calculate the three side lengths.
        AB = calculate_distance(points[0], points[1])
        BC = calculate_distance(points[1], points[2])
        CA = calculate_distance(points[2], points[0])

        # Check that the vertices are distinct.
        if min(AB, BC, CA) <= 1e-6:
            raise ValueError("Triangle vertices must be distinct.")

        # Check the triangle inequality.
        sides = sorted([AB, BC, CA])

        if sides[0] + sides[1] <= sides[2]:
            raise ValueError("The points cannot form a valid triangle.")

        # Calculate the perimeter.
        perimeter = AB + BC + CA

    except ValueError as error:
        return JsonResponse(
            {"error": str(error)},
            status=400
        )

    # Return the result as JSON.
    return JsonResponse(
        {
            "success": True,
            "coordinate_system": "WGS84",
            "points": [
                {
                    "id": point.ID,
                    "latitude": point.Latitude,
                    "longitude": point.Longitude
                }
                for point in points
            ],
            "distances": {
                "AB": round(AB, 3),
                "BC": round(BC, 3),
                "CA": round(CA, 3)
            },
            "perimeter_m": round(perimeter, 3)
        }
    )
