from uuid import UUID
from datetime import date
from pydantic import BaseModel

class InsuranceValidityResponse(BaseModel):
    car_id: UUID
    date: date
    valid: bool