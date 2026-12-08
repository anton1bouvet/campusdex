# src/monapp/application/collection_repository.py
from typing import Protocol

from src.monapp.domain.card_instance import CardInstance


class CollectionRepository(Protocol):

    def add(self, instance: CardInstance) -> None: ...

    def list_for_owner(self, owner_id: str) -> list[CardInstance]:
        """Exemplaires du propriétaire, du plus ancien au plus récent."""