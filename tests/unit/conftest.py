"""shared fixtures"""

from datetime import UTC, datetime, timedelta

import pytest

from main import app
from src.monapp.application.card_data import CardData
from src.monapp.application.claim_daily_reward import ClaimDailyReward
from src.monapp.application.credit_wallet import CreditWallet
from src.monapp.application.grant_card import GrantCard
from src.monapp.application.instance_maker import InstanceMaker
from src.monapp.application.open_booster import OpenBooster
from src.monapp.application.register import Register
from src.monapp.config import Adapters, build_container, get_container
from src.monapp.domain.booster_stock import BoosterStock
from src.monapp.domain.card import Card, Category, Rarity, Stats, Subject
from src.monapp.domain.card_instance import CardInstance
from src.monapp.domain.user import Role, User
from src.monapp.infrastructure.in_memory_booster_stock_repository import (
    InMemoryBoosterStockRepository,
)
from src.monapp.infrastructure.in_memory_card_repository import (
    InMemoryCardRepository,
)
from src.monapp.infrastructure.in_memory_collection_repository import (
    InMemoryCollectionRepository,
)
from src.monapp.infrastructure.in_memory_user_repository import (
    InMemoryUserRepository,
)
from src.monapp.infrastructure.jwt_token_service import JwtTokenService
from src.monapp.infrastructure.system_random import SystemRandomSource

TEST_JWT_SECRET = "test-secret-for-unit-tests-only-0123456789"


@pytest.fixture
def make_instance():
    """Fabrique d'exemplaires valides ; on ne surcharge que le champ testé."""

    def _make_instance(**overrides) -> CardInstance:
        data = {
            "id": "i1",
            "card_number": 1,
            "owner_id": "thomas",
            "obtained_at": datetime(2026, 1, 1, tzinfo=UTC),
        }
        return CardInstance(**{**data, **overrides})

    return _make_instance


@pytest.fixture
def collection_repository() -> InMemoryCollectionRepository:
    return InMemoryCollectionRepository()


@pytest.fixture
def grant_card(repository, user_repository, collection_repository, ids, clock):
    maker = InstanceMaker(ids, clock)
    return GrantCard(repository, user_repository, collection_repository, maker)


@pytest.fixture
def credit_wallet(user_repository):
    return CreditWallet(user_repository)


@pytest.fixture
def claim_daily_reward(user_repository, clock):
    return ClaimDailyReward(user_repository, clock)


@pytest.fixture
def make_open_booster(
    repository, user_repository, collection_repository, stock_repository, ids, clock
):
    def _make_open_booster(*rolls: float) -> OpenBooster:
        maker = InstanceMaker(ids, clock)
        return OpenBooster(
            cards=repository,
            users=user_repository,
            collections=collection_repository,
            stocks=stock_repository,
            maker=maker,
            clock=clock,
            randoms=SequentialRandomSource(*rolls),
        )

    return _make_open_booster


@pytest.fixture
def seed_catalog(repository, make_card):
    """Catalogue minimal : deux communes (1, 2) et une rare (3)."""

    def _seed_catalog() -> None:
        repository.add(make_card(number=1, name="Alice", rarity=Rarity.COMMON))
        repository.add(make_card(number=2, name="Bob", rarity=Rarity.COMMON))
        repository.add(make_card(number=3, name="Carla", rarity=Rarity.RARE))

    return _seed_catalog


@pytest.fixture
def admin(register):
    return register.execute("chef", "motdepasse1", Role.ADMIN)


@pytest.fixture
def api_client(client, adapters):

    container = build_container(adapters)
    app.dependency_overrides[get_container] = lambda: container
    yield client
    app.dependency_overrides.clear()


@pytest.fixture
def repository() -> InMemoryCardRepository:

    return InMemoryCardRepository()


@pytest.fixture
def make_card():

    def _make_card(**overrides) -> Card:
        data = {
            "number": 1,
            "name": "Busson",
            "description": "Roi de la virtualisation",
            "category": Category.TEACHER,
            "subject": Subject.SYSRES,
            "rarity": Rarity.RARE,
            "stats": Stats(hp=100, attack=30),
        }
        return Card(**{**data, **overrides})

    return _make_card


