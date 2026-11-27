import pytest

from src.monapp.domain.card import Card, Category, Rarity, Stats
from src.monapp.domain.errors import InvalidCardError


def make_card(**overrides) -> Card:
    data = {
        "number": 1,
        "name": "Busson",
        "description": "Roi de la virtualisation",
        "category": Category.TEACHER,
        "subject": "virtualization",
        "rarity": Rarity.RARE,
        "stats": Stats(hp=100, attack=30),
    }
    return Card(**{**data, **overrides})


def test_card_is_created_with_valid_data():
    card = make_card()
    assert card.number == 1
    assert card.rarity is Rarity.RARE


def test_card_creation_fails_when_number_is_zero():
    with pytest.raises(InvalidCardError):
        make_card(number=0)


def test_card_creation_fails_when_name_is_blank():
    with pytest.raises(InvalidCardError):
        make_card(name="   ")


def test_teacher_card_creation_fails_without_subject():
    with pytest.raises(InvalidCardError):
        make_card(subject=None)


def test_stats_creation_fails_when_hp_is_not_positive():
    with pytest.raises(InvalidCardError):
        Stats(hp=0, attack=10)
