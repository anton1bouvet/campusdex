from collections.abc import Awaitable, Callable

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.monapp.domain.errors import (
    CardAlreadyExistsError,
    CardNotFoundError,
    InvalidCardError,
)

Handler = Callable[[Request, Exception], Awaitable[JSONResponse]]


def _json_error(status_code: int) -> Handler:
    async def handler(request: Request, error: Exception) -> JSONResponse:
        return JSONResponse(status_code=status_code, content={"detail": str(error)})

    return handler


def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(CardNotFoundError, _json_error(404))
    app.add_exception_handler(CardAlreadyExistsError, _json_error(409))
    app.add_exception_handler(InvalidCardError, _json_error(422))
