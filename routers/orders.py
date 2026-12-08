from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from auth.security import ensure_branch_access, get_current_user, require_roles
from config.database import get_db
from models.order import Order, OrderStatus
from models.user import User, UserRole
from schemas.order import OrderCreate, OrderResponse, OrderStatusUpdate
from services.order import create_order, update_order_status

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
async def place_order(
    payload: OrderCreate,
    db: AsyncSession = Depends(get_db),
) -> Order:
    return await create_order(db=db, payload=payload)


@router.get("/", response_model=list[OrderResponse])
async def list_orders(
    branch_id: int | None = Query(default=None, gt=0),
    order_status: OrderStatus | None = Query(default=None, alias="status"),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[Order]:
    stmt = select(Order).options(selectinload(Order.items))

    if current_user.role == UserRole.MASTER_ADMIN:
        if branch_id is not None:
            stmt = stmt.where(Order.branch_id == branch_id)
    else:
        if current_user.branch_id is None:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Staff/branch user is not assigned to a branch",
            )
        if branch_id is not None and branch_id != current_user.branch_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied for this branch",
            )
        stmt = stmt.where(Order.branch_id == current_user.branch_id)

    if order_status is not None:
        stmt = stmt.where(Order.status == order_status)

    stmt = stmt.order_by(Order.id.desc())
    result = await db.execute(stmt)
    return list(result.scalars().all())


@router.get("/{order_id}", response_model=OrderResponse)
async def get_order(
    order_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Order:
    stmt = (
        select(Order)
        .options(selectinload(Order.items))
        .where(Order.id == order_id)
    )
    order = (await db.execute(stmt)).scalar_one_or_none()
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )

    ensure_branch_access(current_user, order.branch_id)
    return order


@router.patch("/{order_id}/status", response_model=OrderResponse)
async def patch_order_status(
    order_id: int,
    payload: OrderStatusUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(
        require_roles(UserRole.MASTER_ADMIN, UserRole.BRANCH_ADMIN, UserRole.STAFF)
    ),
) -> Order:
    stmt = (
        select(Order)
        .options(selectinload(Order.items))
        .where(Order.id == order_id)
    )
    order = (await db.execute(stmt)).scalar_one_or_none()
    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found",
        )

    ensure_branch_access(current_user, order.branch_id)
    return await update_order_status(db=db, order=order, new_status=payload.status)
