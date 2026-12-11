from typing import Protocol

from src.monapp.domain.booster_stock import BoosterStock


class BoosterStockRepository(Protocol):

    def save(self, stock: BoosterStock) -> None: ...

    def find_for_owner(self, owner_id: str) -> BoosterStock | None: ...
