from src.monapp.application.card_repository import CardRepository
from src.monapp.application.collection_repository import CollectionRepository
from src.monapp.domain.collection import compute_progress


class GetProgress:


    def __init__(
        self, cards: CardRepository, collections: CollectionRepository
    ) -> None:
        self._cards = cards
        self._collections = collections

    def execute(self, owner_id: str) -> float:
        instances = self._collections.list_for_owner(owner_id)
        return compute_progress(self._cards.list_all(), instances)