"""Point d'entree de l'application.

C'est ici que l'application est assemblee : on cree l'app FastAPI et on y
branche les routers. Le choix des adapters (base de donnees, services
externes) se fait dans src/monapp/config.py, JAMAIS dans un endpoint.

Lancer en local :
    uvicorn main:app --reload --env-file .env
"""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.monapp.config import get_container
from src.monapp.interfaces.http.auth import router as auth_router
from src.monapp.interfaces.http.boosters import router as boosters_router
from src.monapp.interfaces.http.cards import router as cards_router
from src.monapp.interfaces.http.collection import router as collection_router
from src.monapp.interfaces.http.errors import register_error_handlers
from src.monapp.interfaces.http.wallet import router as wallet_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    get_container()
    yield


app = FastAPI(title="CampusDex", version="1.0.0", lifespan=lifespan)


app.include_router(auth_router)
app.include_router(cards_router)
app.include_router(collection_router)
app.include_router(boosters_router)
app.include_router(wallet_router)


register_error_handlers(app)


@app.get("/health", status_code=200, summary="Vérifie que l'application répond")
def health() -> dict[str, str]:
    """Sonde de vie."""
    return {"status": "ok"}
