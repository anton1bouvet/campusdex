import pytest


@pytest.fixture
def make_payload():
    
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


def test_create_card_returns_201_and_the_card(api_client, make_payload):
    response = api_client.post("/cards", json=make_payload(number=5))
    assert response.status_code == 201
    assert response.json()["number"] == 5


def test_create_card_stores_the_card_in_the_catalog(
    api_client, repository, make_payload
):
    api_client.post("/cards", json=make_payload(number=5))
    assert repository.get(5).name == "Busson"


def test_create_card_returns_409_when_number_is_taken(api_client, make_payload):
    api_client.post("/cards", json=make_payload(number=1))
    response = api_client.post("/cards", json=make_payload(number=1))
    assert response.status_code == 409


def test_create_card_returns_422_when_hp_is_not_positive(api_client, make_payload):
    response = api_client.post("/cards", json=make_payload(number=1, hp=0))
    assert response.status_code == 422


def test_create_card_returns_422_for_teacher_without_subject(
    api_client, make_payload
):
    response = api_client.post("/cards", json=make_payload(number=1, subject=None))
    assert response.status_code == 422


def test_create_card_returns_422_for_unknown_category(api_client, make_payload):
    response = api_client.post(
        "/cards", json=make_payload(number=1, category="inconnue")
    )
    assert response.status_code == 422


def test_update_card_returns_200_and_replaces_the_card(
    api_client, repository, make_card, make_payload
):
    repository.add(make_card(number=1))
    response = api_client.put("/cards/1", json=make_payload(name="Nouveau nom"))
    assert response.status_code == 200
    assert repository.get(1).name == "Nouveau nom"


def test_update_card_returns_404_when_unknown(api_client, make_payload):
    response = api_client.put("/cards/99", json=make_payload())
    assert response.status_code == 404


def test_update_card_returns_422_when_data_is_invalid(
    api_client, repository, make_card, make_payload
):
    repository.add(make_card(number=1))
    response = api_client.put("/cards/1", json=make_payload(hp=0))
    assert response.status_code == 422
    assert repository.get(1).stats.hp == 100