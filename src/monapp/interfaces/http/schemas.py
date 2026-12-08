from datetime import datetime

from pydantic import BaseModel

from src.monapp.application.card_data import CardData
from src.monapp.domain.card import Card, Category, Rarity, Subject
from src.monapp.domain.card_instance import CardInstance
from src.monapp.domain.user import Role, User


class CardResponse(BaseModel):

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


class RegisterRequest(BaseModel):
    username: str
    password: str


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):

    id: str
    username: str
    role: Role

    @classmethod
    def from_user(cls, user: User) -> "UserResponse":
        return cls(id=user.id, username=user.username, role=user.role)


class ErrorResponse(BaseModel):

    detail: str


class InstanceResponse(BaseModel):
    id: str
    card_number: int
    obtained_at: datetime

    @classmethod
    def from_instance(cls, instance: CardInstance) -> "InstanceResponse":
        return cls(
            id=instance.id,
            card_number=instance.card_number,
            obtained_at=instance.obtained_at,
        )


class ProgressResponse(BaseModel):

    progress: float


class GrantCardRequest(BaseModel):
    card_number: int
