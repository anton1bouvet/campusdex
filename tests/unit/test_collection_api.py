import pytest


@pytest.fixture
def catalog(repository, make_card):
    for number in (1, 2):
        repository.add(make_card(number=number))


def test_my_collection_returns_401_without_token(api_client):
    assert api_client.get("/me/collection").status_code == 401


def test_my_collection_is_empty_for_a_new_collector(api_client, collector_headers):
    response = api_client.get("/me/collection", headers=collector_headers)
    assert response.status_code == 200
    assert response.json() == []


def test_my_collection_lists_only_my_instances(
    api_client, catalog, collector, collector_headers, register, grant_card
):
    other = register.execute("autre", "motdepasse1")
    grant_card.execute(collector.id, 1)
    grant_card.execute(other.id, 1)
    response = api_client.get("/me/collection", headers=collector_headers)
    assert len(response.json()) == 1


def test_my_duplicates_lists_the_extra_instances(
    api_client, catalog, collector, collector_headers, grant_card
):
    grant_card.execute(collector.id, 1)
    grant_card.execute(collector.id, 1)
    response = api_client.get("/me/collection/duplicates", headers=collector_headers)
    assert len(response.json()) == 1


def test_my_missing_cards_lists_the_unowned_cards(
    api_client, catalog, collector, collector_headers, grant_card
):
    grant_card.execute(collector.id, 1)
    response = api_client.get("/me/collection/missing", headers=collector_headers)
    assert [card["number"] for card in response.json()] == [2]


def test_my_progress_ignores_duplicates(
    api_client, catalog, collector, collector_headers, grant_card
):
    grant_card.execute(collector.id, 1)
    grant_card.execute(collector.id, 1)
    response = api_client.get("/me/progress", headers=collector_headers)
    assert response.json() == {"progress": 0.5}


def test_my_progress_is_zero_for_an_empty_catalog(api_client, collector_headers):
    response = api_client.get("/me/progress", headers=collector_headers)
    assert response.json() == {"progress": 0.0}


@pytest.mark.parametrize(
    "path", ["/me/collection/duplicates", "/me/collection/missing", "/me/progress"]
)
def test_collection_routes_return_401_without_token(api_client, path):
    assert api_client.get(path).status_code == 401


def test_grant_returns_201_and_stores_the_instance(
    api_client, catalog, collector, admin_headers, collection_repository
):
    response = api_client.post(
        f"/admin/users/{collector.id}/cards",
        json={"card_number": 1},
        headers=admin_headers,
    )
    assert response.status_code == 201
    assert len(collection_repository.list_for_owner(collector.id)) == 1


def test_grant_returns_403_for_a_collector(api_client, catalog, collector, collector_headers):
    response = api_client.post(
        f"/admin/users/{collector.id}/cards",
        json={"card_number": 1},
        headers=collector_headers,
    )
    assert response.status_code == 403


def test_grant_returns_401_without_token(api_client, catalog, collector):
    response = api_client.post(f"/admin/users/{collector.id}/cards", json={"card_number": 1})
    assert response.status_code == 401


def test_grant_returns_404_when_card_is_unknown(api_client, collector, admin_headers):
    response = api_client.post(
        f"/admin/users/{collector.id}/cards",
        json={"card_number": 99},
        headers=admin_headers,
    )
    assert response.status_code == 404


def test_grant_returns_404_when_user_is_unknown(api_client, catalog, admin_headers):
    response = api_client.post(
        "/admin/users/fantome/cards", json={"card_number": 1}, headers=admin_headers
    )
    assert response.status_code == 404
