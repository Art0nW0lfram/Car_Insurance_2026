from app.repositories.car_repository import SqlAlchemyCarRepository
from app.utils.enums.car_category import CarCategory

class CarService:
    def __init__(self, car_repository: SqlAlchemyCarRepository = None):
        self.car_repository = car_repository

    def get_categories(self) -> list[str]:
        return [category.value for category in CarCategory]

    def get_all_cars_with_owners(self):
        if not self.car_repository:
            raise ValueError("Car repository is not initialized")
            
        return self.car_repository.get_all_with_owners()