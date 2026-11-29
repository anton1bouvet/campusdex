from src.monapp.domain.card import Category


def test_list_cards_returns_all_cards_sorted(api_client, repository, make_card):
    repository.add(make_card(number=2))
    repository.add(make_card(number=1))
    response = api_client.get("/cards")
    assert response.status_code == 200
    assert [card["number"] for card in response.json()] == [1, 2]


def test_list_cards_filters_by_category(api_client, repository, make_card):
    repository.add(make_card(number=1))
    repository.add(make_card(number=2, category=Category.PLACE, subject=None))
    response = api_client.get("/cards", params={"category": "place"})
    assert [card["number"] for card in response.json()] == [2]


def test_list_cards_rejects_unknown_category(api_client):
    response = api_client.get("/cards", params={"category": "inconnue"})
    assert response.status_code == 422


def test_get_card_returns_card_details(api_client, repository, make_card):
    repository.add(make_card(number=7, name="Leroux"))
    response = api_client.get("/cards/7")
    assert response.status_code == 200
    assert response.json()["name"] == "Leroux"
    assert response.json()["hp"] == 100


def test_get_card_returns_404_when_unknown(api_client):
    response = api_client.get("/cards/99")
    assert response.status_code == 404
