# application/login.py
from src.monapp.application.password_hasher import PasswordHasher
from src.monapp.application.token_service import TokenService
from src.monapp.application.user_repository import UserRepository
from src.monapp.domain.errors import InvalidCredentialsError
from src.monapp.domain.user import normalize_username


class Login:
    """Verifies Id + delivers token"""

    def __init__(self, users: UserRepository, hasher: PasswordHasher, tokens: TokenService) -> None:
        self._users = users
        self._hasher = hasher
        self._tokens = tokens

    def execute(self, username: str, password: str) -> str:
        user = self._users.find_by_username(normalize_username(username))
        if user is None or not self._hasher.verify_password(password, user.password_hash):
            raise InvalidCredentialsError("Identifiants invalides.")
        return self._tokens.issue(user.id)
