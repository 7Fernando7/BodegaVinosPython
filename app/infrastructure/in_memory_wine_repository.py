from typing import Dict, List, Optional
from app.domain.wine import Wine


class InMemoryWineRepository:

    def __init__(self) -> None:
        self._wines: Dict[str, Wine] = {}

    def save(self, wine: Wine) -> Wine:
        self._wines[wine.name] = wine
        return wine

    def find_all(self) -> List[Wine]:
        return list(self._wines.values())

    def find_by_name(self, name: str) -> Optional[Wine]:
        return self._wines.get(name)

    def delete(self, name: str) -> None:
        if name in self._wines:
            del self._wines[name]
