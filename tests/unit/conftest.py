"""shared fixtures"""

from datetime import UTC, datetime, timedelta

import pytest

from main import app
from src.monapp.application.card_data import CardData
from src.monapp.application.register import Register
from src.monapp.config import build_container, get_container
from src.monapp.domain.card import Card, Category, Rarity, Stats, Subject
from src.monapp.infrastructure.in_memory_card_repository import (
    InMemoryCardRepository,
)
from src.monapp.infrastructure.in_memory_user_repository import (
    InMemoryUserRepository,
)
from src.monapp.infrastructure.jwt_token_service import JwtTokenService

TEST_JWT_SECRET = "test-secret-for-unit-tests-only-0123456789"


@pytest.fixture
def api_client(client, repository):

    container = build_container(repository)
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
            "subject": Subject.RESEAU,
            "rarity": Rarity.RARE,
            "stats": Stats(hp=100, attack=30),
        }
        return Card(**{**data, **overrides})

    return _make_card


@pytest.fixture
def make_card_data():

    def _make_card_data(**overrides) -> CardData:
        data = {
            "number": 1,
            "name": "Busson",
            "description": "Roi de la virtualisation",
            "category": Category.TEACHER,
            "subject": Subject.RESEAU,
            "rarity": Rarity.RARE,
            "hp": 100,
            "attack": 30,
        }
        return CardData(**{**data, **overrides})

    return _make_card_data


class FixedClock:
    """Horloge réglable pour maîtriser les dates dans les tests."""

    def __init__(self, current: datetime) -> None:
        self._current = current

    def now(self) -> datetime:
        return self._current

    def advance(self, delta: timedelta) -> None:
        self._current += delta


class SequentialIds:
    """Générateur d'identifiants prévisibles : id-1, id-2, ..."""

    def __init__(self) -> None:
        self._count = 0

    def new_id(self) -> str:
        self._count += 1
        return f"id-{self._count}"


class FakePasswordHasher:
    """Faux hachage instantané, réservé aux tests de cas d'usage."""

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
def register(user_repository, hasher, ids) -> Register:
    return Register(user_repository, hasher, ids)