@pytest.fixture
def make_place(make_card):
    """Fabrique de lieux valides : sans matière ni statistiques, avec un effet."""

    def _make_place(**overrides) -> Card:
        data = {
            "category": Category.PLACE,
            "subject": None,
            "stats": None,
            "effect": {"kind": "terrain"},
        }
        return make_card(**{**data, **overrides})

    return _make_place


@pytest.fixture
def make_card_data():

    def _make_card_data(**overrides) -> CardData:
        data = {
            "number": 1,
            "name": "Busson",
            "description": "Roi de la virtualisation",
            "category": Category.TEACHER,
            "subject": Subject.SYSRES,
            "rarity": Rarity.RARE,
            "hp": 100,
            "attack": 30,
        }
        return CardData(**{**data, **overrides})

    return _make_card_data


class FixedClock:

    def __init__(self, current: datetime) -> None:
        self._current = current

    def now(self) -> datetime:
        return self._current

    def advance(self, delta: timedelta) -> None:
        self._current += delta


class SequentialIds:

    def __init__(self) -> None:
        self._count = 0

    def new_id(self) -> str:
        self._count += 1
        return f"id-{self._count}"


class SequentialRandomSource:
    """Source aléatoire déterministe : renvoie les rolls préprogrammés, dans l'ordre."""

    def __init__(self, *rolls: float) -> None:
        self._rolls = list(rolls)

    def next_float(self) -> float:
        if not self._rolls:
            raise AssertionError("Le tirage de test est épuisé : prévois plus de rolls.")
        return self._rolls.pop(0)


class FakePasswordHasher:

    def hash_password(self, password: str) -> str:
        return f"hashed:{password}"

    def verify_password(self, password: str, hashed: str) -> bool:
        return hashed == f"hashed:{password}"


@pytest.fixture
def clock() -> FixedClock:
    return FixedClock(datetime(2026, 1, 1, 12, 0, tzinfo=UTC))


@pytest.fixture
def ids() -> SequentialIds:
    return SequentialIds()


@pytest.fixture
def hasher() -> FakePasswordHasher:
    return FakePasswordHasher()


@pytest.fixture
def user_repository() -> InMemoryUserRepository:
    return InMemoryUserRepository()


@pytest.fixture
def token_service(clock) -> JwtTokenService:
    return JwtTokenService(TEST_JWT_SECRET, clock, timedelta(hours=1))


@pytest.fixture
def register(user_repository, hasher, ids, stock_repository, clock) -> Register:
    return Register(user_repository, hasher, ids, stock_repository, clock)


@pytest.fixture
def stock_repository():
    return InMemoryBoosterStockRepository()


@pytest.fixture
def make_booster_stock():
    def _make_booster_stock(**overrides) -> BoosterStock:
        data = {
            "owner_id": "thomas",
            "pending": 1,
            "next_recharge_at": datetime(2026, 1, 2, 12, 0, tzinfo=UTC),
        }
        return BoosterStock(**{**data, **overrides})

    return _make_booster_stock


def _bearer(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def collector(register) -> User:
    return register.execute("thomas", "motdepasse1")


@pytest.fixture
def collector_headers(collector, token_service) -> dict[str, str]:
    return _bearer(token_service.issue(collector.id))


@pytest.fixture
def admin_headers(register, token_service) -> dict[str, str]:
    admin = register.execute("chef", "motdepasse1", Role.ADMIN)
    return _bearer(token_service.issue(admin.id))


@pytest.fixture
def adapters(
    repository,
    user_repository,
    collection_repository,
    stock_repository,
    hasher,
    token_service,
    ids,
    clock,
) -> Adapters:
    return Adapters(
        cards=repository,
        users=user_repository,
        collections=collection_repository,
        stocks=stock_repository,
        hasher=hasher,
        tokens=token_service,
        ids=ids,
        clock=clock,
        randoms=SystemRandomSource(),
    )
