# tests/unit/test_in_memory_card_repository.py
import pytest

from src.monapp.domain.card import Card, Category, Rarity, Stats, Subject
from src.monapp.domain.errors import CardAlreadyExistsError, CardNotFoundError
from src.monapp.infrastructure.in_memory_card_repository import InMemoryCardRepository


@pytest.fixture
def make_card():

    def _make_card(**overrides) -> Card:
        data = {
            "number": 1,
            "name": "Busson",
            "description": "Reseau Boss",
            "category": Category.TEACHER,
            "subject": Subject.RESEAU,
            "rarity": Rarity.RARE,
            "stats": Stats(hp=100, attack=30),
        }
        return Card(**{**data, **overrides})

    return _make_card


@pytest.fixture
def repository() -> InMemoryCardRepository:
    return InMemoryCardRepository()


def test_get_returns_card_that_was_added(repository, make_card):
    card = make_card(number=3)
    repository.add(card)
    assert repository.get(3) == card


def test_add_fails_when_number_already_exists(repository, make_card):
    repository.add(make_card(number=1))
    with pytest.raises(CardAlreadyExistsError):
        repository.add(make_card(number=1, name="Autre"))


def test_get_fails_when_number_is_unknown(repository):
    with pytest.raises(CardNotFoundError):
        repository.get(99)


def test_list_all_returns_cards_sorted_by_number(repository, make_card):
    repository.add(make_card(number=2, name="Leroux"))
    repository.add(make_card(number=1, name="Busson"))
    assert [c.number for c in repository.list_all()] == [1, 2]


def test_list_all_filters_by_category(repository, make_card):
    repository.add(make_card(number=1))
    repository.add(make_card(number=2, category=Category.PLACE, subject=None))
    places = repository.list_all(Category.PLACE)
    assert [c.number for c in places] == [2]


def test_update_replaces_existing_card(repository, make_card):
    repository.add(make_card(number=1))
    repository.update(make_card(number=1, name="Nouveau nom"))
    assert repository.get(1).name == "Nouveau nom"


def test_update_fails_when_number_is_unknown(repository, make_card):
    with pytest.raises(CardNotFoundError):
        repository.update(make_card(number=42))
