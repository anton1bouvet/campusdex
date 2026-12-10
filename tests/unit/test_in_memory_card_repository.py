import pytest

from src.monapp.domain.card import Category
from src.monapp.domain.errors import CardAlreadyExistsError, CardNotFoundError


def test_get_returns_card_that_was_added(repository, make_card):
    card = make_card(number=3)
    repository.add(card)
    assert repository.get(3) == card


def test_add_fails_when_number_already_exists(repository, make_card):
    repository.add(make_card(number=1))
    duplicate = make_card(number=1, name="Autre")
    with pytest.raises(CardAlreadyExistsError):
        repository.add(duplicate)


def test_get_fails_when_number_is_unknown(repository):
    with pytest.raises(CardNotFoundError):
        repository.get(99)


def test_list_all_returns_cards_sorted_by_number(repository, make_card):
    repository.add(make_card(number=2, name="Leroux"))
    repository.add(make_card(number=1, name="Busson"))
    assert [c.number for c in repository.list_all()] == [1, 2]


def test_list_all_filters_by_category(repository, make_card, make_place):
    repository.add(make_card(number=1))
    repository.add(make_place(number=2))
    places = repository.list_all(Category.PLACE)
    assert [c.number for c in places] == [2]


def test_update_replaces_existing_card(repository, make_card):
    repository.add(make_card(number=1))
    repository.update(make_card(number=1, name="Nouveau nom"))
    assert repository.get(1).name == "Nouveau nom"


def test_update_fails_when_number_is_unknown(repository, make_card):
    unknown = make_card(number=42)
    with pytest.raises(CardNotFoundError):
        repository.update(unknown)
