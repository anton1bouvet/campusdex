from dataclasses import dataclass, replace
from datetime import datetime, timedelta
from enum import Enum

from src.monapp.domain.errors import (
    InsufficientBalanceError,
    InvalidAmountError,
    InvalidUserError,
    NoDailyRewardError,
)

MIN_USERNAME_LENGTH = 3
MIN_PASSWORD_LENGTH = 8

INITIAL_BALANCE = 500
DAILY_REWARD = 100
DAILY_REWARD_WINDOW = timedelta(hours=24)


class Role(Enum):
    COLLECTOR = "collector"
    ADMIN = "admin"


@dataclass(frozen=True)
class User:
    """user account"""

    id: str
    username: str
    password_hash: str
    role: Role
    balance: int = 0
    last_daily_claim: datetime | None = None

    def __post_init__(self) -> None:
        if len(self.username.strip()) < MIN_USERNAME_LENGTH:
            raise InvalidUserError(
                f"Le nom d'utilisateur doit faire au moins {MIN_USERNAME_LENGTH} caractères."
            )
        if self.balance < 0:
            raise InvalidUserError("Le solde doit être positif ou nul.")

    @property
    def is_admin(self) -> bool:
        return self.role is Role.ADMIN

    def credit(self, amount: int) -> "User":
        if amount <= 0:
            raise InvalidAmountError("Le montant crédité doit être strictement positif.")
        return replace(self, balance=self.balance + amount)

    def debit(self, amount: int) -> "User":
        if amount <= 0:
            raise InvalidAmountError("Le montant débité doit être strictement positif.")
        if self.balance < amount:
            raise InsufficientBalanceError("Le solde est insuffisant.")
        return replace(self, balance=self.balance - amount)

    def can_claim_daily_reward(self, now: datetime) -> bool:
        if self.last_daily_claim is None:
            return True
        return now - self.last_daily_claim >= DAILY_REWARD_WINDOW

    def claim_daily_reward(self, now: datetime) -> "User":
        if not self.can_claim_daily_reward(now):
            raise NoDailyRewardError(
                "La récompense quotidienne a déjà été réclamée dans les 24 dernières heures."
            )
        return replace(self, balance=self.balance + DAILY_REWARD, last_daily_claim=now)


def normalize_username(username: str) -> str:
    return username.strip().lower()


def check_password_strength(password: str) -> None:
    if len(password) < MIN_PASSWORD_LENGTH:
        raise InvalidUserError(
            f"Le mot de passe doit faire au moins {MIN_PASSWORD_LENGTH} caractères."
        )
