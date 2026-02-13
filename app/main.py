from app.infrastructure.in_memory_wine_repository import InMemoryWineRepository
from app.application.wine_use_case import WineUseCase

def main():
    # Inyección de dependencias
    repo = InMemoryWineRepository()
    use_case = WineUseCase(repo)

    # Crear vinos de ejemplo
    try:
        use_case.create_wine("Rioja Reserva", 2020, 25.5, 10, "Spain", "RED")
        use_case.create_wine("Chardonnay", 2022, 18.0, 5, "France", "WHITE")
    except ValueError as e:
        print("Error al crear vino:", e)

    # Listar vinos
    print("\n--- Catálogo de Vinos ---")
    for wine in use_case.get_all_wines():
        print(wine)


if __name__ == "__main__":
    main()
