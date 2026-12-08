
from src.monapp.application.clock import Clock
from src.monapp.application.id_generator import IdGenerator
from src.monapp.domain.card_instance import CardInstance


class InstanceMaker:


    def __init__(self, ids: IdGenerator, clock: Clock) -> None:
        self._ids = ids
        self._clock = clock

    def make(self, card_number: int, owner_id: str) -> CardInstance:
        return CardInstance(
            id=self._ids.new_id(),
            card_number=card_number,
            owner_id=owner_id,
            obtained_at=self._clock.now(),
        )