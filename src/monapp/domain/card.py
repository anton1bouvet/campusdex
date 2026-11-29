from dataclasses import dataclass
from enum import Enum

from src.monapp.domain.errors import InvalidCardError


class Category(Enum):
    TEACHER = "teacher"
    PLACE = "place"
    OBJECT = "object"


class Rarity(Enum):
    COMMON = "common"
    RARE = "rare"
    EPIC = "epic"
    LEGENDARY = "legendary"


class Subject(Enum):
    MATHS = "maths"
    CODE = "code"
    RESEAU = "reseau"
    BDD = "bdd"
    WEB = "web"
    CYBER = "cyber"


@dataclass(frozen=True)
class Stats:
    hp: int
    attack: int

    def __post_init__(self) -> None:
        if self.hp <= 0 or self.attack < 0:
            raise InvalidCardError("hp must be > 0 and attack >= 0")


@dataclass(frozen=True)
class Card:
    number: int
    name: str
    description: str
    category: Category
    subject: Subject | None
    rarity: Rarity
    stats: Stats

    def __post_init__(self) -> None:
        if self.number < 1:
            raise InvalidCardError("number must be >= 1")
        if not self.name.strip():
            raise InvalidCardError("name must not be blank")
        if self.category is Category.TEACHER and not self.subject:
            raise InvalidCardError("a teacher card needs a subject")
