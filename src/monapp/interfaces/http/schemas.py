from datetime import datetime

from pydantic import BaseModel

from src.monapp.application.card_data import CardData
from src.monapp.domain.booster import BoosterType
from src.monapp.domain.card import Card, Category, Effect, Rarity, Subject
from src.monapp.domain.card_instance import CardInstance
from src.monapp.domain.user import Role, User


class CardResponse(BaseModel):
    """Représentation JSON d'une carte du catalogue."""

    number: int
    name: str
    description: str
    category: Category
    subject: Subject | None
    rarity: Rarity
    hp: int | None
    attack: int | None
    effect: Effect | None

    @classmethod
    def from_card(cls, card: Card) -> "CardResponse":
        return cls(
            number=card.number,
            name=card.name,
            description=card.description,
            category=card.category,
            subject=card.subject,
            rarity=card.rarity,
            hp=card.stats.hp if card.stats else None,
            attack=card.stats.attack if card.stats else None,
            effect=card.effect,
        )


class CardRequest(BaseModel):
    """Corps d'une modification : le numéro vient de l'URL."""

    name: str
    description: str
    category: Category
    subject: Subject | None = None
    rarity: Rarity
    hp: int | None = None
    attack: int | None = None
    effect: Effect | None = None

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
            effect=self.effect,
        )


class CreateCardRequest(CardRequest):
    """Corps d'une création : le numéro est choisi par l'administrateur."""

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
    """Le hash du mot de passe n'est jamais exposé."""

    id: str
    username: str
    role: Role

    @classmethod
    def from_user(cls, user: User) -> "UserResponse":
        return cls(id=user.id, username=user.username, role=user.role)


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
    """Progression entre 0 et 1."""

    progress: float


class GrantCardRequest(BaseModel):
    card_number: int


class OpenBoosterRequest(BaseModel):
    free: bool


class BoosterResponse(BaseModel):
    type: BoosterType
    price: int


class CreditWalletRequest(BaseModel):
    amount: int


class BalanceResponse(BaseModel):
    balance: int


class ErrorResponse(BaseModel):
    """Corps des réponses d'erreur."""

    detail: str
