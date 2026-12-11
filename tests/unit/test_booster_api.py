from src.monapp.domain.user import INITIAL_BALANCE, Role, User

PREMIUM_PRICE = 200


def test_boosters_are_public(api_client):
    response = api_client.get("/boosters")
    assert response.status_code == 200
    assert response.json() == [
        {"type": "classic", "price": 50},
        {"type": "premium", "price": 200},
    ]


def test_open_free_returns_five_instances(
    api_client,
    seed_catalog,
    collector,
    collector_headers,
    collection_repository,
    stock_repository,
):
    seed_catalog()
    response = api_client.post(
        "/boosters/classic/open", json={"free": True}, headers=collector_headers
    )
    assert response.status_code == 200
    assert len(response.json()) == 5
    assert len(collection_repository.list_for_owner(collector.id)) == 5
    assert stock_repository.find_for_owner(collector.id).pending == 0


def test_open_free_returns_409_when_stock_is_empty(
    api_client, collector, collector_headers, make_booster_stock, stock_repository
):
    stock_repository.save(make_booster_stock(owner_id=collector.id, pending=0))
    response = api_client.post(
        "/boosters/classic/open", json={"free": True}, headers=collector_headers
    )
    assert response.status_code == 409


def test_open_paid_debits_the_price(
    api_client,
    seed_catalog,
    collector,
    collector_headers,
    user_repository,
    stock_repository,
):
    seed_catalog()
    response = api_client.post(
        "/boosters/premium/open", json={"free": False}, headers=collector_headers
    )
    assert response.status_code == 200
    assert len(response.json()) == 5
    assert user_repository.find_by_id(collector.id).balance == INITIAL_BALANCE - PREMIUM_PRICE
    assert stock_repository.find_for_owner(collector.id).pending == 1


def test_open_paid_returns_409_when_balance_is_insufficient(
    api_client, user_repository, token_service
):
    user_repository.save(
        User(
            id="u2",
            username="pauvre",
            password_hash="hashed:motdepasse1",
            role=Role.COLLECTOR,
            balance=10,
        )
    )
    headers = {"Authorization": f"Bearer {token_service.issue('u2')}"}
    response = api_client.post("/boosters/classic/open", json={"free": False}, headers=headers)
    assert response.status_code == 409


def test_open_returns_401_without_token(api_client):
    response = api_client.post("/boosters/classic/open", json={"free": True})
    assert response.status_code == 401


def test_open_returns_404_for_an_unknown_type(api_client, collector_headers):
    response = api_client.post(
        "/boosters/legendaire/open", json={"free": True}, headers=collector_headers
    )
    assert response.status_code == 404
