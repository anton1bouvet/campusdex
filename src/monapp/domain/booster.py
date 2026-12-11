from enum import Enum

from src.monapp.domain.card import Card, Rarity

Distribution = tuple[tuple[Rarity, int], ...]

PER_MILLE = 1000

FULL_DISTRIBUTION: Distribution = (
    (Rarity.COMMON, 750),
    (Rarity.RARE, 200),
    (Rarity.EPIC, 40),
    (Rarity.LEGENDARY, 10),
)

RARE_OR_BETTER: Distribution = (
    (Rarity.RARE, 800),
    (Rarity.EPIC, 160),
    (Rarity.LEGENDARY, 40),
)


class BoosterType(Enum):
    CLASSIC = "classic"
    PREMIUM = "premium"


SLOT_DISTRIBUTIONS: dict[BoosterType, tuple[Distribution, ...]] = {
    BoosterType.CLASSIC: (FULL_DISTRIBUTION,) * 4 + (RARE_OR_BETTER,),
    BoosterType.PREMIUM: (RARE_OR_BETTER,) * 5,
}

PRICES: dict[BoosterType, int] = {
    BoosterType.CLASSIC: 50,
    BoosterType.PREMIUM: 200,
}


def pick_rarity(distribution: Distribution, roll: float) -> Rarity:
    threshold = roll * PER_MILLE
    cumulative = 0
    for rarity, weight in distribution:
        cumulative += weight
        if threshold < cumulative:
            return rarity
    return distribution[-1][0]


def pick_card(pool: list[Card], roll: float) -> Card:
    if not pool:
        raise ValueError("Le pool de cartes est vide.")
    index = min(int(roll * len(pool)), len(pool) - 1)
    return pool[index]


_RARITY_ORDER = (Rarity.LEGENDARY, Rarity.EPIC, Rarity.RARE, Rarity.COMMON)


def pool_for_rarity(catalog: list[Card], rarity: Rarity) -> list[Card]:
    if not catalog:
        raise ValueError("Le catalogue est vide.")
    pool = [card for card in catalog if card.rarity is rarity]
    if pool:
        return pool
    rank = _RARITY_ORDER.index(rarity)
    better = _RARITY_ORDER[:rank]
    worse = _RARITY_ORDER[rank + 1 :]
    for candidate in better + worse:
        pool = [card for card in catalog if card.rarity is candidate]
        if pool:
            return pool
    raise ValueError("Aucune carte dans le catalogue.")  # pragma: no cover
