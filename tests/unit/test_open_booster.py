from datetime import timedelta

import pytest

from src.monapp.domain.booster import BoosterType
from src.monapp.domain.errors import (
    InsufficientBalanceError,
    NoFreeBoosterError,
    UserNotFoundError,
)
from src.monapp.domain.user import INITIAL_BALANCE, Role, User

CLASSIC_ROLLS = (0.0, 0.9) * 4 + (0.0, 0.0)
PREMIUM_ROLLS = (0.0, 0.9) * 5


@pytest.mark.parametrize(
    ("booster_type", "rolls", "expected_numbers"),
    [
        (BoosterType.CLASSIC, CLASSIC_ROLLS, [2, 2, 2, 2, 3]),
        (BoosterType.PREMIUM, PREMIUM_ROLLS, [3, 3, 3, 3, 3]),
    ],
    ids=["classic", "premium"],
)
def test_open_free_returns_slot_cards_and_consumes_stock(
    make_open_booster,
    collector,
    seed_catalog,
    collection_repository,
    stock_repository,
    user_repository,
    booster_type,
    rolls,
    expected_numbers,
):
    seed_catalog()
    cards = make_open_booster(*rolls).execute(collector.id, booster_type, free=True)
    assert expected_numbers == [card.card_number for card in cards]
    assert expected_numbers == [
        instance.card_number for instance in collection_repository.list_for_owner(collector.id)
    ]
    assert stock_repository.find_for_owner(collector.id).pending == 0
    assert user_repository.find_by_id(collector.id).balance == INITIAL_BALANCE


@pytest.mark.parametrize(
    ("booster_type", "rolls", "price"),
    [
        (BoosterType.CLASSIC, CLASSIC_ROLLS, 50),
        (BoosterType.PREMIUM, PREMIUM_ROLLS, 200),
    ],
    ids=["classic", "premium"],
)
def test_open_paid_debits_price_without_touching_stock(
    make_open_booster,
    collector,
    seed_catalog,
    stock_repository,
    user_repository,
    booster_type,
    rolls,
    price,
):
    seed_catalog()
    cards = make_open_booster(*rolls).execute(collector.id, booster_type, free=False)
    assert len(cards) == 5
    assert INITIAL_BALANCE - price == user_repository.find_by_id(collector.id).balance
    assert stock_repository.find_for_owner(collector.id).pending == 1


def test_open_free_with_empty_stock_raises(
    make_open_booster,
    collector,
    make_booster_stock,
    stock_repository,
    collection_repository,
    user_repository,
):
    stock_repository.save(make_booster_stock(owner_id=collector.id, pending=0))
    use_case = make_open_booster(*CLASSIC_ROLLS)
    with pytest.raises(NoFreeBoosterError):
        use_case.execute(collector.id, BoosterType.CLASSIC, free=True)
    assert collection_repository.list_for_owner(collector.id) == []
    assert user_repository.find_by_id(collector.id).balance == INITIAL_BALANCE


def test_open_free_recharges_lazily_before_opening(
    make_open_booster,
    collector,
    clock,
    make_booster_stock,
    stock_repository,
    seed_catalog,
):
    stock_repository.save(
        make_booster_stock(
            owner_id=collector.id,
            pending=0,
            next_recharge_at=clock.now() - timedelta(hours=13),
        )
    )
    seed_catalog()
    cards = make_open_booster(*CLASSIC_ROLLS).execute(collector.id, BoosterType.CLASSIC, free=True)
    assert [card.card_number for card in cards] == [2, 2, 2, 2, 3]
    assert stock_repository.find_for_owner(collector.id).pending == 1


def test_open_free_without_stock_raises(make_open_booster, user_repository):
    user_repository.save(
        User(
            id="u2",
            username="nouveau",
            password_hash="hashed:motdepasse1",
            role=Role.COLLECTOR,
        )
    )
    use_case = make_open_booster(*CLASSIC_ROLLS)
    with pytest.raises(NoFreeBoosterError):
        use_case.execute("u2", BoosterType.CLASSIC, free=True)


def test_open_paid_with_insufficient_balance_raises(make_open_booster, user_repository):
    user_repository.save(
        User(
            id="u2",
            username="pauvre",
            password_hash="hashed:motdepasse1",
            role=Role.COLLECTOR,
            balance=10,
        )
    )
    use_case = make_open_booster(*CLASSIC_ROLLS)
    with pytest.raises(InsufficientBalanceError):
        use_case.execute("u2", BoosterType.CLASSIC, free=False)
    assert user_repository.find_by_id("u2").balance == 10


@pytest.mark.parametrize("free", [True, False], ids=["free", "paid"])
def test_open_unknown_user_raises(make_open_booster, free):
    use_case = make_open_booster(*CLASSIC_ROLLS)
    with pytest.raises(UserNotFoundError):
        use_case.execute("inconnu", BoosterType.CLASSIC, free=free)
