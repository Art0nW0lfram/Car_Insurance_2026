from uuid import UUID
from fastapi import HTTPException

from app.api.schemas.history_schemas import HistoryPolicyItem, HistoryClaimItem
from app.repositories.car_repository.sqlalchemy_car_repository import SqlAlchemyCarRepository
from app.repositories.policy_repository.sqlalchemy_policy_repository import SqlAlchemyPolicyRepository
from app.repositories.claim_repository.sqlalchemy_claim_repository import SqlAlchemyClaimRepository

class HistoryService:
    def __init__(
        self,
        policy_repository: SqlAlchemyPolicyRepository,
        claim_repository: SqlAlchemyClaimRepository,
        car_repository: SqlAlchemyCarRepository
    ):
        self.policy_repository = policy_repository
        self.claim_repository = claim_repository
        self.car_repository = car_repository

    def get_history(self, car_id: UUID) -> list[HistoryPolicyItem | HistoryClaimItem]:
        # 1. Verificăm dacă mașina există
        car = self.car_repository.get_by_id(car_id)
        if not car:
            raise HTTPException(status_code=404, detail="Car not found")

        history_items = []

        # 2. Aducem polițele și le transformăm în schema Pydantic corespunzătoare
        policies = self.policy_repository.get_by_car_id(car_id)
        for policy in policies:
            history_items.append(
                HistoryPolicyItem(
                    policy_id=policy.id,
                    start_date=policy.start_date,
                    end_date=policy.end_date,
                    provider=policy.provider,
                    paid_amount=policy.paid_amount,
                    status=policy.status
                )
            )

        # 3. Aducem daunele și le transformăm în schema Pydantic corespunzătoare
        claims = self.claim_repository.get_by_car_id(car_id)
        for claim in claims:
            history_items.append(
                HistoryClaimItem(
                    claim_id=claim.id,
                    claim_date=claim.claim_date,
                    amount=claim.amount,
                    description=claim.description
                )
            )

        # 4. Sortăm cronologic lista combinată
        # Folosim startDate pentru polițe și claimDate pentru daune [cite: 252, 254]
        history_items.sort(
            key=lambda item: item.start_date if item.type == "POLICY" else item.claim_date
        )

        return history_items