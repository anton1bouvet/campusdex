from dataclasses import dataclass
from enum import Enum

from src.monapp.domain.errors import InvalidUserError

MIN_USERNAME_LENGTH = 3
MIN_PASSWORD_LENGTH = 8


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

    def __post_init__(self) -> None:
        if len(self.username.strip()) < MIN_USERNAME_LENGTH:
            raise InvalidUserError(
                f"Le nom d'utilisateur doit faire au moins {MIN_USERNAME_LENGTH} caractères."
            )

    @property
    def is_admin(self) -> bool:
        return self.role is Role.ADMIN


def normalize_username(username: str) -> str:
    return username.strip().lower()


def check_password_strength(password: str) -> None:
    if len(password) < MIN_PASSWORD_LENGTH:
        raise InvalidUserError(
            f"Le mot de passe doit faire au moins {MIN_PASSWORD_LENGTH} caractères."
        )
