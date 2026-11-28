
from dataclasses import dataclass

from src.monapp.domain.card import Card, Category, Rarity, Stats, Subject


@dataclass(frozen=True)
class CardData:
    """Cards wanted infos"""

    number: int
    name: str
    description: str
    category: Category
    subject: Subject | None
    rarity: Rarity
    hp: int
    attack: int

    def to_card(self) -> Card:
        
        return Card(
            number=self.number,
            name=self.name,
            description=self.description,
            category=self.category,
            subject=self.subject,
            rarity=self.rarity,
            stats=Stats(hp=self.hp, attack=self.attack),
        )