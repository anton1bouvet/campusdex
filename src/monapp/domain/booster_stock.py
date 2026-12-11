from dataclasses import dataclass, replace
from datetime import datetime, timedelta

from src.monapp.domain.errors import NoFreeBoosterError

INITIAL_PENDING = 1
MAX_PENDING = 2
RECHARGE_WINDOW = timedelta(hours=12)


@dataclass(frozen=True)
class BoosterStock:
    owner_id: str
    pending: int
    next_recharge_at: datetime | None

    def __post_init__(self) -> None:
        if not 0 <= self.pending <= MAX_PENDING:
            raise ValueError(
                f"Le nombre de boosters en attente doit être compris entre 0 et {MAX_PENDING}."
            )

    @classmethod
    def initial(cls, owner_id: str, now: datetime) -> "BoosterStock":
        return cls(
            owner_id=owner_id,
            pending=INITIAL_PENDING,
            next_recharge_at=now + RECHARGE_WINDOW,
        )

    def recharged(self, now: datetime) -> "BoosterStock":
        if self.next_recharge_at is None:
            return self
        pending = self.pending
        next_at: datetime | None = self.next_recharge_at
        while next_at is not None and now >= next_at and pending < MAX_PENDING:
            pending += 1
            if pending == MAX_PENDING:
                next_at = None
            else:
                next_at += RECHARGE_WINDOW
        return replace(self, pending=pending, next_recharge_at=next_at)

    def take(self, now: datetime) -> "BoosterStock":
        if self.pending == 0:
            raise NoFreeBoosterError("Aucun booster gratuit n'est disponible.")
        next_at: datetime | None = self.next_recharge_at
        if next_at is None:
            next_at = now + RECHARGE_WINDOW
        return replace(self, pending=self.pending - 1, next_recharge_at=next_at)
