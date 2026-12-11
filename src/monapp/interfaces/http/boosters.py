from fastapi import APIRouter

from src.monapp.domain.booster import PRICES, BoosterType
from src.monapp.domain.errors import UnknownBoosterTypeError
from src.monapp.interfaces.http.dependencies import ContainerDep, CurrentUser
from src.monapp.interfaces.http.schemas import (
    BoosterResponse,
    ErrorResponse,
    InstanceResponse,
    OpenBoosterRequest,
)

router = APIRouter(tags=["boosters"])

UNAUTHENTICATED: dict[int | str, dict[str, object]] = {
    401: {"model": ErrorResponse, "description": "Non authentifié"},
}


@router.get("/boosters", summary="Consulter la boutique de boosters")
def list_boosters() -> list[BoosterResponse]:
    return [BoosterResponse(type=booster, price=price) for booster, price in PRICES.items()]


@router.post(
    "/boosters/{booster_type}/open",
    responses={
        **UNAUTHENTICATED,
        404: {"model": ErrorResponse, "description": "Type de booster inconnu"},
        409: {
            "model": ErrorResponse,
            "description": "Stock gratuit vide ou solde insuffisant",
        },
    },
    summary="Ouvrir un booster",
)
def open_booster(
    booster_type: str, body: OpenBoosterRequest, user: CurrentUser, container: ContainerDep
) -> list[InstanceResponse]:
    try:
        booster = BoosterType(booster_type)
    except ValueError as error:
        raise UnknownBoosterTypeError(f"Le type de booster {booster_type} est inconnu.") from error
    instances = container.open_booster.execute(user.id, booster, body.free)
    return [InstanceResponse.from_instance(instance) for instance in instances]
