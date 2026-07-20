from uuid import UUID
from datetime import date
from fastapi import HTTPException

from app.repositories.car_repository import SqlAlchemyCarRepository
from app.repositories.policy_repository import SqlAlchemyPolicyRepository
from app.api.schemas.validity_schemas import InsuranceValidityResponse

class ValidityService:
    def __init__(
        self,
        policy_repository: SqlAlchemyPolicyRepository,
        car_repository: SqlAlchemyCarRepository
    ):
        self.policy_repository = policy_repository
        self.car_repository = car_repository

    def check_validity(self, car_id: UUID, date_to_check: date) -> InsuranceValidityResponse:
        car = self.car_repository.get_by_id(car_id)
        if not car:
            raise HTTPException(status_code=404, detail="Car not found")

        is_valid = self.policy_repository.check_validity(car_id, date_to_check)

        return InsuranceValidityResponse(
            car_id=car_id,
            date=date_to_check,
            valid=is_valid
        )