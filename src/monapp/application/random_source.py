from typing import Protocol


class RandomSource(Protocol):

    def next_float(self) -> float:
        """Renvoie un nombre dans [0, 1), fourni par l'infrastructure."""
        ...
