from datetime import timedelta

CREDENTIALS = {"username": "thomas", "password": "motdepasse1"}


def test_register_returns_201_and_a_collector(api_client):
    response = api_client.post("/auth/register", json=CREDENTIALS)
    assert response.status_code == 201
    assert response.json()["username"] == "thomas"
    assert response.json()["role"] == "collector"


def test_register_never_exposes_the_password(api_client):
    response = api_client.post("/auth/register", json=CREDENTIALS)
    assert "password" not in response.text


def test_register_ignores_a_role_sent_by_the_client(api_client):
    response = api_client.post("/auth/register", json={**CREDENTIALS, "role": "admin"})
    assert response.json()["role"] == "collector"


def test_register_returns_409_when_username_is_taken(api_client):
    api_client.post("/auth/register", json=CREDENTIALS)
    response = api_client.post("/auth/register", json=CREDENTIALS)
    assert response.status_code == 409


def test_register_returns_422_when_password_is_too_short(api_client):
    response = api_client.post("/auth/register", json={"username": "thomas", "password": "court"})
    assert response.status_code == 422


def test_login_returns_a_bearer_token(api_client, collector):
    response = api_client.post("/auth/login", json=CREDENTIALS)
    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]


def test_login_returns_401_for_a_wrong_password(api_client, collector):
    response = api_client.post(
        "/auth/login", json={"username": "thomas", "password": "mauvaismdp1"}
    )
    assert response.status_code == 401
    assert response.headers["WWW-Authenticate"] == "Bearer"


def test_login_returns_401_for_an_unknown_user(api_client):
    assert api_client.post("/auth/login", json=CREDENTIALS).status_code == 401


def test_me_returns_the_logged_user(api_client, collector, collector_headers):
    response = api_client.get("/me", headers=collector_headers)
    assert response.status_code == 200
    assert response.json()["id"] == collector.id


def test_me_works_with_a_token_obtained_by_login(api_client, collector):
    token = api_client.post("/auth/login", json=CREDENTIALS).json()["access_token"]
    response = api_client.get("/me", headers={"Authorization": f"Bearer {token}"})
    assert response.json()["username"] == "thomas"


def test_me_returns_401_without_token(api_client):
    assert api_client.get("/me").status_code == 401


def test_me_returns_401_when_token_is_expired(api_client, collector, token_service, clock):
    token = token_service.issue(collector.id)
    clock.advance(timedelta(hours=2))
    response = api_client.get("/me", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 401
