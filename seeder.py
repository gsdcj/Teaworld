import asyncio
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from config.database import AsyncSessionLocal, init_db
from auth.security import hash_password
from models import Branch, User, MenuItem, MenuItemVariant
from scripts.branches_seed import BRANCH_SEED, MASTER_ADMIN_SEED
from scripts.menu_seed import MENU_SEED


async def seed_data(session: AsyncSession) -> None:
    print("Seeding branches...")
    branches_by_code: dict[str, Branch] = {}

    for b_data in BRANCH_SEED:
        result = await session.execute(
            select(Branch).where(Branch.code == b_data["code"])
        )
        branch = result.scalar_one_or_none()

        if branch is None:
            branch = Branch(
                code=b_data["code"],
                name=b_data["name"],
                address=b_data["address"],
                phone=b_data["phone"],
                latitude=b_data["latitude"],
                longitude=b_data["longitude"],
                delivery_radius_km=b_data["delivery_radius_km"],
                is_active=b_data["is_active"],
            )
            session.add(branch)
            await session.flush()

        branches_by_code[b_data["code"]] = branch

    primary_branch = branches_by_code.get("TW-LUSAIL-203") or next(
        iter(branches_by_code.values()), None
    )

    print("Seeding master admin...")
    admin_result = await session.execute(
        select(User).where(User.email == MASTER_ADMIN_SEED["email"])
    )
    if admin_result.scalar_one_or_none() is None:
        admin = User(
            full_name=MASTER_ADMIN_SEED["name"],
            #phone=MASTER_ADMIN_SEED["phone"],
            email=MASTER_ADMIN_SEED["email"],
            hashed_password=hash_password(MASTER_ADMIN_SEED["password_plain"]),
            role=MASTER_ADMIN_SEED["role"],
            branch_id=primary_branch.id if primary_branch else None,
            is_active=True,
        )
        session.add(admin)

    print("Seeding menu items and variants...")
    for m_data in MENU_SEED:
        existing_item = (
            await session.execute(
                select(MenuItem).where(
                    MenuItem.name == m_data["name"],
                    MenuItem.category == m_data["category"],
                )
            )
        ).scalar_one_or_none()

        if existing_item is None:
            item = MenuItem(
                branch_id=primary_branch.id if primary_branch else None,
                name=m_data["name"],
                description="",
                category=m_data["category"],
                price=m_data["variants"][0]["price"],
                is_available=True,
            )
            session.add(item)
            await session.flush()

            for v_data in m_data["variants"]:
                variant = MenuItemVariant(
                    menu_item_id=item.id,
                    name=v_data["name"],
                    price=v_data["price"],
                    is_available=True,
                )
                session.add(variant)

    await session.commit()
    print("Database seeded successfully.")


async def main() -> None:
    await init_db()
    async with AsyncSessionLocal() as session:
        await seed_data(session)


if __name__ == "__main__":
    asyncio.run(main())

