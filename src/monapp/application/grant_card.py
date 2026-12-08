
from src.monapp.application.card_repository import CardRepository
from src.monapp.application.collection_repository import CollectionRepository
from src.monapp.application.instance_maker import InstanceMaker
from src.monapp.application.user_repository import UserRepository
from src.monapp.domain.card_instance import CardInstance
from src.monapp.domain.errors import UserNotFoundError


class GrantCard:


    def __init__(
        self,
        cards: CardRepository,
        users: UserRepository,
        collections: CollectionRepository,
        maker: InstanceMaker,
    ) -> None:
        self._cards = cards
        self._users = users
        self._collections = collections
        self._maker = maker

    def execute(self, owner_id: str, card_number: int) -> CardInstance:
        if self._users.find_by_id(owner_id) is None:
            raise UserNotFoundError(f"L'utilisateur {owner_id} est introuvable.")
        self._cards.get(card_number)
        instance = self._maker.make(card_number, owner_id)
        self._collections.add(instance)
        return instance