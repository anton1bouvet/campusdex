from src.monapp.application.card_data import CardData
from src.monapp.application.card_repository import CardRepository
from src.monapp.domain.card import Card


class CreateCard:

    def __init__(self, repository: CardRepository) -> None:
        self._repository = repository

    def execute(self, data: CardData) -> Card:
        card = data.to_card()
        self._repository.add(card)
        return card
