"""Fake db for tests"""

from src.monapp.domain.card import Card, Category
from src.monapp.domain.errors import CardAlreadyExistsError, CardNotFoundError


class InMemoryCardRepository:

    def __init__(self) -> None:
        self._cards: dict[int, Card] = {}

    def add(self, card: Card) -> None:
        if card.number in self._cards:
            raise CardAlreadyExistsError(f"La carte {card.number} existe déjà.")
        self._cards[card.number] = card

    def get(self, number: int) -> Card:
        if number not in self._cards:
            raise CardNotFoundError(f"La carte {number} est introuvable.")
        return self._cards[number]

    def list_all(self, category: Category | None = None) -> list[Card]:
        cards = sorted(self._cards.values(), key=lambda card: card.number)
        if category is None:
            return cards
        return [card for card in cards if card.category is category]

    def update(self, card: Card) -> None:
        self.get(card.number)
        self._cards[card.number] = card
