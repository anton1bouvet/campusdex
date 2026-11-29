"""Point d'entree de l'application.

C'est ici que l'application est assemblee : on cree l'app FastAPI et on y
branche les routers. Le choix des adapters (base de donnees, services
externes) se fait dans src/monapp/config.py, JAMAIS dans un endpoint.

Lancer en local :
    uvicorn main:app --reload
"""

from fastapi import FastAPI

from src.monapp.domain.greeting import greet
from src.monapp.interfaces.http.cards import router as cards_router
from src.monapp.interfaces.http.errors import register_error_handlers


app = FastAPI(
    title="CampusDex",
    version="0.1.0",
)

app.include_router(cards_router)
register_error_handlers(app)


@app.get("/health", status_code=200, summary="Verifie que l'application repond")
def health() -> dict[str, str]:
    """Sonde de vie. A garder : la CI et les correcteurs s'en servent."""
    return {"status": "ok"}


@app.get("/hello/{name}", status_code=200, summary="Hello world")
def hello(name: str) -> dict[str, str]:
    """Exemple minimal : la couche HTTP appelle le domaine, et rien d'autre.

    A SUPPRIMER une fois votre premier vrai cas d'usage en place.
    Pas avant : c'est ce qui garde le pipeline vert en attendant.
    """
    return {"message": greet(name)}
