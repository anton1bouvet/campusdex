from datetime import timedelta
from typing import cast

import jwt

from src.monapp.application.clock import Clock
from src.monapp.domain.errors import InvalidTokenError

ALGORITHM = "HS256"


class JwtTokenService:
    """Jetons JWT signés. L'expiration suit l'horloge injectée, pas celle du système."""

    def __init__(self, secret: str, clock: Clock, lifetime: timedelta) -> None:
        self._secret = secret
        self._clock = clock
        self._lifetime = lifetime

    def issue(self, user_id: str) -> str:
        now = self._clock.now()
        payload = {"sub": user_id, "iat": now, "exp": now + self._lifetime}
        return jwt.encode(payload, self._secret, algorithm=ALGORITHM)

    def read_user_id(self, token: str) -> str:
        payload = self._decode(token)
        expires_at = cast(float, payload["exp"])
        if expires_at <= self._clock.now().timestamp():
            raise InvalidTokenError("Jeton expiré.")
        return str(payload["sub"])

    def _decode(self, token: str) -> dict[str, object]:
        try:
            return jwt.decode(
                token,
                self._secret,
                algorithms=[ALGORITHM],
                options={
                    "require": ["sub", "exp"],
                    "verify_exp": False,
                    "verify_iat": False,
                },
            )
        except jwt.PyJWTError as error:
            raise InvalidTokenError("Jeton invalide.") from error
