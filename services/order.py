from decimal import Decimal

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from models.branch import Branch
from models.menu import MenuItem, MenuItemVariant
from models.order import Order, OrderItem, OrderStatus, OrderType
from schemas.order import OrderCreate
from services.routing import find_nearest_branch

ALLOWED_STATUS_TRANSITIONS: dict[OrderStatus, set[OrderStatus]] = {
    OrderStatus.PENDING: {OrderStatus.CONFIRMED, OrderStatus.CANCELLED},
    OrderStatus.CONFIRMED: {OrderStatus.PREPARING, OrderStatus.CANCELLED},
    OrderStatus.PREPARING: {OrderStatus.OUT_FOR_DELIVERY, OrderStatus.CANCELLED},
    OrderStatus.OUT_FOR_DELIVERY: {OrderStatus.DELIVERED},
    OrderStatus.DELIVERED: set(),
    OrderStatus.CANCELLED: set(),
}


async def _resolve_branch_for_order(
    db: AsyncSession,
    payload: OrderCreate,
) -> Branch:
    """Resolve branch from delivery coordinates or explicit branch_id for in-hotel orders."""
    if payload.order_type == OrderType.IN_HOTEL:
        if payload.branch_id is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="branch_id is required for in_hotel orders",
            )
        stmt = select(Branch).where(
            Branch.id == payload.branch_id,
            Branch.is_active.is_(True),
        )
        branch = (await db.execute(stmt)).scalar_one_or_none()
        if branch is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Active branch {payload.branch_id} not found",
            )
        return branch

    if payload.delivery_latitude is None or payload.delivery_longitude is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="delivery_latitude and delivery_longitude are required for delivery orders",
        )

    match = await find_nearest_branch(
        db=db,
        delivery_latitude=payload.delivery_latitude,
        delivery_longitude=payload.delivery_longitude,
    )
    if match is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No active branch within delivery range for this location",
        )
    return match.branch


async def create_order(db: AsyncSession, payload: OrderCreate) -> Order:
    """Resolve branch by order_type, validate items/variants, apply static wait time, and persist."""
    branch = await _resolve_branch_for_order(db=db, payload=payload)
    order_items: list[OrderItem] = []
    total_amount = Decimal("0.00")

    for req_item in payload.items:
        stmt = (
            select(MenuItem)
            .options(selectinload(MenuItem.variants))
            .where(
                MenuItem.id == req_item.menu_item_id,
                MenuItem.branch_id == branch.id,
            )
        )
        res = await db.execute(stmt)
        menu_item = res.scalar_one_or_none()

        if menu_item is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Menu item {req_item.menu_item_id} not found for branch {branch.id}",
            )
        if not menu_item.is_available:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Menu item '{menu_item.name}' is currently unavailable",
            )

        variant_id: int | None = None
        variant_name: str | None = None
        unit_price = Decimal(str(menu_item.price))

        if req_item.variant_id is not None:
            variant = next(
                (v for v in menu_item.variants if v.id == req_item.variant_id),
                None,
            )
            if variant is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Variant {req_item.variant_id} not found for item '{menu_item.name}'",
                )
            if not variant.is_available:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Variant '{variant.name}' for '{menu_item.name}' is currently unavailable",
                )
            variant_id = variant.id
            variant_name = variant.name
            unit_price = Decimal(str(variant.price))

        line_total = unit_price * req_item.quantity
        total_amount += line_total

        order_items.append(
            OrderItem(
                menu_item_id=menu_item.id,
                variant_id=variant_id,
                item_name=menu_item.name,
                variant_name=variant_name,
                unit_price=unit_price,
                quantity=req_item.quantity,
            )
        )

    # Static wait time set by branch admin; falls back to 15 if column isn't set yet
    base_wait = getattr(branch, "wait_time_minutes", None)
    estimated_wait_minutes = int(base_wait) if base_wait is not None else 15

    order = Order(
        branch_id=branch.id,
        order_type=payload.order_type,
        estimated_wait_minutes=estimated_wait_minutes,
        customer_name=payload.customer_name,
        customer_phone=payload.customer_phone,
        delivery_address=payload.delivery_address,
        delivery_latitude=payload.delivery_latitude,
        delivery_longitude=payload.delivery_longitude,
        status=OrderStatus.PENDING,
        total_amount=total_amount,
        items=order_items,
    )

    db.add(order)
    await db.commit()

    created_stmt = (
        select(Order)
        .options(selectinload(Order.items))
        .where(Order.id == order.id)
    )
    created_res = await db.execute(created_stmt)
    return created_res.scalar_one()


async def update_order_status(
    db: AsyncSession,
    order: Order,
    new_status: OrderStatus,
) -> Order:
    """Transition order status if allowed by the workflow rules."""
    if new_status == order.status:
        return order

    allowed = ALLOWED_STATUS_TRANSITIONS.get(order.status, set())
    if new_status not in allowed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot transition order from '{order.status.value}' to '{new_status.value}'",
        )

    order.status = new_status
    await db.commit()
    await db.refresh(order)
    return order

