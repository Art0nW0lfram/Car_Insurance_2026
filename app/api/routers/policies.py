from uuid import UUID
from fastapi import APIRouter, Depends, Query

from app.api.deps import get_policy_service
from app.services.policy_service import PolicyService
from app.api.schemas.policy_schemas import PolicyResponse

policies_router = APIRouter(prefix="/api/policies", tags=["Policies"])

@policies_router.get("/active-policy", response_model=PolicyResponse)
def get_active_policy(
    car_id: UUID = Query(..., description="ID-ul mașinii"),
    policy_service: PolicyService = Depends(get_policy_service)
):
    """Gets the current active policy for a car."""
    return policy_service.get_active_policy(car_id=car_id)

@policies_router.get("", response_model=list[PolicyResponse])
def get_all_policies(
    status: str | None = Query(None, description="Filter on status (e.g., ACTIVE, EXPIRED)"),
    policy_service: PolicyService = Depends(get_policy_service)
):
    """Get all policies (+- filters)"""
    return policy_service.get_all_policies(status=status)