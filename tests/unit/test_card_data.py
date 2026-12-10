import pytest

from src.monapp.domain.card import Category
from src.monapp.domain.errors import InvalidCardError


def test_to_card_fails_when_only_hp_is_given(make_card_data):
    data = make_card_data(attack=None)
    with pytest.raises(InvalidCardError):
        data.to_card()


def test_to_card_builds_a_place_without_stats(make_card_data):
    data = make_card_data(
        category=Category.PLACE,
        subject=None,
        hp=None,
        attack=None,
        effect={"kind": "terrain"},
    )
    assert data.to_card().stats is None
