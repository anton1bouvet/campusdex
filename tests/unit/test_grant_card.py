import pytest

from src.monapp.domain.errors import CardNotFoundError, UserNotFoundError


def test_grant_card_stores_an_instance_dated_by_the_clock(
    grant_card, repository, make_card, collector, collection_repository, clock
):
    repository.add(make_card(number=3))
    instance = grant_card.execute(collector.id, 3)
    assert instance.obtained_at == clock.now()
    assert collection_repository.list_for_owner(collector.id) == [instance]


def test_grant_card_twice_creates_two_distinct_instances(
    grant_card, repository, make_card, collector
):
    repository.add(make_card(number=3))
    first = grant_card.execute(collector.id, 3)
    second = grant_card.execute(collector.id, 3)
    assert first.id != second.id


def test_grant_card_fails_when_card_is_not_in_the_catalog(
    grant_card, collector, collection_repository
):
    with pytest.raises(CardNotFoundError):
        grant_card.execute(collector.id, 99)
    assert collection_repository.list_for_owner(collector.id) == []


def test_grant_card_fails_when_user_does_not_exist(
    grant_card, repository, make_card, collection_repository
):
    repository.add(make_card(number=3))
    with pytest.raises(UserNotFoundError):
        grant_card.execute("fantome", 3)
    assert collection_repository.list_for_owner("fantome") == []
