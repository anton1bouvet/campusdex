"""shared fixtures"""

import pytest

from main import app
from src.monapp.application.card_data import CardData
from src.monapp.config import build_container, get_container
from src.monapp.domain.card import Card, Category, Rarity, Stats, Subject
from src.monapp.infrastructure.in_memory_card_repository import (
    InMemoryCardRepository,
)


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
