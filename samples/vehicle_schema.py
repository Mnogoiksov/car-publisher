"""Original VehicleBase excerpt; enum imports refer to the private project."""
from pydantic import BaseModel, Field, field_validator
from models import TitleStatus, VehicleStatus

class VehicleBase(BaseModel):
    vin: str | None = Field(default=None, max_length=17)
    year: int = Field(ge=1886, le=2200)
    make: str = Field(min_length=1, max_length=80)
    model: str = Field(min_length=1, max_length=80)
    trim: str | None = Field(default=None, max_length=120)
    mileage: int = Field(ge=0)
    price: float = Field(ge=0)
    exterior_color: str | None = Field(default=None, max_length=80)
    interior_color: str | None = Field(default=None, max_length=80)
    engine: str | None = Field(default=None, max_length=120)
    transmission: str | None = Field(default=None, max_length=120)
    drivetrain: str | None = Field(default=None, max_length=80)
    title_status: TitleStatus = TitleStatus.CLEAN
    location: str | None = Field(default=None, max_length=160)
    description: str = Field(default="", max_length=20_000)
    status: VehicleStatus = VehicleStatus.DRAFT

    @field_validator("vin")
    @classmethod
    def normalize_vin(cls, value: str | None) -> str | None:
        normalized = value.strip().upper() if value else None
        return normalized or None

    @field_validator("make", "model")
    @classmethod
    def strip_required_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("must not be blank")
        return value
