from app.repositories.car_repository.sqlalchemy_car_repository import SqlAlchemyCarRepository
from app.utils.enums.car_category import CarCategory

class CarService:
    def __init__(self, car_repository: SqlAlchemyCarRepository = None):
        # Aici salvăm conexiunea la baza de date (injectată din deps.py)
        self.car_repository = car_repository

    def get_categories(self) -> list[str]:
        # Metoda ta originală a rămas intactă!
        return [category.value for category in CarCategory]

    def get_all_cars_with_owners(self):
        # Noua metodă care aduce mașinile și proprietarii pentru 5.2
        if not self.car_repository:
            raise ValueError("Car repository is not initialized")
            
        return self.car_repository.get_all_with_owners()