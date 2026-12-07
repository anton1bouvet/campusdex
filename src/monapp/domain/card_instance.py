from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class CardInstance:
    """Exemple of an Owned card"""

    id: str
    card_number: int
    owner_id: str
    obtained_at: datetime
