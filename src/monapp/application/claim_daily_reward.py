from src.monapp.application.clock import Clock
from src.monapp.application.user_repository import UserRepository
from src.monapp.domain.errors import UserNotFoundError
from src.monapp.domain.user import User


class ClaimDailyReward:

    def __init__(self, users: UserRepository, clock: Clock) -> None:
        self._users = users
        self._clock = clock

    def execute(self, user_id: str) -> User:
        user = self._users.find_by_id(user_id)
        if user is None:
            raise UserNotFoundError(f"L'utilisateur {user_id} est introuvable.")
        updated = user.claim_daily_reward(self._clock.now())
        self._users.save(updated)
        return updated
