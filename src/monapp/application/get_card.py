from src.monapp.application.card_repository import CardRepository
from src.monapp.domain.card import Card


class GetCard:
    def __init__(self, repository: CardRepository) -> None:
        self._repository = repository

    def execute(self, number: int) -> Card:
        return self._repository.get(number)
