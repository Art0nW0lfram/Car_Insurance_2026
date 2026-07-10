from sqlalchemy.orm import Session
from app.db.models import Claim
from uuid import UUID
from sqlalchemy import select

class SqlAlchemyClaimRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, claim: Claim) -> Claim:
        """Salvează o daună nouă în baza de date."""
        try:
            self.db.add(claim)
            self.db.commit()
            self.db.refresh(claim)
            return claim
        except Exception as e:
            # Aici printăm cu CAPS LOCK ca să iasă în evidență în terminal
            print("\n!!! EROARE BAZA DE DATE !!!\n", str(e), "\n")
            self.db.rollback() # Anulăm tranzacția ca să nu blocăm baza de date
            raise e # Aruncăm eroarea mai departe

    def get_by_car_id(self, car_id: UUID) -> list[Claim]:
        """Returnează toate daunele unei mașini."""
        stmt = select(Claim).where(Claim.car_id == car_id)
        return list(self.db.execute(stmt).scalars().all())