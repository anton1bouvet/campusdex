# application/token_service.py
from typing import Protocol


class TokenService(Protocol):
    """Acces token"""

    def issue(self, user_id: str) -> str: ...

    def read_user_id(self, token: str) -> str: ...
