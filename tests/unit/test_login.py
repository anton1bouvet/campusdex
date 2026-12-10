import pytest

from src.monapp.application.login import Login
from src.monapp.domain.errors import InvalidCredentialsError


@pytest.fixture
def login(user_repository, hasher, token_service) -> Login:
    return Login(user_repository, hasher, token_service)


def test_login_returns_a_token_for_valid_credentials(register, login, token_service):
    user = register.execute("thomas", "motdepasse1")
    token = login.execute("thomas", "motdepasse1")
    assert token_service.read_user_id(token) == user.id


def test_login_accepts_the_username_in_any_case(register, login):
    register.execute("thomas", "motdepasse1")
    assert login.execute("THOMAS", "motdepasse1")


def test_login_fails_when_password_is_wrong(register, login):
    register.execute("thomas", "motdepasse1")
    with pytest.raises(InvalidCredentialsError):
        login.execute("thomas", "mauvaismdp1")


def test_login_fails_when_username_is_unknown(login):
    with pytest.raises(InvalidCredentialsError):
        login.execute("inconnu", "motdepasse1")


def test_login_error_does_not_reveal_which_part_is_wrong(register, login):
    register.execute("thomas", "motdepasse1")
    with pytest.raises(InvalidCredentialsError) as unknown:
        login.execute("inconnu", "motdepasse1")
    with pytest.raises(InvalidCredentialsError) as wrong:
        login.execute("thomas", "mauvaismdp1")
    assert str(unknown.value) == str(wrong.value)
