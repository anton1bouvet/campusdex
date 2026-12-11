from src.monapp.domain.booster_stock import BoosterStock


class InMemoryBoosterStockRepository:
    def __init__(self) -> None:
        self._stocks: dict[str, BoosterStock] = {}

    def save(self, stock: BoosterStock) -> None:
        self._stocks[stock.owner_id] = stock

    def find_for_owner(self, owner_id: str) -> BoosterStock | None:
        return self._stocks.get(owner_id)
