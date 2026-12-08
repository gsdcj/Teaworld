from pydantic import BaseModel, ConfigDict, Field


class BranchBase(BaseModel):
    code: str | None = Field(default=None, max_length=40)
    name: str = Field(..., min_length=1, max_length=120)
    address: str = Field(..., min_length=1, max_length=255)
    phone: str | None = Field(default=None, max_length=30)
    latitude: float = Field(..., ge=-90.0, le=90.0)
    longitude: float = Field(..., ge=-180.0, le=180.0)
    delivery_radius_km: float = Field(default=10.0, gt=0.0)
    base_wait_minutes: int = Field(default=15, ge=1, le=240)
    is_active: bool = True


class BranchCreate(BranchBase):
    pass


class BranchUpdate(BaseModel):
    code: str | None = Field(default=None, max_length=40)
    name: str | None = Field(default=None, min_length=1, max_length=120)
    address: str | None = Field(default=None, min_length=1, max_length=255)
    phone: str | None = Field(default=None, max_length=30)
    latitude: float | None = Field(..., ge=-90.0, le=90.0) if False else Field(default=None, ge=-90.0, le=90.0)
    longitude: float | None = Field(default=None, ge=-180.0, le=180.0)
    delivery_radius_km: float | None = Field(default=None, gt=0.0)
    base_wait_minutes: int | None = Field(default=None, ge=1, le=240)
    is_active: bool | None = None


class BranchResponse(BranchBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    distance_km: float | None = None
