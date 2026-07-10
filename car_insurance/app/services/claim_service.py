from uuid import UUID
from fastapi import HTTPException

from app.api.schemas.claim_schemas import ClaimCreate
from app.db.models import Claim
from app.repositories.claim_repository.sqlalchemy_claim_repository import SqlAlchemyClaimRepository
from app.repositories.car_repository.sqlalchemy_car_repository import SqlAlchemyCarRepository

class ClaimService:
    def __init__(
        self, 
        claim_repository: SqlAlchemyClaimRepository,
        car_repository: SqlAlchemyCarRepository
    ):
        self.claim_repository = claim_repository
        self.car_repository = car_repository

    def create_claim(self, car_id: UUID, claim_data: ClaimCreate):
        # 1. Verificăm dacă mașina există conform cerinței (Rules: carId must belong to an existing car)
        car = self.car_repository.get_by_id(car_id)
        if not car:
            raise HTTPException(status_code=404, detail="Car not found")

        # 2. Creăm modelul SQLAlchemy pe baza datelor din Request Body
        claim = Claim(
            car_id=car_id,
            claim_date=claim_data.claim_date,
            description=claim_data.description,
            amount=claim_data.amount
        )

        # 3. Salvăm dauna și returnăm răspunsul (Status: 201 Created gestionat de router)
        return self.claim_repository.create(claim)