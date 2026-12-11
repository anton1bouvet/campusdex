import random


class SystemRandomSource:

    def next_float(self) -> float:
        return random.random()
