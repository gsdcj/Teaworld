from routers.auth import router as auth_router
from routers.branches import router as branches_router
from routers.menu import router as menu_router
from routers.orders import router as orders_router

__all__ = [
    "auth_router",
    "branches_router",
    "menu_router",
    "orders_router",
]

