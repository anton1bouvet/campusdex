from collections.abc import Callable

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.monapp.domain.errors import (
    CardAlreadyExistsError,
    CardNotFoundError,
    InsufficientBalanceError,
    InvalidAmountError,
    InvalidCardError,
    InvalidCredentialsError,
    InvalidTokenError,
    InvalidUserError,
    NoDailyRewardError,
    NoFreeBoosterError,
    PermissionDeniedError,
    UnknownBoosterTypeError,
    UserAlreadyExistsError,
    UserNotFoundError,
)

Handler = Callable[[Request, Exception], JSONResponse]
UNAUTHENTICATED = {"WWW-Authenticate": "Bearer"}


def _json_error(status_code: int, headers: dict[str, str] | None = None) -> Handler:
    def handler(request: Request, error: Exception) -> JSONResponse:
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
    app.add_exception_handler(UnknownBoosterTypeError, _json_error(404))
    app.add_exception_handler(NoFreeBoosterError, _json_error(409))
    app.add_exception_handler(InsufficientBalanceError, _json_error(409))
    app.add_exception_handler(NoDailyRewardError, _json_error(409))
    app.add_exception_handler(InvalidAmountError, _json_error(422))
