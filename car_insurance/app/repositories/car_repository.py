from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload
from app.db.models import Car
from uuid import UUID

class SqlAlchemyCarRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all_with_owners(self) -> list[Car]:
        """
        Extrage toate mașinile din baza de date și face JOIN (joinedload) 
        cu tabelul owners pentru a aduce și datele proprietarului într-un singur query.
        """
        stmt = select(Car).options(joinedload(Car.owner))
        result = self.db.execute(stmt)
        return list(result.scalars().all())
    
    def get_by_id(self, car_id: UUID) -> Car | None:
        """Caută o mașină după ID-ul ei unic."""
        stmt = select(Car).where(Car.id == car_id)
        return self.db.execute(stmt).scalars().first()
    
    def create(self, car: Car) -> Car:
        self.db.add(car)
        self.db.commit()
        self.db.refresh(car)
        return car
    
    def delete(self, car_id: str) -> bool:
        car = self.db.query(Car).filter(Car.id == car_id).first()
        if car:
            self.db.delete(car)
            self.db.commit()
            return True
        return False
    
    def get_by_id(self, car_id: str) -> Car | None:
        return self.db.query(Car).filter(Car.id == car_id).first()