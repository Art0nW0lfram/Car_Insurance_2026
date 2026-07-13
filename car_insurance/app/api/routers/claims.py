from uuid import UUID
from fastapi import APIRouter, Depends, status

from app.api.deps import get_claim_service
from app.services.claim_service import ClaimService
from app.api.schemas.claim_schemas import ClaimCreate, ClaimResponse

claims_router = APIRouter(prefix="/api/cars", tags=["Claims"])

@claims_router.post("/{car_id}/claims", response_model=ClaimResponse, status_code=status.HTTP_201_CREATED)
def create_claim(
    car_id: UUID,
    claim_data: ClaimCreate,
    claim_service: ClaimService = Depends(get_claim_service)
):
    """Register a new claim for a specific car."""
    return claim_service.create_claim(car_id=car_id, claim_data=claim_data)