from uuid import UUID
from datetime import date
from fastapi import HTTPException

from app.api.schemas.policy_schemas import PolicyCreate
from app.api.schemas.validity_schemas import InsuranceValidityResponse
from app.db.models import InsurancePolicy
from app.repositories.policy_repository.sqlalchemy_policy_repository import SqlAlchemyPolicyRepository
from app.repositories.car_repository.sqlalchemy_car_repository import SqlAlchemyCarRepository

class PolicyService:
    def __init__(
        self, 
        policy_repository: SqlAlchemyPolicyRepository,
        car_repository: SqlAlchemyCarRepository
    ):
        self.policy_repository = policy_repository
        self.car_repository = car_repository

    def create_policy(self, car_id: UUID, policy_data: PolicyCreate):
        # 1. Verificăm dacă mașina există (Cerința 5.3)
        car = self.car_repository.get_by_id(car_id)
        if not car:
            raise HTTPException(status_code=404, detail="Car not found")
        
        if self.policy_repository.has_overlapping_policies(
            car_id=car_id, 
            start_date=policy_data.start_date, 
            end_date=policy_data.end_date
        ):
            raise HTTPException(
                status_code=400, 
                detail="A policy already exists for this car in the specified date range"
            )

        # 2. Creăm modelul SQLAlchemy pe baza datelor validate de Pydantic
        policy = InsurancePolicy(
            car_id=car_id,
            provider=policy_data.provider,
            start_date=policy_data.start_date,
            end_date=policy_data.end_date,
            paid_amount=policy_data.paid_amount,
            status="ACTIVE"
        )

        # 3. Salvăm în baza de date
        return self.policy_repository.create(policy)

    def check_validity(self, car_id: UUID, check_date: date):
        # 1. Verificăm dacă mașina există (Cerința 5.4)
        car = self.car_repository.get_by_id(car_id)
        if not car:
            raise HTTPException(status_code=404, detail="Car not found")

        # 2. Interogăm baza de date pentru validitate
        is_valid = self.policy_repository.check_validity_on_date(car_id, check_date)

        # 3. Returnăm răspunsul în formatul cerut
        return InsuranceValidityResponse(
            car_id=car_id,
            date=check_date,
            valid=is_valid
        )
    
    def get_all_policies(self, status: str | None = None):
        return self.policy_repository.get_all(status_filter=status)

    def get_active_policy(self, car_id: UUID):
        policy = self.policy_repository.get_active_by_car_id(car_id)
        if not policy:
            raise HTTPException(status_code=404, detail="No active policy found for this car")
        return policy