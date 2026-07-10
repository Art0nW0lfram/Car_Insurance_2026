import re
from uuid import UUID
from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, field_validator, model_validator
from fastapi import HTTPException

# The provider must contain only letters and numbers and be separated only by one space
_PROVIDER_PATTERN = re.compile(r"^[A-Za-z0-9]+(?: [A-Za-z0-9]+)*$")

class PolicyCreate(BaseModel):
    provider: str | None = None
    start_date: date
    end_date: date
    paid_amount: Decimal

    @field_validator("provider")
    @classmethod
    def validate_provider(cls, provider: str | None) -> str | None:
        if provider is not None:
            if not (1 <= len(provider) <= 100):
                raise ValueError("Provider must be between 1 and 100 characters")
            if not _PROVIDER_PATTERN.fullmatch(provider):
                raise ValueError("Provider must contain only letters and numbers separated by a single space")
        return provider

    @field_validator("paid_amount")
    @classmethod
    def validate_paid_amount(cls, amount: Decimal) -> Decimal:
        if not (0 < amount <= 1000000):
            raise ValueError("Paid amount must be greater than 0 and less than or equal to 1,000,000")
        return amount

    @model_validator(mode="after")
    def validate_dates(self) -> "PolicyCreate":
        # 1900 <= startDate, endDate <= 2100
        min_date = date(1900, 1, 1)
        max_date = date(2100, 12, 31)

        if not (min_date <= self.start_date <= max_date):
            raise ValueError("Start date must be between 1900-01-01 and 2100-12-31")
        if not (min_date <= self.end_date <= max_date):
            raise ValueError("End date must be between 1900-01-01 and 2100-12-31")
            
        # endDate >= startDate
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