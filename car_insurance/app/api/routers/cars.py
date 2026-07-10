from uuid import UUID
from datetime import date
from fastapi import APIRouter, Depends, Query, status

from app.api.deps import (
    get_car_service, 
    get_policy_service, 
    get_claim_service, 
    get_history_service
)
from app.services.car_service import CarService
from app.services.policy_service import PolicyService
from app.services.claim_service import ClaimService
from app.services.history_service import HistoryService

from app.api.responses import error_responses
from app.api.schemas.car_schemas import CarWithOwnerResponse
from app.api.schemas.policy_schemas import PolicyCreate, PolicyResponse
from app.api.schemas.claim_schemas import ClaimCreate, ClaimResponse
from app.api.schemas.validity_schemas import InsuranceValidityResponse
from app.api.schemas.history_schemas import HistoryResponse

cars_router = APIRouter(prefix="/api/cars", tags=["Cars"])


@cars_router.get(
    "/cars-categories",
    response_model=list[str],
    summary="Get car categories",
    description="Returns the available car categories.",
)
def get_car_categories(car_service: CarService = Depends(get_car_service)) -> list[str]:
    return car_service.get_categories()


# --- 5.2 List Cars with Owners ---
@cars_router.get(
    "",
    response_model=list[CarWithOwnerResponse],
    summary="List Cars with Owners",
    description="Return all cars with their current owner information.",
    responses=error_responses(500),
)
def get_cars(car_service: CarService = Depends(get_car_service)):
    return car_service.get_all_cars_with_owners()


# --- 5.3 Create an Insurance Policy ---
@cars_router.post(
    "/{car_id}/policies",
    response_model=PolicyResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create an Insurance Policy",
    description="Create a new insurance policy for an existing car.",
    responses=error_responses(400, 404, 500),
)
def create_policy(
    car_id: UUID,
    policy_data: PolicyCreate,
    policy_service: PolicyService = Depends(get_policy_service),
):
    return policy_service.create_policy(car_id, policy_data)


# --- 5.4 Check Insurance Validity ---
@cars_router.get(
    "/{car_id}/insurance-valid",
    response_model=InsuranceValidityResponse,
    summary="Check Insurance Validity",
    description="Check whether a car has at least one valid insurance policy on a given date.",
    responses=error_responses(400, 404, 500),
)
def check_insurance_validity(
    car_id: UUID,
    date: date = Query(
        ..., 
        description="The date to check in YYYY-MM-DD format. Must be between 1900 and 2100."
    ),
    policy_service: PolicyService = Depends(get_policy_service),
):
    # Validare suplimentară pentru parametrul din URL cerută de Punctul 5.4
    if not (1900 <= date.year <= 2100):
        from fastapi import HTTPException
        raise HTTPException(status_code=400, detail="The date should be a realistic year, between 1900 and 2100.")
        
    return policy_service.check_validity(car_id, date)


# --- 5.5 Register a Claim ---
@cars_router.post(
    "/{car_id}/claims",
    response_model=ClaimResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a Claim",
    description="Create a new claim for an existing car.",
    responses=error_responses(400, 404, 500),
)
def register_claim(
    car_id: UUID,
    claim_data: ClaimCreate,
    claim_service: ClaimService = Depends(get_claim_service),
):
    return claim_service.create_claim(car_id, claim_data)


# --- 5.6 Retrieve Car History ---
@cars_router.get(
    "/{car_id}/history",
    response_model=HistoryResponse,
    summary="Retrieve Car History",
    description="Return all insurance policies and claims for a car, ordered by date.",
    responses=error_responses(404, 500),
)
def get_car_history(
    car_id: UUID,
    history_service: HistoryService = Depends(get_history_service),
):
    return history_service.get_history(car_id)