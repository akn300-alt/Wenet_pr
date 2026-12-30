
from pyproj import Geod


# Initialize the WGS84 ellipsoid
geod = Geod(ellps="WGS84")


def validate_point(lon, lat):
    """
    Validate geographic coordinates.
    """

    if not (-180 <= lon <= 180):
        raise ValueError("Longitude must be between -180 and 180.")

    if not (-90 <= lat <= 90):
        raise ValueError("Latitude must be between -90 and 90.")


def calculate_distance(lon1, lat1, lon2, lat2):
    """
    Calculate geodesic distance between two WGS84 points.
    """

    _, _, distance = geod.inv(
        lon1, lat1,
        lon2, lat2
    )

    return distance


def calculate_triangle(
    lon1, lat1,
    lon2, lat2,
    lon3, lat3
):
    """
    Calculate triangle sides, perimeter and area
    using three WGS84 geographic points.
    """

    # Validate all three points
    validate_point(lon1, lat1)
    validate_point(lon2, lat2)
    validate_point(lon3, lat3)

    # Store the points
    points = [
        (lon1, lat1),
        (lon2, lat2),
        (lon3, lat3)
    ]

    # Check for duplicate points
    if len(set(points)) != 3:
        raise ValueError("Triangle points must be different.")

    # Calculate the three sides
    side_ab = calculate_distance(
        lon1, lat1, lon2, lat2
    )

    side_bc = calculate_distance(
        lon2, lat2, lon3, lat3
    )

    side_ca = calculate_distance(
        lon3, lat3, lon1, lat1
    )

    # Check the triangle inequality
    sides = sorted([side_ab, side_bc, side_ca])

    tolerance = 1e-6

    if sides[0] + sides[1] <= sides[2] + tolerance:
        raise ValueError(
            "The three points do not form a valid triangle."
        )

    # Calculate geodesic area
    area, _ = geod.polygon_area_perimeter(
        [lon1, lon2, lon3],
        [lat1, lat2, lat3]
    )

    area = abs(area)

    # Check for a degenerate triangle
    if area <= 1e-4:
        raise ValueError(
            "The three points are collinear or form a degenerate triangle."
        )

    # Calculate perimeter
    perimeter = side_ab + side_bc + side_ca

    return {
        "side_ab": side_ab,
        "side_bc": side_bc,
        "side_ca": side_ca,
        "perimeter": perimeter,
        "area": area
    }


# Local test
if __name__ == "__main__":

    result = calculate_triangle(
        51.3890, 35.6892,
        51.4000, 35.7000,
        51.4100, 35.6800
    )

    for key, value in result.items():
        print(f"{key}: {value:.3f}")
