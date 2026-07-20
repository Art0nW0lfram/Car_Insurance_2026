from uuid import UUID
from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, field_validator, Field

class ClaimCreate(BaseModel):
    claim_date: date
    
    description: str = Field(
        ..., 
        min_length=1, 
        max_length=2000,
        description="Description length must be between 1 and 2000 characters"
    )
    
    amount: Decimal = Field(
        ..., 
        gt=0, 
        le=1000000,
        description="Amount must be greater than 0 and less than or equal to 1,000,000"
    )

    @field_validator("claim_date")
    @classmethod
    def validate_claim_date(cls, claim_date: date) -> date:
        min_date = date(1900, 1, 1)
        if not (min_date <= claim_date <= date.today()):
            raise ValueError("Claim date must be between 1900-01-01 and today")
        return claim_date

class ClaimResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    car_id: UUID
    claim_date: date
    description: str
    amount: Decimal