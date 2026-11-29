from typing import Annotated

from fastapi import APIRouter, Depends

from src.monapp.config import Container, get_container
from src.monapp.domain.card import Category
from src.monapp.interfaces.http.schemas import CardResponse, ErrorResponse

router = APIRouter(prefix="/cards", tags=["cards"])

ContainerDep = Annotated[Container, Depends(get_container)]


@router.get("", response_model=list[CardResponse], summary="Consulter le catalogue")
def list_cards(
    container: ContainerDep, category: Category | None = None
) -> list[CardResponse]:

    cards = container.list_catalog.execute(category)
    return [CardResponse.from_card(card) for card in cards]


@router.get(
    "/{number}",
    response_model=CardResponse,
    responses={404: {"model": ErrorResponse, "description": "Carte introuvable"}},
    summary="Consulter une fiche",
)
def get_card(number: int, container: ContainerDep) -> CardResponse:
    
    return CardResponse.from_card(container.get_card.execute(number))