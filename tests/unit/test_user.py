import pytest

from src.monapp.domain.errors import InvalidUserError
from src.monapp.domain.user import (
    MIN_PASSWORD_LENGTH,
    Role,
    User,
    check_password_strength,
    normalize_username,
)


def test_user_creation_fails_when_username_is_too_short():
    with pytest.raises(InvalidUserError):
        User(id="u1", username="ab", password_hash="h", role=Role.COLLECTOR)


@pytest.mark.parametrize("role, expected", [(Role.ADMIN, True), (Role.COLLECTOR, False)])
def test_user_is_admin_only_for_admin_role(role, expected):
    user = User(id="u1", username="thomas", password_hash="h", role=role)
    assert user.is_admin is expected


def test_check_password_strength_fails_when_password_is_too_short():
    with pytest.raises(InvalidUserError):
        check_password_strength("a" * (MIN_PASSWORD_LENGTH - 1))


def test_check_password_strength_accepts_minimum_length():
    check_password_strength("a" * MIN_PASSWORD_LENGTH)


def test_normalize_username_trims_and_lowercases():
    assert normalize_username("  Thomas ") == "thomas"
