import math
from typing import Iterable


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Return great-circle distance in kilometers between two lat/lon points."""
    earth_radius_km = 6371.0

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(d_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return earth_radius_km * c


def find_deliverable_branches(
    customer_lat: float,
    customer_lon: float,
    branches: Iterable,
) -> list[tuple[object, float]]:
    """Return active branches covering the point, sorted by distance ascending."""
    matches: list[tuple[object, float]] = []

    for branch in branches:
        if not getattr(branch, "is_active", True):
            continue
        radius_km = getattr(branch, "delivery_radius_km", 10.0)
        dist_km = haversine_km(
            customer_lat,
            customer_lon,
            branch.latitude,
            branch.longitude,
        )
        if dist_km <= radius_km:
            matches.append((branch, round(dist_km, 3)))

    matches.sort(key=lambda pair: pair[1])
    return matches

