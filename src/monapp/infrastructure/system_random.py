import secrets

from src.monapp.domain.booster import PER_MILLE


class SystemRandomSource:

    def next_float(self) -> float:
        return secrets.randbelow(PER_MILLE) / PER_MILLE
