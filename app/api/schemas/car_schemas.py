from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from app.utils.enums.car_category import CarCategory

class CarCreate(BaseModel):
    vin: str = Field(
        ..., 
        min_length=17, 
        max_length=17, 
        pattern=r'^[A-Za-z0-9]+$',
        description="VIN must be exactly 17 alphanumeric characters"
    )
    make: str | None = Field(
        None, 
        min_length=1, 
        max_length=150,
        pattern=r'^[A-Za-z0-9]+( [A-Za-z0-9]+)*$'
    )
    model: str | None = Field(
        None, 
        min_length=1, 
        max_length=150,
        pattern=r'^[A-Za-z0-9]+( [A-Za-z0-9]+)*$'
    )
    year_of_manufacture: int
    power: int = Field(..., gt=0, le=500)
    cc: int = Field(..., gt=0, le=10000)
    category: CarCategory | None
    owner_id: UUID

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

class OwnerBasicInfo(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: UUID
    name: str
    email: str

class CarWithOwnerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: UUID
    vin: str
    make: str | None
    model: str | None
    year_of_manufacture: int = Field(alias="yearOfManufacture")
    power: int
    cc: int
    category: CarCategory | None
    owner: Optional[OwnerBasicInfo] = None