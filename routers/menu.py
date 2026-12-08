from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from auth.security import ensure_branch_access, get_current_user, require_roles
from config.database import get_db
from models.branch import Branch
from models.menu import MenuItem, MenuItemVariant
from models.user import User, UserRole
from schemas.menu import (
    MenuItemCreate,
    MenuItemResponse,
    MenuItemUpdate,
    MenuItemVariantCreate,
    MenuItemVariantResponse,
    MenuItemVariantUpdate,
)

router = APIRouter(prefix="/menu", tags=["Menu"])


@router.get("/", response_model=list[MenuItemResponse])
async def list_menu_items(
    branch_id: int | None = Query(default=None, gt=0),
    only_available: bool = Query(default=False),
    db: AsyncSession = Depends(get_db),
) -> list[MenuItem]:
    stmt = select(MenuItem).options(selectinload(MenuItem.variants))
    if branch_id is not None:
        stmt = stmt.where(MenuItem.branch_id == branch_id)
    if only_available:
        stmt = stmt.where(MenuItem.is_available.is_(True))
    stmt = stmt.order_by(MenuItem.id)
    result = await db.execute(stmt)
    return list(result.scalars().all())


@router.get("/items/{item_id}", response_model=MenuItemResponse)
async def get_menu_item(
    item_id: int,
    db: AsyncSession = Depends(get_db),
) -> MenuItem:
    stmt = (
        select(MenuItem)
        .options(selectinload(MenuItem.variants))
        .where(MenuItem.id == item_id)
    )
    item = (await db.execute(stmt)).scalar_one_or_none()
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found",
        )
    return item


@router.post(
    "/items",
    response_model=MenuItemResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_menu_item(
    payload: MenuItemCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.MASTER_ADMIN, UserRole.BRANCH_ADMIN)),
) -> MenuItem:
    ensure_branch_access(current_user, payload.branch_id)

    branch_stmt = select(Branch).where(Branch.id == payload.branch_id)
    if (await db.execute(branch_stmt)).scalar_one_or_none() is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Target branch not found",
        )

    variants = [
        MenuItemVariant(
            name=v.name,
            price=v.price,
            is_available=v.is_available,
        )
        for v in payload.variants
    ]

    item = MenuItem(
        branch_id=payload.branch_id,
        name=payload.name,
        description=payload.description,
        category=payload.category,
        price=payload.price,
        is_available=payload.is_available,
        variants=variants,
    )
    db.add(item)
    await db.commit()

    created_stmt = (
        select(MenuItem)
        .options(selectinload(MenuItem.variants))
        .where(MenuItem.id == item.id)
    )
    return (await db.execute(created_stmt)).scalar_one()


@router.patch("/items/{item_id}", response_model=MenuItemResponse)
async def update_menu_item(
    item_id: int,
    payload: MenuItemUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.MASTER_ADMIN, UserRole.BRANCH_ADMIN)),
) -> MenuItem:
    stmt = (
        select(MenuItem)
        .options(selectinload(MenuItem.variants))
        .where(MenuItem.id == item_id)
    )
    item = (await db.execute(stmt)).scalar_one_or_none()
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found",
        )

    ensure_branch_access(current_user, item.branch_id)

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(item, field, value)

    await db.commit()
    await db.refresh(item)
    return item


@router.post(
    "/items/{item_id}/variants",
    response_model=MenuItemVariantResponse,
    status_code=status.HTTP_201_CREATED,
)
async def add_menu_item_variant(
    item_id: int,
    payload: MenuItemVariantCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.MASTER_ADMIN, UserRole.BRANCH_ADMIN)),
) -> MenuItemVariant:
    stmt = select(MenuItem).where(MenuItem.id == item_id)
    item = (await db.execute(stmt)).scalar_one_or_none()
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found",
        )

    ensure_branch_access(current_user, item.branch_id)

    variant = MenuItemVariant(
        menu_item_id=item.id,
        name=payload.name,
        price=payload.price,
        is_available=payload.is_available,
    )
    db.add(variant)
    await db.commit()
    await db.refresh(variant)
    return variant


@router.patch("/variants/{variant_id}", response_model=MenuItemVariantResponse)
async def update_menu_item_variant(
    variant_id: int,
    payload: MenuItemVariantUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_roles(UserRole.MASTER_ADMIN, UserRole.BRANCH_ADMIN)),
) -> MenuItemVariant:
    stmt = (
        select(MenuItemVariant)
        .options(selectinload(MenuItemVariant.menu_item))
        .where(MenuItemVariant.id == variant_id)
    )
    variant = (await db.execute(stmt)).scalar_one_or_none()
    if variant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item variant not found",
        )

    if variant.menu_item is not None:
        ensure_branch_access(current_user, variant.menu_item.branch_id)

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(variant, field, value)

    await db.commit()
    await db.refresh(variant)
    return variant
