import pytest

from monapp.domain.card import Category, Subject, Rarity
from src.monapp.application.card_data import CardData
from src.monapp.infrastructure.in_memory_card_repository import (
    InMemoryCardRepository,
)


@pytest.fixture
def repository() -> InMemoryCardRepository:
    return InMemoryCardRepository()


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