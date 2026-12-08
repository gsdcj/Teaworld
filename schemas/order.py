from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from models.order import OrderStatus, OrderType


class OrderItemCreate(BaseModel):
    menu_item_id: int = Field(..., gt=0)
    variant_id: int | None = Field(default=None, gt=0)
    quantity: int = Field(default=1, ge=1, le=100)


class OrderItemResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    order_id: int
    menu_item_id: int | None
    variant_id: int | None
    item_name: str
    variant_name: str | None
    unit_price: Decimal
    quantity: int


class OrderCreate(BaseModel):
    order_type: OrderType = OrderType.DELIVERY
    branch_id: int | None = Field(default=None, gt=0)
    customer_name: str = Field(..., min_length=1, max_length=120)
    customer_phone: str = Field(..., min_length=4, max_length=40)
    delivery_address: str | None = Field(default=None, min_length=3, max_length=255)
    delivery_latitude: float | None = Field(default=None, ge=-90.0, le=90.0)
    delivery_longitude: float | None = Field(default=None, ge=-180.0, le=180.0)
    items: list[OrderItemCreate] = Field(..., min_length=1)

    @model_validator(mode="after")
    def validate_order_mode_fields(self) -> "OrderCreate":
        if self.order_type == OrderType.DELIVERY:
            if not self.delivery_address:
                raise ValueError("delivery_address is required for delivery orders")
            if self.delivery_latitude is None or self.delivery_longitude is None:
                raise ValueError(
                    "delivery_latitude and delivery_longitude are required for delivery orders"
                )
        elif self.order_type == OrderType.IN_HOTEL:
            if self.branch_id is None:
                raise ValueError("branch_id is required for in_hotel orders")
        return self


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


class OrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    order_type: OrderType
    estimated_wait_minutes: int
    customer_name: str
    customer_phone: str
    delivery_address: str | None
    delivery_latitude: float | None
    delivery_longitude: float | None
    status: OrderStatus
    total_amount: Decimal
    created_at: datetime
    items: list[OrderItemResponse] = []
