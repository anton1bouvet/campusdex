import pytest

from src.monapp.application.get_collection import GetCollection
from src.monapp.application.get_duplicates import GetDuplicates
from src.monapp.application.get_missing_cards import GetMissingCards
from src.monapp.application.get_progress import GetProgress


@pytest.fixture
def owned_twice(grant_card, repository, make_card, collector):
   
    for number in (1, 2, 3, 4):
        repository.add(make_card(number=number))
    for number in (1, 1, 2):
        grant_card.execute(collector.id, number)
    return collector


def test_get_collection_returns_every_instance(owned_twice, collection_repository):
    assert len(GetCollection(collection_repository).execute(owned_twice.id)) == 3


def test_get_collection_is_empty_for_a_new_collector(collector, collection_repository):
    assert GetCollection(collection_repository).execute(collector.id) == []


def test_get_duplicates_returns_the_extra_instances(owned_twice, collection_repository):
    duplicates = GetDuplicates(collection_repository).execute(owned_twice.id)
    assert [d.card_number for d in duplicates] == [1]


def test_get_missing_cards_returns_unowned_cards(
    owned_twice, repository, collection_repository
):
    missing = GetMissingCards(repository, collection_repository).execute(owned_twice.id)
    assert [card.number for card in missing] == [3, 4]


def test_get_progress_ignores_duplicates(owned_twice, repository, collection_repository):
    progress = GetProgress(repository, collection_repository).execute(owned_twice.id)
    assert progress == 0.5


def test_get_progress_is_zero_for_a_new_collector(
    collector, repository, collection_repository
):
    assert GetProgress(repository, collection_repository).execute(collector.id) == 0.0