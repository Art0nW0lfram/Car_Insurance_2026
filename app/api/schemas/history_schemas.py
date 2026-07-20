from uuid import UUID
from datetime import date
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, ConfigDict

class HistoryPolicyItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    type: Literal["POLICY"] = "POLICY"
    policy_id: UUID
    start_date: date
    end_date: date
    provider: str | None
    paid_amount: Decimal
    status: str

class HistoryClaimItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    type: Literal["CLAIM"] = "CLAIM"
    claim_id: UUID
    claim_date: date
    amount: Decimal
    description: str

HistoryResponse = list[HistoryPolicyItem | HistoryClaimItem]