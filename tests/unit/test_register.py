import pytest

from src.monapp.domain.errors import InvalidUserError, UserAlreadyExistsError
from src.monapp.domain.user import Role


def test_register_creates_a_collector_by_default(register):
    user = register.execute("thomas", "motdepasse1")
    assert user.role is Role.COLLECTOR


def test_register_can_create_an_admin(register):
    user = register.execute("chef", "motdepasse1", Role.ADMIN)
    assert user.is_admin


def test_register_does_not_store_the_password_as_given(register, user_repository):
    register.execute("thomas", "motdepasse1")
    stored = user_repository.find_by_username("thomas")
    assert stored.password_hash != "motdepasse1"


def test_register_normalizes_the_username(register):
    assert register.execute("  Thomas ", "motdepasse1").username == "thomas"


def test_register_fails_when_username_is_taken_whatever_the_case(register):
    register.execute("thomas", "motdepasse1")
    with pytest.raises(UserAlreadyExistsError):
        register.execute("THOMAS", "autremdp12")


def test_register_fails_when_password_is_too_short(register):
    with pytest.raises(InvalidUserError):
        register.execute("thomas", "court")


def test_register_stores_nothing_when_password_is_too_short(register, user_repository):
    with pytest.raises(InvalidUserError):
        register.execute("thomas", "court")
    assert user_repository.find_by_username("thomas") is None


def test_register_grants_the_initial_balance(register):
    assert register.execute("thomas", "motdepasse1").balance == 500


def test_register_creates_an_initial_booster_stock(register, stock_repository):
    user = register.execute("thomas", "motdepasse1")
    stock = stock_repository.find_for_owner(user.id)
    assert stock is not None
    assert stock.pending == 1
