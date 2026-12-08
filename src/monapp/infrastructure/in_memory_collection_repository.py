
"""Fausses collections stockées en mémoire."""

from src.monapp.domain.card_instance import CardInstance


class InMemoryCollectionRepository:
    def __init__(self) -> None:
        self._instances: list[CardInstance] = []

    def add(self, instance: CardInstance) -> None:
        self._instances.append(instance)

    def list_for_owner(self, owner_id: str) -> list[CardInstance]:
        owned = [i for i in self._instances if i.owner_id == owner_id]
        return sorted(owned, key=lambda i: (i.obtained_at, i.id))