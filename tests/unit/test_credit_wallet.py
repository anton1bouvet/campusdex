import pytest

from src.monapp.domain.errors import (
    InvalidAmountError,
    PermissionDeniedError,
    UserNotFoundError,
)


def test_admin_credits_a_collector(credit_wallet, admin, collector, user_repository):
    updated = credit_wallet.execute(admin.id, collector.id, 200)
    assert updated.balance == collector.balance + 200
    assert user_repository.find_by_id(collector.id).balance == collector.balance + 200


def test_credit_wallet_fails_when_caller_is_not_an_admin(credit_wallet, collector, register):
    other_collector = register.execute("marcel", "motdepasse1")
    with pytest.raises(PermissionDeniedError):
        credit_wallet.execute(other_collector.id, collector.id, 200)


def test_credit_wallet_fails_when_target_user_is_unknown(credit_wallet, admin):
    with pytest.raises(UserNotFoundError):
        credit_wallet.execute(admin.id, "fantome", 200)


def test_credit_wallet_fails_when_admin_is_unknown(credit_wallet, collector):
    with pytest.raises(UserNotFoundError):
        credit_wallet.execute("fantome", collector.id, 200)


def test_credit_wallet_fails_when_amount_is_not_positive(credit_wallet, admin, collector):
    with pytest.raises(InvalidAmountError):
        credit_wallet.execute(admin.id, collector.id, 0)
    with pytest.raises(InvalidAmountError):
        credit_wallet.execute(admin.id, collector.id, -50)
