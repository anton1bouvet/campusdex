from dataclasses import dataclass

from src.monapp.domain.card import Card, Category, Effect, Rarity, Stats, Subject
from src.monapp.domain.errors import InvalidCardError


@dataclass(frozen=True)
class CardData:

    number: int
    name: str
    description: str
    category: Category
    rarity: Rarity
    subject: Subject | None = None
    hp: int | None = None
    attack: int | None = None
    effect: Effect | None = None

    def to_card(self) -> Card:

        return Card(
            number=self.number,
            name=self.name,
            description=self.description,
            category=self.category,
            rarity=self.rarity,
            subject=self.subject,
            stats=self._stats(),
            effect=self.effect,
        )

    def _stats(self) -> Stats | None:
        if self.hp is None and self.attack is None:
            return None
        if self.hp is None or self.attack is None:
            raise InvalidCardError("Les PV et l'attaque vont ensemble.")
        return Stats(hp=self.hp, attack=self.attack)
