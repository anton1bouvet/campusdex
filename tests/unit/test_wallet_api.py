import pytest

from src.monapp.domain.user import DAILY_REWARD, INITIAL_BALANCE


def test_wallet_returns_my_balance(api_client, collector_headers):
    response = api_client.get("/wallet", headers=collector_headers)
    assert response.status_code == 200
    assert response.json() == {"balance": INITIAL_BALANCE}


def test_wallet_returns_401_without_token(api_client):
    assert api_client.get("/wallet").status_code == 401


def test_daily_reward_credits_the_balance(
    api_client, collector, collector_headers, user_repository
):
    response = api_client.post("/wallet/daily", headers=collector_headers)
    assert response.status_code == 200
    assert response.json() == {"balance": INITIAL_BALANCE + DAILY_REWARD}
    assert user_repository.find_by_id(collector.id).balance == INITIAL_BALANCE + DAILY_REWARD


def test_daily_reward_returns_409_when_already_claimed(api_client, collector_headers):
    api_client.post("/wallet/daily", headers=collector_headers)
    response = api_client.post("/wallet/daily", headers=collector_headers)
    assert response.status_code == 409


def test_daily_reward_returns_401_without_token(api_client):
    assert api_client.post("/wallet/daily").status_code == 401


def test_admin_credit_returns_the_new_balance(
    api_client, collector, admin_headers, user_repository
):
    response = api_client.post(
        f"/admin/users/{collector.id}/wallet",
        json={"amount": 100},
        headers=admin_headers,
    )
    assert response.status_code == 200
    assert response.json() == {"balance": INITIAL_BALANCE + 100}
    assert user_repository.find_by_id(collector.id).balance == INITIAL_BALANCE + 100


def test_admin_credit_returns_403_for_a_collector(api_client, collector, collector_headers):
    response = api_client.post(
        f"/admin/users/{collector.id}/wallet",
        json={"amount": 100},
        headers=collector_headers,
    )
    assert response.status_code == 403


def test_admin_credit_returns_401_without_token(api_client, collector):
    response = api_client.post(f"/admin/users/{collector.id}/wallet", json={"amount": 100})
    assert response.status_code == 401


def test_admin_credit_returns_404_for_an_unknown_user(api_client, admin_headers):
    response = api_client.post(
        "/admin/users/fantome/wallet", json={"amount": 100}, headers=admin_headers
    )
    assert response.status_code == 404


@pytest.mark.parametrize("amount", [0, -10], ids=["zero", "negative"])
def test_admin_credit_returns_422_for_a_non_positive_amount(
    api_client, collector, admin_headers, user_repository, amount
):
    response = api_client.post(
        f"/admin/users/{collector.id}/wallet",
        json={"amount": amount},
        headers=admin_headers,
    )
    assert response.status_code == 422
    assert user_repository.find_by_id(collector.id).balance == INITIAL_BALANCE
