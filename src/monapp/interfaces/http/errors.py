from collections.abc import Awaitable, Callable

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.monapp.domain.errors import (
    CardAlreadyExistsError,
    CardNotFoundError,
    InvalidCardError,
    InvalidCredentialsError,
    InvalidTokenError,
    InvalidUserError,
    PermissionDeniedError,
    UserAlreadyExistsError,
    UserNotFoundError,
)

Handler = Callable[[Request, Exception], Awaitable[JSONResponse]]
UNAUTHENTICATED = {"WWW-Authenticate": "Bearer"}


def _json_error(status_code: int, headers: dict[str, str] | None = None) -> Handler:
    async def handler(request: Request, error: Exception) -> JSONResponse:
        return JSONResponse(
            status_code=status_code, content={"detail": str(error)}, headers=headers
        )

    return handler


def register_error_handlers(app: FastAPI) -> None:

    app.add_exception_handler(CardNotFoundError, _json_error(404))
    app.add_exception_handler(UserNotFoundError, _json_error(404))
    app.add_exception_handler(CardAlreadyExistsError, _json_error(409))
    app.add_exception_handler(UserAlreadyExistsError, _json_error(409))
    app.add_exception_handler(InvalidCardError, _json_error(422))
    app.add_exception_handler(InvalidUserError, _json_error(422))
    app.add_exception_handler(PermissionDeniedError, _json_error(403))
    app.add_exception_handler(InvalidCredentialsError, _json_error(401, UNAUTHENTICATED))
    app.add_exception_handler(InvalidTokenError, _json_error(401, UNAUTHENTICATED))
