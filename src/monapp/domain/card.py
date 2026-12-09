from dataclasses import dataclass
from enum import Enum

from src.monapp.domain.errors import InvalidCardError

Effect = dict[str, object]


class Category(Enum):
    TEACHER = "teacher"
    ACTION = "action"
    OBJECT = "object"
    PLACE = "place"


class Rarity(Enum):
    COMMON = "common"
    RARE = "rare"
    EPIC = "epic"
    LEGENDARY = "legendary"


class Subject(Enum):
    MATHS = "maths"
    ALGO = "algo"
    CYBER = "cyber"
    SYSRES = "sysres"
    DATA = "data"
    WEB = "web"


@dataclass(frozen=True)
class Stats:
    hp: int
    attack: int

    def __post_init__(self) -> None:
        if self.hp <= 0 or self.attack < 0:
            raise InvalidCardError("Les PV doivent être > 0 et l'attaque >= 0.")


@dataclass(frozen=True)
class Card:
    number: int
    name: str
    description: str
    category: Category
    rarity: Rarity
    subject: Subject | None = None
    stats: Stats | None = None
    effect: Effect | None = None

    def __post_init__(self) -> None:
        if self.number < 1:
            raise InvalidCardError("Le numéro doit être supérieur ou égal à 1.")
        if not self.name.strip():
            raise InvalidCardError("Le nom ne doit pas être vide.")
        self._check_teacher_fields()
        self._check_effect()

    @property
    def is_teacher(self) -> bool:
        return self.category is Category.TEACHER

    def _check_teacher_fields(self) -> None:
        if not self.is_teacher:
            if self.subject is not None or self.stats is not None:
                raise InvalidCardError("Seul un enseignant a une matière et des statistiques.")
            return
        if not isinstance(self.subject, Subject):
            raise InvalidCardError("Un enseignant a une matière.")
        if not isinstance(self.stats, Stats):
            raise InvalidCardError("Un enseignant a des statistiques.")

    def _check_effect(self) -> None:
        if self.is_teacher and self.effect is not None:
            raise InvalidCardError("Un enseignant n'a pas d'effet.")
        if not self.is_teacher and not self.effect:
            raise InvalidCardError("Une carte non enseignant a un effet.")
