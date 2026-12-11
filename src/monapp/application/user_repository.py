# application/user_repository.py
from typing import Protocol

from src.monapp.domain.user import User


class UserRepository(Protocol):

    def add(self, user: User) -> None: ...

    def save(self, user: User) -> None: ...

    def find_by_username(self, username: str) -> User | None: ...

    def find_by_id(self, user_id: str) -> User | None: ...
