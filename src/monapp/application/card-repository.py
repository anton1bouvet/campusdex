from typing import Protocol

from src.monapp.domain.card import Card, Category

"""can be used by any external database
Methods to populate, modify or view the card-collection content"""


class CardRepository(Protocol):

    def add(self, card: Card) -> None: ...

    def get(self, number: int) -> Card: ...

    def list_all(self, category: Category | None = None) -> list[Card]: ...

    def update(self, card: Card) -> None: ...
