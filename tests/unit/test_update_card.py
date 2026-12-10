import pytest

from src.monapp.application.create_card import CreateCard
from src.monapp.application.update_card import UpdateCard
from src.monapp.domain.errors import CardNotFoundError


def test_update_card_replaces_existing_card(repository, make_card_data):
    CreateCard(repository).execute(make_card_data(number=1))
    UpdateCard(repository).execute(make_card_data(number=1, name="Nouveau nom"))
    assert repository.get(1).name == "Nouveau nom"


def test_update_card_fails_when_number_is_unknown(repository, make_card_data):
    use_case = UpdateCard(repository)
    unknown = make_card_data(number=42)
    with pytest.raises(CardNotFoundError):
        use_case.execute(unknown)
