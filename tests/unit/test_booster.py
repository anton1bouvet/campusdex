import pytest

from src.monapp.domain.booster import (
    FULL_DISTRIBUTION,
    RARE_OR_BETTER,
    SLOT_DISTRIBUTIONS,
    BoosterType,
    pick_card,
    pick_rarity,
    pool_for_rarity,
)
from src.monapp.domain.card import Rarity


def test_pick_rarity_returns_common_at_lower_bound():
    assert pick_rarity(FULL_DISTRIBUTION, 0.0) is Rarity.COMMON


def test_pick_rarity_returns_common_just_below_first_boundary():
    assert pick_rarity(FULL_DISTRIBUTION, 0.749999) is Rarity.COMMON


def test_pick_rarity_returns_rare_at_first_boundary():
    assert pick_rarity(FULL_DISTRIBUTION, 0.75) is Rarity.RARE


def test_pick_rarity_returns_epic_at_second_boundary():
    assert pick_rarity(FULL_DISTRIBUTION, 0.95) is Rarity.EPIC


def test_pick_rarity_returns_legendary_for_high_roll():
    assert pick_rarity(FULL_DISTRIBUTION, 0.9999) is Rarity.LEGENDARY


def test_rare_or_better_distribution_never_returns_common():
    assert pick_rarity(RARE_OR_BETTER, 0.0) is Rarity.RARE
    assert pick_rarity(RARE_OR_BETTER, 0.79) is Rarity.RARE


def test_rare_or_better_distribution_maps_epic_and_legendary_boundaries():
    assert pick_rarity(RARE_OR_BETTER, 0.80) is Rarity.EPIC
    assert pick_rarity(RARE_OR_BETTER, 0.96) is Rarity.LEGENDARY


def test_classic_booster_has_five_slots_with_one_guaranteed_rare():
    slots = SLOT_DISTRIBUTIONS[BoosterType.CLASSIC]
    assert len(slots) == 5
    assert slots[:4] == (FULL_DISTRIBUTION,) * 4
    assert slots[4] == RARE_OR_BETTER


def test_premium_booster_draws_every_slot_from_rare_or_better():
    slots = SLOT_DISTRIBUTIONS[BoosterType.PREMIUM]
    assert len(slots) == 5
    assert slots == (RARE_OR_BETTER,) * 5


def test_pick_card_selects_the_first_card_at_lower_bound(make_card):
    pool = [make_card(number=1), make_card(number=2)]
    assert pick_card(pool, 0.0) is pool[0]


def test_pick_card_selects_the_last_card_for_high_roll(make_card):
    pool = [make_card(number=1), make_card(number=2)]
    assert pick_card(pool, 0.99) is pool[1]


def test_pool_for_rarity_keeps_only_cards_of_the_requested_rarity(make_card):
    catalog = [
        make_card(number=1, rarity=Rarity.COMMON),
        make_card(number=2, rarity=Rarity.RARE),
        make_card(number=3, rarity=Rarity.RARE),
    ]
    pool = pool_for_rarity(catalog, Rarity.RARE)
    assert [card.number for card in pool] == [2, 3]


def test_pool_for_rarity_falls_back_to_the_best_available_rarity(make_card):
    catalog = [
        make_card(number=1, rarity=Rarity.COMMON),
        make_card(number=2, rarity=Rarity.EPIC),
    ]
    pool = pool_for_rarity(catalog, Rarity.LEGENDARY)
    assert [card.number for card in pool] == [2]


def test_pool_for_rarity_falls_back_down_when_nothing_is_better(make_card):
    catalog = [make_card(number=1, rarity=Rarity.COMMON)]
    pool = pool_for_rarity(catalog, Rarity.LEGENDARY)
    assert [card.number for card in pool] == [1]


def test_pool_for_rarity_fails_when_the_catalog_is_empty():
    with pytest.raises(ValueError):
        pool_for_rarity([], Rarity.COMMON)


def test_pick_card_fails_when_the_pool_is_empty():
    with pytest.raises(ValueError):
        pick_card([], 0.5)


def test_pick_rarity_returns_the_last_rarity_beyond_the_distribution():
    assert pick_rarity(RARE_OR_BETTER, 2.0) is Rarity.LEGENDARY
