from uuid import UUID
from datetime import date
from typing import List
from fastapi import APIRouter, Depends, Query, status, HTTPException
from typing import List, Optional

from app.api.deps import (
    get_car_service, 
    get_policy_service,
    get_validity_service
)
from app.services.car_service import CarService
from app.services.policy_service import PolicyService
from app.services.validity_service import ValidityService

from app.api.responses import error_responses
from app.api.schemas.car_schemas import (
    CarCreate,
    CarResponse,
    CarWithOwnerResponse
)
from app.api.schemas.policy_schemas import PolicyCreate, PolicyResponse
from app.api.schemas.validity_schemas import InsuranceValidityResponse

cars_router = APIRouter(prefix="/api/cars", tags=["Cars"])

@cars_router.get(
    "/cars-categories",
    response_model=list[str],
    summary="Get car categories",
    description="Returns the available car categories.",
)
def get_car_categories(car_service: CarService = Depends(get_car_service)) -> list[str]:
    return car_service.get_categories()

@cars_router.get("", response_model=List[CarWithOwnerResponse])
def get_cars_with_owners(
    owner_id: Optional[UUID] = None,
    car_service: CarService = Depends(get_car_service)
):
    return car_service.get_all_cars_with_owners(owner_id=owner_id)

@cars_router.post("", status_code=status.HTTP_201_CREATED, response_model=CarResponse)
def create_car(
    car_in: CarCreate,
    car_service: CarService = Depends(get_car_service)
):
    """Create a car."""
    return car_service.create_car(car_in)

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

@cars_router.get(
    "/{car_id}/insurance-valid",
    response_model=InsuranceValidityResponse,
    summary="Check Insurance Validity",
    description="Check whether a car has at least one valid insurance policy on a given date.",
    responses=error_responses(400, 404, 500),
)
def check_insurance_validity(
    car_id: UUID,
    date: date = Query(..., description="The date to check in YYYY-MM-DD format. Must be between 1900 and 2100."),
    validity_service: ValidityService = Depends(get_validity_service),
):
    if not (1900 <= date.year <= 2100):
        raise HTTPException(status_code=400, detail="The date should be a realistic year, between 1900 and 2100.")
        
    return validity_service.check_validity(car_id, date)

@cars_router.delete(
    "/{car_id}", 
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a car",
    description="Delete an existing car by its ID."
)
def delete_car(
    car_id: UUID,
    car_service: CarService = Depends(get_car_service)
):
    car_service.delete_car(car_id)

@cars_router.get(
    "/{car_id}", 
    response_model=CarResponse,
    summary="Get car details",
    description="Get details about 1 car."
)
def get_car(
    car_id: UUID,
    car_service: CarService = Depends(get_car_service)
):
    return car_service.get_car_by_id(car_id)