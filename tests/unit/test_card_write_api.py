import pytest


@pytest.fixture
def make_payload():
    """Fabrique de corps JSON valides, sans le numéro."""

    def _make_payload(**overrides) -> dict:
        data = {
            "name": "Busson",
            "description": "Roi de la virtualisation",
            "category": "teacher",
            "subject": "reseau",
            "rarity": "rare",
            "hp": 100,
            "attack": 30,
        }
        return {**data, **overrides}

    return _make_payload


@pytest.fixture
def admin_client(api_client, admin_headers):
    """Client HTTP déjà authentifié comme administrateur."""
    api_client.headers.update(admin_headers)
    return api_client


def test_create_card_returns_201_and_the_card(admin_client, make_payload):
    response = admin_client.post("/cards", json=make_payload(number=5))
    assert response.status_code == 201
    assert response.json()["number"] == 5


def test_create_card_stores_the_card_in_the_catalog(admin_client, repository, make_payload):
    admin_client.post("/cards", json=make_payload(number=5))
    assert repository.get(5).name == "Busson"


def test_create_card_returns_409_when_number_is_taken(admin_client, make_payload):
    admin_client.post("/cards", json=make_payload(number=1))
    response = admin_client.post("/cards", json=make_payload(number=1))
    assert response.status_code == 409


def test_create_card_returns_422_when_hp_is_not_positive(admin_client, make_payload):
    response = admin_client.post("/cards", json=make_payload(number=1, hp=0))
    assert response.status_code == 422


def test_create_card_returns_422_for_teacher_without_subject(admin_client, make_payload):
    response = admin_client.post("/cards", json=make_payload(number=1, subject=None))
    assert response.status_code == 422


def test_create_card_returns_422_for_unknown_category(admin_client, make_payload):
    response = admin_client.post("/cards", json=make_payload(number=1, category="inconnue"))
    assert response.status_code == 422


def test_update_card_returns_200_and_replaces_the_card(
    admin_client, repository, make_card, make_payload
):
    repository.add(make_card(number=1))
    response = admin_client.put("/cards/1", json=make_payload(name="Nouveau nom"))
    assert response.status_code == 200
    assert repository.get(1).name == "Nouveau nom"


def test_update_card_returns_404_when_unknown(admin_client, make_payload):
    response = admin_client.put("/cards/99", json=make_payload())
    assert response.status_code == 404


def test_update_card_returns_422_when_data_is_invalid(
    admin_client, repository, make_card, make_payload
):
    repository.add(make_card(number=1))
    response = admin_client.put("/cards/1", json=make_payload(hp=0))
    assert response.status_code == 422
    assert repository.get(1).stats.hp == 100


def test_create_card_returns_401_without_token(api_client, make_payload):
    response = api_client.post("/cards", json=make_payload(number=1))
    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_create_card_returns_401_with_an_invalid_token(api_client, make_payload):
    headers = {"Authorization": "Bearer pas-un-jeton"}
    response = api_client.post("/cards", json=make_payload(number=1), headers=headers)
    assert response.status_code == 401


def test_create_card_returns_403_for_a_collector(api_client, collector_headers, make_payload):
    response = api_client.post("/cards", json=make_payload(number=1), headers=collector_headers)
    assert response.status_code == 403


def test_create_card_stores_nothing_when_forbidden(
    api_client, repository, collector_headers, make_payload
):
    api_client.post("/cards", json=make_payload(number=1), headers=collector_headers)
    assert repository.list_all() == []


def test_update_card_returns_401_without_token(api_client, make_payload):
    assert api_client.put("/cards/1", json=make_payload()).status_code == 401


def test_update_card_returns_403_for_a_collector(
    api_client, repository, make_card, collector_headers, make_payload
):
    repository.add(make_card(number=1))
    response = api_client.put("/cards/1", json=make_payload(), headers=collector_headers)
    assert response.status_code == 403
    assert repository.get(1).name == "Busson"


def test_read_routes_stay_public(api_client):
    assert api_client.get("/cards").status_code == 200
