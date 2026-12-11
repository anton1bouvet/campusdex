from src.monapp.application.booster_stock_repository import BoosterStockRepository
from src.monapp.application.card_repository import CardRepository
from src.monapp.application.clock import Clock
from src.monapp.application.collection_repository import CollectionRepository
from src.monapp.application.instance_maker import InstanceMaker
from src.monapp.application.random_source import RandomSource
from src.monapp.application.user_repository import UserRepository
from src.monapp.domain.booster import (
    PRICES,
    SLOT_DISTRIBUTIONS,
    BoosterType,
    pick_card,
    pick_rarity,
    pool_for_rarity,
)
from src.monapp.domain.card_instance import CardInstance
from src.monapp.domain.errors import NoFreeBoosterError, UserNotFoundError


class OpenBooster:

    def __init__(
        self,
        cards: CardRepository,
        users: UserRepository,
        collections: CollectionRepository,
        stocks: BoosterStockRepository,
        maker: InstanceMaker,
        clock: Clock,
        randoms: RandomSource,
    ) -> None:
        self._cards = cards
        self._users = users
        self._collections = collections
        self._stocks = stocks
        self._maker = maker
        self._clock = clock
        self._randoms = randoms

    def execute(self, owner_id: str, booster_type: BoosterType, free: bool) -> list[CardInstance]:
        user = self._users.find_by_id(owner_id)
        if user is None:
            raise UserNotFoundError(f"L'utilisateur {owner_id} est introuvable.")
        if free:
            self._consume_free_booster(owner_id)
        else:
            self._users.save(user.debit(PRICES[booster_type]))
        return self._draw_and_add(owner_id, booster_type)

    def _consume_free_booster(self, owner_id: str) -> None:
        stock = self._stocks.find_for_owner(owner_id)
        if stock is None:
            raise NoFreeBoosterError("Aucun booster gratuit n'est disponible.")
        stock = stock.recharged(self._clock.now()).take(self._clock.now())
        self._stocks.save(stock)

    def _draw_and_add(self, owner_id: str, booster_type: BoosterType) -> list[CardInstance]:
        catalog = self._cards.list_all()
        instances = []
        for distribution in SLOT_DISTRIBUTIONS[booster_type]:
            rarity = pick_rarity(distribution, self._randoms.next_float())
            card = pick_card(pool_for_rarity(catalog, rarity), self._randoms.next_float())
            instance = self._maker.make(card.number, owner_id)
            self._collections.add(instance)
            instances.append(instance)
        return instances
