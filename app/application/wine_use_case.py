class WineUseCase:

    def __init__(self, repository):
        self.repository = repository

    def create_wine(self, name, year, price, stock, country, wine_type):
        if self.repository.find_by_name(name):
            raise ValueError("El vino ya existe")

        from app.domain.wine import Wine
        wine = Wine(name, year, price, stock, country, wine_type)
        return self.repository.save(wine)

    def get_all_wines(self):
        return self.repository.find_all()
