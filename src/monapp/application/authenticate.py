# application/authenticate.py
from src.monapp.application.token_service import TokenService
from src.monapp.application.user_repository import UserRepository
from src.monapp.domain.errors import InvalidTokenError
from src.monapp.domain.user import User


class Authenticate:
    """token to user"""

    def __init__(self, users: UserRepository, tokens: TokenService) -> None:
        self._users = users
        self._tokens = tokens

    def execute(self, token: str) -> User:
        user = self._users.find_by_id(self._tokens.read_user_id(token))
        if user is None:
            raise InvalidTokenError("Jeton invalide.")
        return user
