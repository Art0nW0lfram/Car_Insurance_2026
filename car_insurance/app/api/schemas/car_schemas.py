from uuid import UUID
from pydantic import BaseModel, ConfigDict
from app.api.schemas.owner_schemas import OwnerResponse
from app.utils.enums.car_category import CarCategory

class CarResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    vin: str
    make: str | None
    model: str | None
    year_of_manufacture: int
    power: int
    cc: int
    category: CarCategory | None

class CarWithOwnerResponse(CarResponse):
    """
    Schema used for GET /api/cars to return cars with their current owner information.
    Inherits fields from CarResponse and adds the owner details.
    """
    owner: OwnerResponse