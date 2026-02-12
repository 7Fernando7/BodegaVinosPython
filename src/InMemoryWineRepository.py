class InMemoryWineRepository:

    def __init__(self):
        self._wines = {}

    def save(self, wine):
        self._wines[wine.name] = wine
        return wine

    def find_all(self):
        return list(self._wines.values())

    def find_by_name(self, name):
        return self._wines.get(name)
