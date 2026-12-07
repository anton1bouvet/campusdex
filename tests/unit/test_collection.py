from datetime import datetime, timezone

import pytest

from src.monapp.domain.card_instance import CardInstance
from src.monapp.domain.collection import (
    compute_progress,
    find_duplicates,
    find_missing,
)


@pytest.fixture
def make_instance():

    def _make_instance(**overrides) -> CardInstance:
        data = {
            "id": "i1",
            "card_number": 1,
            "owner_id": "thomas",
            "obtained_at": datetime(2026, 1, 1, tzinfo=timezone.utc),
        }
        return CardInstance(**{**data, **overrides})

    return _make_instance


def test_find_duplicates_keeps_the_oldest_instance_as_original(make_instance):
    old = make_instance(id="a", obtained_at=datetime(2026, 1, 1, tzinfo=timezone.utc))
    middle = make_instance(id="b", obtained_at=datetime(2026, 2, 1, tzinfo=timezone.utc))
    recent = make_instance(id="c", obtained_at=datetime(2026, 3, 1, tzinfo=timezone.utc))
    duplicates = find_duplicates([recent, old, middle])
    assert [i.id for i in duplicates] == ["b", "c"]


def test_find_duplicates_is_empty_when_each_card_is_owned_once(make_instance):
    instances = [make_instance(id="a", card_number=1), make_instance(id="b", card_number=2)]
    assert find_duplicates(instances) == []


def test_find_duplicates_is_empty_for_an_empty_collection():
    assert find_duplicates([]) == []


def test_find_missing_returns_cards_without_any_instance(make_card, make_instance):
    catalog = [make_card(number=1), make_card(number=2), make_card(number=3)]
    missing = find_missing(catalog, [make_instance(card_number=1)])
    assert [card.number for card in missing] == [2, 3]


def test_find_missing_returns_the_whole_catalog_for_an_empty_collection(make_card):
    catalog = [make_card(number=1), make_card(number=2)]
    assert find_missing(catalog, []) == catalog


def test_compute_progress_ignores_duplicates(make_card, make_instance):
    catalog = [make_card(number=n) for n in (1, 2, 3, 4)]
    instances = [
        make_instance(id="a", card_number=1),
        make_instance(id="b", card_number=1),
        make_instance(id="c", card_number=2),
    ]
    assert compute_progress(catalog, instances) == 0.5


def test_compute_progress_is_one_when_every_card_is_owned(make_card, make_instance):
    catalog = [make_card(number=1), make_card(number=2)]
    instances = [make_instance(id="a", card_number=1), make_instance(id="b", card_number=2)]
    assert compute_progress(catalog, instances) == 1.0


def test_compute_progress_is_zero_when_catalog_is_empty(make_instance):
    assert compute_progress([], [make_instance()]) == 0.0


def test_compute_progress_ignores_cards_absent_from_the_catalog(make_card, make_instance):
    catalog = [make_card(number=1), make_card(number=2)]
    assert compute_progress(catalog, [make_instance(card_number=99)]) == 0.0