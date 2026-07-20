from uuid import UUID
from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, model_validator

class PolicyCreate(BaseModel):
    provider: str | None = Field(
        None, 
        min_length=1, 
        max_length=150, 
        pattern=r'^[A-Za-z0-9]+( [A-Za-z0-9]+)*$',
        description="Only letters, numbers, and a single space between words"
    )
    start_date: date
    end_date: date
    
    paid_amount: Decimal = Field(
        ..., 
        gt=0, 
        le=1000000,
        description="Paid amount must be > 0 and <= 1,000,000"
    )

    @model_validator(mode="after")
    def validate_dates(self) -> "PolicyCreate":
        min_date = date(1900, 1, 1)
        max_date = date(2100, 12, 31)

        if not (min_date <= self.start_date <= max_date):
            raise ValueError("Start date must be between 1900-01-01 and 2100-12-31")
        if not (min_date <= self.end_date <= max_date):
            raise ValueError("End date must be between 1900-01-01 and 2100-12-31")
            
        if self.end_date < self.start_date:
            raise ValueError("endDate must be greater than or equal to startDate")
            
        return self

class PolicyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    car_id: UUID
    provider: str | None
    start_date: date
    end_date: date
    paid_amount: Decimal
    status: str