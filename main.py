from src.InMemoryWineRepository import InMemoryWineRepository

from src.WineUseCase import WineUseCase


repo = InMemoryWineRepository()
use_case = WineUseCase(repo)

use_case.create_wine("Rioja Reserva", 2020, 25.5, 10, "Spain", "RED")
use_case.create_wine("Chardonnay", 2022, 18.0, 5, "France", "WHITE")

for wine in use_case.get_all_wines():
    print(wine)
