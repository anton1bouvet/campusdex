
from src.monapp.application.collection_repository import CollectionRepository
from src.monapp.domain.card_instance import CardInstance
from src.monapp.domain.collection import find_duplicates


class GetDuplicates:


    def __init__(self, collections: CollectionRepository) -> None:
        self._collections = collections

    def execute(self, owner_id: str) -> list[CardInstance]:
        return find_duplicates(self._collections.list_for_owner(owner_id))