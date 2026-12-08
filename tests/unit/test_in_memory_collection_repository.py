from datetime import UTC, datetime


def test_list_for_owner_returns_only_the_owner_instances(
    collection_repository, make_instance
):
    collection_repository.add(make_instance(id="a", owner_id="thomas"))
    collection_repository.add(make_instance(id="b", owner_id="autre"))
    assert [i.id for i in collection_repository.list_for_owner("thomas")] == ["a"]


def test_list_for_owner_is_sorted_by_obtention_date(
    collection_repository, make_instance
):
    recent = make_instance(id="a", obtained_at=datetime(2026, 3, 1, tzinfo=UTC))
    old = make_instance(id="b", obtained_at=datetime(2026, 1, 1, tzinfo=UTC))
    collection_repository.add(recent)
    collection_repository.add(old)
    assert [i.id for i in collection_repository.list_for_owner("thomas")] == ["b", "a"]


def test_list_for_owner_is_empty_for_an_unknown_owner(collection_repository):
    assert collection_repository.list_for_owner("inconnu") == []