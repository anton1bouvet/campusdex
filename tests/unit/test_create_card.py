import pytest

from src.monapp.application.create_card import CreateCard
from src.monapp.domain.errors import CardAlreadyExistsError, InvalidCardError


def test_create_card_stores_card_in_repository(repository, make_card_data):
    card = CreateCard(repository).execute(make_card_data(number=5))
    assert repository.get(5) == card


def test_create_card_fails_when_number_already_exists(repository, make_card_data):
    use_case = CreateCard(repository)
    use_case.execute(make_card_data(number=1))
    duplicate = make_card_data(number=1, name="Autre")
    with pytest.raises(CardAlreadyExistsError):
        use_case.execute(duplicate)


def test_create_card_stores_nothing_when_data_is_invalid(repository, make_card_data):
    use_case = CreateCard(repository)
    invalid = make_card_data(hp=0)
    with pytest.raises(InvalidCardError):
        use_case.execute(invalid)
    assert repository.list_all() == []
