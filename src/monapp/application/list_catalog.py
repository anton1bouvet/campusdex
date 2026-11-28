from src.monapp.application.card_repository import CardRepository
from src.monapp.domain.card import Card, Category


class ListCatalog:
    def __init__(self, repository: CardRepository) -> None:
        self._repository = repository

    def execute(self, category: Category | None = None) -> list[Card]:
        return self._repository.list_all(category)
