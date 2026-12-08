from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field


class MenuItemVariantBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    price: Decimal = Field(..., gt=0, decimal_places=2)
    is_available: bool = True


class MenuItemVariantCreate(MenuItemVariantBase):
    pass


class MenuItemVariantUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    price: Decimal | None = Field(default=None, gt=0, decimal_places=2)
    is_available: bool | None = None


class MenuItemVariantResponse(MenuItemVariantBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    menu_item_id: int


class MenuItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=150)
    description: str | None = None
    category: str | None = Field(default=None, max_length=80)
    price: Decimal = Field(..., gt=0, decimal_places=2)
    is_available: bool = True


class MenuItemCreate(MenuItemBase):
    branch_id: int = Field(..., gt=0)
    variants: list[MenuItemVariantCreate] = Field(default_factory=list)


class MenuItemUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = None
    category: str | None = Field(default=None, max_length=80)
    price: Decimal | None = Field(default=None, gt=0, decimal_places=2)
    is_available: bool | None = None


class MenuItemResponse(MenuItemBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    variants: list[MenuItemVariantResponse] = []
