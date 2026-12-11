from typing import Protocol, runtime_checkable


@runtime_checkable
class RandomSource(Protocol):

    def next_float(self) -> float:
        """Renvoie un nombre dans [0, 1), fourni par l'infrastructure."""
        ...
