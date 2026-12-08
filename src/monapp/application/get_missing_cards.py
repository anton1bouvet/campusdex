from src.monapp.application.card_repository import CardRepository
from src.monapp.application.collection_repository import CollectionRepository
from src.monapp.domain.card import Card
from src.monapp.domain.collection import find_missing


class GetMissingCards:
    """Consulte les cartes du catalogue dont aucun exemplaire n'est possédé."""

    def __init__(
        self, cards: CardRepository, collections: CollectionRepository
    ) -> None:
        self._cards = cards
        self._collections = collections

    def execute(self, owner_id: str) -> list[Card]:
        instances = self._collections.list_for_owner(owner_id)
        return find_missing(self._cards.list_all(), instances)