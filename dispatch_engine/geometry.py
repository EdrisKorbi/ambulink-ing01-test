"""Distance and travel-time helpers (fictional flat-grid coordinates)."""

from math import hypot

AVG_SPEED_KMH = 40.0  # average ambulance speed in city traffic


def distance(ax: float, ay: float, bx: float, by: float) -> float:
    """Euclidean distance in km."""
    return hypot(ax - bx, ay - by)


def travel_time_minutes(dist_km: float) -> float:
    return (dist_km / AVG_SPEED_KMH) * 60.0
