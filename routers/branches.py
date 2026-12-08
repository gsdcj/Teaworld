from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from auth.security import require_roles
from config.database import get_db
from models.branch import Branch
from models.user import UserRole
from schemas.branch import BranchCreate, BranchResponse, BranchUpdate
from services.routing import find_matching_branches

router = APIRouter(prefix="/branches", tags=["Branches"])


@router.get("/", response_model=list[BranchResponse])
async def list_branches(
    only_active: bool = Query(default=True),
    db: AsyncSession = Depends(get_db),
) -> list[Branch]:
    stmt = select(Branch)
    if only_active:
        stmt = stmt.where(Branch.is_active.is_(True))
    stmt = stmt.order_by(Branch.id)
    result = await db.execute(stmt)
    return list(result.scalars().all())


@router.get("/nearby", response_model=list[BranchResponse])
async def get_nearby_branches(
    lat: float = Query(..., ge=-90.0, le=90.0),
    lon: float = Query(..., ge=-180.0, le=180.0),
    db: AsyncSession = Depends(get_db),
) -> list[Branch]:
    matches = await find_matching_branches(
        db=db,
        delivery_latitude=lat,
        delivery_longitude=lon,
    )
    if not matches:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No active branch within delivery range for this location",
        )

    nearby: list[Branch] = []
    for match in matches:
        setattr(match.branch, "distance_km", match.distance_km)
        nearby.append(match.branch)
    return nearby


@router.get("/{branch_id}", response_model=BranchResponse)
async def get_branch(
    branch_id: int,
    db: AsyncSession = Depends(get_db),
) -> Branch:
    stmt = select(Branch).where(Branch.id == branch_id)
    branch = (await db.execute(stmt)).scalar_one_or_none()
    if branch is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Branch not found",
        )
    return branch


@router.post(
    "/",
    response_model=BranchResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_roles(UserRole.MASTER_ADMIN))],
)
async def create_branch(
    payload: BranchCreate,
    db: AsyncSession = Depends(get_db),
) -> Branch:
    branch = Branch(**payload.model_dump())
    db.add(branch)
    await db.commit()
    await db.refresh(branch)
    return branch


@router.patch(
    "/{branch_id}",
    response_model=BranchResponse,
    dependencies=[Depends(require_roles(UserRole.MASTER_ADMIN))],
)
async def update_branch(
    branch_id: int,
    payload: BranchUpdate,
    db: AsyncSession = Depends(get_db),
) -> Branch:
    stmt = select(Branch).where(Branch.id == branch_id)
    branch = (await db.execute(stmt)).scalar_one_or_none()
    if branch is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Branch not found",
        )

    updates = payload.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(branch, field, value)

    await db.commit()
    await db.refresh(branch)
    return branch
