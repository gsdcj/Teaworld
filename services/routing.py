import math
from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from config.settings import settings
from models.branch import Branch

EARTH_RADIUS_KM = 6371.0


@dataclass(frozen=True)
class BranchMatch:
    branch: Branch
    distance_km: float


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate great-circle distance in kilometers between two coordinates."""
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(d_phi / 2.0) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2.0) ** 2
    )
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return EARTH_RADIUS_KM * c


async def find_matching_branches(
    db: AsyncSession,
    delivery_latitude: float,
    delivery_longitude: float,
    max_radius_km: float | None = None,
) -> list[BranchMatch]:
    """Return active branches within range sorted by distance ascending."""
    fallback_radius = (
        settings.MAX_DELIVERY_RADIUS_KM if max_radius_km is None else max_radius_km
    )

    result = await db.execute(select(Branch).where(Branch.is_active.is_(True)))
    active_branches = list(result.scalars().all())
    if not active_branches:
        return []

    matches: list[BranchMatch] = []
    for branch in active_branches:
        branch_radius = getattr(branch, "delivery_radius_km", None)
        allowed_radius = (
            float(branch_radius) if branch_radius is not None else float(fallback_radius)
        )
        dist = haversine_km(
            delivery_latitude,
            delivery_longitude,
            branch.latitude,
            branch.longitude,
        )
        if dist <= allowed_radius:
            matches.append(BranchMatch(branch=branch, distance_km=round(dist, 3)))

    matches.sort(key=lambda m: m.distance_km)
    return matches


async def find_nearest_branch(
    db: AsyncSession,
    delivery_latitude: float,
    delivery_longitude: float,
    max_radius_km: float | None = None,
) -> BranchMatch | None:
    """Return the closest active branch within range, or None if none qualify."""
    matches = await find_matching_branches(
        db=db,
        delivery_latitude=delivery_latitude,
        delivery_longitude=delivery_longitude,
        max_radius_km=max_radius_km,
    )
    return matches[0] if matches else None
