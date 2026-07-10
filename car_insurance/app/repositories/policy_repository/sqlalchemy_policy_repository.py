from uuid import UUID
from datetime import date
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db.models import InsurancePolicy

class SqlAlchemyPolicyRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, policy: InsurancePolicy) -> InsurancePolicy:
        """Salvează o poliță nouă în baza de date."""
        self.db.add(policy)
        self.db.commit()
        self.db.refresh(policy)
        return policy

    def check_validity_on_date(self, car_id: UUID, check_date: date) -> bool:
        """
        Verifică dacă există cel puțin o poliță activă pentru o mașină la o dată specifică,
        conform regulii: start_date <= date <= end_date.
        """
        stmt = select(InsurancePolicy).where(
            InsurancePolicy.car_id == car_id,
            InsurancePolicy.start_date <= check_date,
            InsurancePolicy.end_date >= check_date
        )
        # Dacă găsim cel puțin o înregistrare, returnează True
        result = self.db.execute(stmt).scalars().first()
        return result is not None
    
    def get_by_car_id(self, car_id: UUID) -> list[InsurancePolicy]:
        """Returnează toate polițele unei mașini."""
        stmt = select(InsurancePolicy).where(InsurancePolicy.car_id == car_id)
        return list(self.db.execute(stmt).scalars().all())
    
    def has_overlapping_policies(self, car_id: UUID, start_date: date, end_date: date) -> bool:
        """
        Verifică dacă există deja o poliță pentru această mașină 
        care se suprapune cu intervalul de date dorit.
        Două perioade (Start1, End1) și (Start2, End2) se suprapun dacă:
        Start1 <= End2 ȘI Start2 <= End1.
        """
        stmt = select(InsurancePolicy).where(
            InsurancePolicy.car_id == car_id,
            InsurancePolicy.start_date <= end_date,
            InsurancePolicy.end_date >= start_date
        )
        
        result = self.db.execute(stmt).scalars().first()
        return result is not None