from datetime import timedelta

import jwt
import pytest

from src.monapp.domain.errors import InvalidTokenError
from src.monapp.infrastructure.jwt_token_service import JwtTokenService


def test_issued_token_gives_back_the_user_id(token_service):
    assert token_service.read_user_id(token_service.issue("u1")) == "u1"


def test_token_is_still_valid_just_before_expiry(token_service, clock):
    token = token_service.issue("u1")
    clock.advance(timedelta(minutes=59))
    assert token_service.read_user_id(token) == "u1"


def test_token_is_rejected_after_expiry(token_service, clock):
    token = token_service.issue("u1")
    clock.advance(timedelta(minutes=61))
    with pytest.raises(InvalidTokenError):
        token_service.read_user_id(token)


def test_token_signed_with_another_secret_is_rejected(token_service, clock):
    other = JwtTokenService("another-secret-another-secret-0123456789", clock, timedelta(hours=1))
    token = other.issue("u1")
    with pytest.raises(InvalidTokenError):
        token_service.read_user_id(token)


def test_unsigned_token_is_rejected(token_service, clock):
    payload = {"sub": "u1", "exp": clock.now() + timedelta(hours=1)}
    forged = jwt.encode(payload, None, algorithm="none")
    with pytest.raises(InvalidTokenError):
        token_service.read_user_id(forged)


def test_malformed_token_is_rejected(token_service):
    with pytest.raises(InvalidTokenError):
        token_service.read_user_id("pas-un-jeton")
