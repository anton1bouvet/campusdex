from pydantic import BaseModel

from src.monapp.domain.card import Card, Category, Rarity, Subject
from src.monapp.application.card_data import CardData

class CardRequest(BaseModel):

    name: str
    description: str
    category: Category
    subject: Subject | None = None
    rarity: Rarity
    hp: int
    attack: int

    def to_card_data(self, number: int) -> CardData:
        return CardData(
            number=number,
            name=self.name,
            description=self.description,
            category=self.category,
            subject=self.subject,
            rarity=self.rarity,
            hp=self.hp,
            attack=self.attack,
        )


class CreateCardRequest(CardRequest):


    number: int



class CardResponse(BaseModel):
    """JSON model for a card"""

    number: int
    name: str
    description: str
    category: Category
    subject: Subject | None
    rarity: Rarity
    hp: int
    attack: int

    @classmethod
    def from_card(cls, card: Card) -> "CardResponse":
        return cls(
            number=card.number,
            name=card.name,
            description=card.description,
            category=card.category,
            subject=card.subject,
            rarity=card.rarity,
            hp=card.stats.hp,
            attack=card.stats.attack,
        )


class ErrorResponse(BaseModel):

    detail: str
