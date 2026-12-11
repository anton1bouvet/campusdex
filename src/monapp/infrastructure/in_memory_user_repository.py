"""fake user repository"""

from src.monapp.domain.errors import UserAlreadyExistsError
from src.monapp.domain.user import User


class InMemoryUserRepository:
    def __init__(self) -> None:
        self._users: dict[str, User] = {}

    def add(self, user: User) -> None:
        if self.find_by_username(user.username) is not None:
            raise UserAlreadyExistsError(f"Le nom {user.username} est déjà pris.")
        self._users[user.id] = user

    def save(self, user: User) -> None:
        self._users[user.id] = user

    def find_by_username(self, username: str) -> User | None:
        return next((u for u in self._users.values() if u.username == username), None)

    def find_by_id(self, user_id: str) -> User | None:
        return self._users.get(user_id)
