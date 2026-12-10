from datetime import timedelta

import pytest

from src.monapp.application.authenticate import Authenticate
from src.monapp.domain.errors import InvalidTokenError


@pytest.fixture
def authenticate(user_repository, token_service) -> Authenticate:
    return Authenticate(user_repository, token_service)


def test_authenticate_returns_the_user_of_a_valid_token(register, authenticate, token_service):
    user = register.execute("thomas", "motdepasse1")
    assert authenticate.execute(token_service.issue(user.id)) == user


def test_authenticate_fails_for_a_malformed_token(authenticate):
    with pytest.raises(InvalidTokenError):
        authenticate.execute("pas-un-jeton")


def test_authenticate_fails_when_token_is_expired(register, authenticate, token_service, clock):
    user = register.execute("thomas", "motdepasse1")
    token = token_service.issue(user.id)
    clock.advance(timedelta(hours=2))
    with pytest.raises(InvalidTokenError):
        authenticate.execute(token)


def test_authenticate_fails_when_user_does_not_exist(authenticate, token_service):
    token = token_service.issue("fantome")
    with pytest.raises(InvalidTokenError):
        authenticate.execute(token)
