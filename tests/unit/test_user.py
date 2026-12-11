from datetime import UTC, datetime, timedelta

import pytest

from src.monapp.domain.errors import (
    InsufficientBalanceError,
    InvalidAmountError,
    InvalidUserError,
    NoDailyRewardError,
)
from src.monapp.domain.user import (
    DAILY_REWARD,
    MIN_PASSWORD_LENGTH,
    Role,
    User,
    check_password_strength,
    normalize_username,
)

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def make_user(**overrides):
    data = {
        "id": "u1",
        "username": "thomas",
        "password_hash": "h",
        "role": Role.COLLECTOR,
    }
    return User(**{**data, **overrides})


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


def test_user_starts_with_a_zero_balance():
    assert make_user().balance == 0


def test_user_creation_fails_when_balance_is_negative():
    with pytest.raises(InvalidUserError):
        make_user(balance=-1)


def test_credit_returns_a_new_user_with_added_balance():
    user = make_user(balance=100)
    updated = user.credit(50)
    assert updated.balance == 150
    assert user.balance == 100


def test_credit_fails_when_amount_is_not_positive():
    user = make_user()
    with pytest.raises(InvalidAmountError):
        user.credit(0)
    with pytest.raises(InvalidAmountError):
        user.credit(-10)


def test_debit_returns_a_new_user_with_reduced_balance():
    user = make_user(balance=100)
    updated = user.debit(30)
    assert updated.balance == 70
    assert user.balance == 100


def test_debit_fails_when_the_balance_is_insufficient():
    user = make_user(balance=100)
    with pytest.raises(InsufficientBalanceError):
        user.debit(150)
    assert user.balance == 100


def test_debit_fails_when_amount_is_not_positive():
    user = make_user()
    with pytest.raises(InvalidAmountError):
        user.debit(0)
    with pytest.raises(InvalidAmountError):
        user.debit(-10)


def test_user_can_claim_the_daily_reward_initially():
    assert make_user().can_claim_daily_reward(NOW)


def test_claim_daily_reward_grants_the_reward_and_records_the_time():
    claimed = make_user().claim_daily_reward(NOW)
    assert claimed.balance == DAILY_REWARD
    assert claimed.last_daily_claim == NOW


def test_user_cannot_claim_twice_within_24_hours():
    claimed = make_user().claim_daily_reward(NOW)
    assert not claimed.can_claim_daily_reward(NOW + timedelta(hours=23, minutes=59))


def test_user_can_claim_again_after_24_hours():
    claimed = make_user().claim_daily_reward(NOW)
    assert claimed.can_claim_daily_reward(NOW + timedelta(hours=24))


def test_claim_daily_reward_fails_when_the_window_has_not_elapsed():
    claimed = make_user().claim_daily_reward(NOW)
    later = NOW + timedelta(hours=23)
    with pytest.raises(NoDailyRewardError):
        claimed.claim_daily_reward(later)
