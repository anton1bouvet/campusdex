from fastapi import APIRouter, Depends

from src.monapp.domain.card import Category
from src.monapp.interfaces.http.dependencies import ContainerDep, require_admin
from src.monapp.interfaces.http.schemas import (
    CardRequest,
    CardResponse,
    CreateCardRequest,
    ErrorResponse,
)

router = APIRouter(prefix="/cards", tags=["cards"])
ADMIN_ONLY: dict[int | str, dict[str, object]] = {
    401: {"model": ErrorResponse, "description": "Non authentifié"},
    403: {"model": ErrorResponse, "description": "Réservé à l'administrateur"},
}


@router.get("", response_model=list[CardResponse], summary="Consulter le catalogue")
def list_cards(container: ContainerDep, category: Category | None = None) -> list[CardResponse]:
    """Liste les cartes triées par numéro, filtrées par catégorie si demandé."""
    cards = container.list_catalog.execute(category)
    return [CardResponse.from_card(card) for card in cards]


@router.get(
    "/{number}",
    response_model=CardResponse,
    responses={404: {"model": ErrorResponse, "description": "Carte introuvable"}},
    summary="Consulter une fiche",
)
def get_card(number: int, container: ContainerDep) -> CardResponse:
    """Renvoie la fiche d'une carte."""
    return CardResponse.from_card(container.get_card.execute(number))


@router.post(
    "",
    response_model=CardResponse,
    status_code=201,
    dependencies=[Depends(require_admin)],
    responses={
        **ADMIN_ONLY,
        409: {"model": ErrorResponse, "description": "Numéro déjà utilisé"},
        422: {"model": ErrorResponse, "description": "Données invalides"},
    },
    summary="Créer une carte",
)
def create_card(body: CreateCardRequest, container: ContainerDep) -> CardResponse:
    """Ajoute une carte au catalogue."""
    card = container.create_card.execute(body.to_card_data(body.number))
    return CardResponse.from_card(card)


@router.put(
    "/{number}",
    response_model=CardResponse,
    dependencies=[Depends(require_admin)],
    responses={
        **ADMIN_ONLY,
        404: {"model": ErrorResponse, "description": "Carte introuvable"},
        422: {"model": ErrorResponse, "description": "Données invalides"},
    },
    summary="Modifier une carte",
)
def update_card(number: int, body: CardRequest, container: ContainerDep) -> CardResponse:
    """Remplace les informations d'une carte existante."""
    card = container.update_card.execute(body.to_card_data(number))
    return CardResponse.from_card(card)
