import pytest

from src.monapp.application.get_card import GetCard
from src.monapp.domain.errors import CardNotFoundError


def test_get_card_returns_requested_card(repository, make_card):
    repository.add(make_card(number=7))
    assert GetCard(repository).execute(7).number == 7


def test_get_card_fails_when_number_is_unknown(repository):
    use_case = GetCard(repository)
    with pytest.raises(CardNotFoundError):
        use_case.execute(99)
