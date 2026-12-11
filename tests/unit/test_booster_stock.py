from datetime import UTC, datetime, timedelta

import pytest

from src.monapp.domain.booster_stock import (
    INITIAL_PENDING,
    MAX_PENDING,
    RECHARGE_WINDOW,
    BoosterStock,
)
from src.monapp.domain.errors import NoFreeBoosterError

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


def test_the_rules_are_the_ones_of_the_adr():
    assert INITIAL_PENDING == 1
    assert MAX_PENDING == 2
    assert timedelta(hours=12) == RECHARGE_WINDOW


def test_the_initial_stock_grants_one_booster_and_schedules_the_recharge():
    stock = BoosterStock.initial("thomas", NOW)
    assert stock.pending == 1
    assert stock.next_recharge_at == NOW + RECHARGE_WINDOW


def test_stock_creation_fails_when_pending_is_out_of_bounds(make_booster_stock):
    with pytest.raises(ValueError):
        make_booster_stock(pending=3)
    with pytest.raises(ValueError):
        make_booster_stock(pending=-1)


def test_recharged_does_nothing_before_the_window(make_booster_stock):
    stock = make_booster_stock(pending=1, next_recharge_at=NOW + timedelta(hours=3))
    recharged = stock.recharged(NOW)
    assert recharged.pending == 1
    assert recharged.next_recharge_at == NOW + timedelta(hours=3)


def test_recharged_adds_a_booster_at_the_window(make_booster_stock):
    stock = make_booster_stock(pending=1, next_recharge_at=NOW + timedelta(hours=3))
    recharged = stock.recharged(NOW + timedelta(hours=3))
    assert recharged.pending == 2
    assert recharged.next_recharge_at is None


def test_recharged_caps_at_the_maximum(make_booster_stock):
    stock = make_booster_stock(pending=1, next_recharge_at=NOW + timedelta(hours=3))
    recharged = stock.recharged(NOW + timedelta(hours=72))
    assert recharged.pending == 2
    assert recharged.next_recharge_at is None


def test_recharged_returns_the_same_object_when_the_stock_is_paused(make_booster_stock):
    stock = make_booster_stock(pending=2, next_recharge_at=None)

    assert stock.recharged(datetime(2026, 1, 5, tzinfo=UTC)) is stock


def test_recharged_reschedules_the_next_window_when_the_cap_is_not_reached(make_booster_stock):
    stock = make_booster_stock(pending=0, next_recharge_at=NOW + timedelta(hours=3))
    recharged = stock.recharged(NOW + timedelta(hours=10))
    assert recharged.pending == 1
    assert recharged.next_recharge_at == NOW + timedelta(hours=15)


def test_take_consumes_a_pending_booster(make_booster_stock):
    stock = make_booster_stock(pending=1, next_recharge_at=NOW + timedelta(hours=3))
    taken = stock.take(NOW)
    assert taken.pending == 0
    assert taken.next_recharge_at == NOW + timedelta(hours=3)


def test_take_restarts_the_recharge_when_the_stock_was_full(make_booster_stock):
    stock = make_booster_stock(pending=2, next_recharge_at=None)
    taken = stock.take(NOW)
    assert taken.pending == 1
    assert taken.next_recharge_at == NOW + RECHARGE_WINDOW


def test_take_fails_when_the_stock_is_empty(make_booster_stock):
    stock = make_booster_stock(pending=0, next_recharge_at=NOW + timedelta(hours=5))
    with pytest.raises(NoFreeBoosterError):
        stock.take(NOW)


def test_take_returns_a_new_stock_and_leaves_the_original_untouched(make_booster_stock):
    stock = make_booster_stock(pending=1)
    taken = stock.take(NOW)
    assert stock.pending == 1
    assert taken.pending == 0
