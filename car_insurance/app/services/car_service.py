from app.repositories.car_repository import SqlAlchemyCarRepository
from app.utils.enums.car_category import CarCategory
from app.db.models import Car
from app.api.schemas.car_schemas import CarCreate
from fastapi import HTTPException

class CarService:
    def __init__(self, car_repository: SqlAlchemyCarRepository = None):
        self.car_repository = car_repository

    def get_categories(self) -> list[str]:
        return [category.value for category in CarCategory]

    def get_all_cars_with_owners(self):
        if not self.car_repository:
            raise ValueError("Car repository is not initialized")
            
        return self.car_repository.get_all_with_owners()
    
    def create_car(self, car_data: CarCreate):
        
        new_car = Car(
            vin=car_data.vin,
            make=car_data.make,
            model=car_data.model,
            year_of_manufacture=car_data.year_of_manufacture,
            owner_id=car_data.owner_id,
            power=car_data.power,
            cc=car_data.cc,
            category=car_data.category
        )
        return self.car_repository.create(new_car)

    def delete_car(self, car_id: str):
        deleted = self.car_repository.delete(car_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Car not found")
        
    def get_car_by_id(self, car_id: str):
        car = self.car_repository.get_by_id(car_id)
        if not car:
            raise HTTPException(status_code=404, detail="Car not found")
        return car