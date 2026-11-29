from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from src.monapp.domain.errors import CardNotFoundError


async def _card_not_found(request: Request, error: Exception) -> JSONResponse:
    return JSONResponse(status_code=404, content={"detail": str(error)})


def register_error_handlers(app: FastAPI) -> None:

    app.add_exception_handler(CardNotFoundError, _card_not_found)
