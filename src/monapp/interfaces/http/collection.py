from fastapi import APIRouter, Depends

from src.monapp.interfaces.http.dependencies import (
    ContainerDep,
    CurrentUser,
    require_admin,
)
from src.monapp.interfaces.http.schemas import (
    CardResponse,
    ErrorResponse,
    GrantCardRequest,
    InstanceResponse,
    ProgressResponse,
)

router = APIRouter(tags=["collection"])

UNAUTHENTICATED: dict[int | str, dict[str, object]] = {
    401: {"model": ErrorResponse, "description": "Non authentifié"},
}


@router.get(
    "/me/collection",
    response_model=list[InstanceResponse],
    responses=UNAUTHENTICATED,
    summary="Consulter sa collection",
)
def my_collection(user: CurrentUser, container: ContainerDep):
    instances = container.get_collection.execute(user.id)
    return [InstanceResponse.from_instance(i) for i in instances]


@router.get(
    "/me/collection/duplicates",
    response_model=list[InstanceResponse],
    responses=UNAUTHENTICATED,
    summary="Identifier ses doublons",
)
def my_duplicates(user: CurrentUser, container: ContainerDep):
    instances = container.get_duplicates.execute(user.id)
    return [InstanceResponse.from_instance(i) for i in instances]


@router.get(
    "/me/collection/missing",
    response_model=list[CardResponse],
    responses=UNAUTHENTICATED,
    summary="Consulter ses cartes manquantes",
)
def my_missing_cards(user: CurrentUser, container: ContainerDep):
    cards = container.get_missing_cards.execute(user.id)
    return [CardResponse.from_card(card) for card in cards]


@router.get(
    "/me/progress",
    response_model=ProgressResponse,
    responses=UNAUTHENTICATED,
    summary="Suivre sa progression",
)
def my_progress(user: CurrentUser, container: ContainerDep) -> ProgressResponse:
    return ProgressResponse(progress=container.get_progress.execute(user.id))


@router.post(
    "/admin/users/{user_id}/cards",
    response_model=InstanceResponse,
    status_code=201,
    dependencies=[Depends(require_admin)],
    responses={
        **UNAUTHENTICATED,
        403: {"model": ErrorResponse, "description": "Réservé à l'administrateur"},
        404: {"model": ErrorResponse, "description": "Carte ou utilisateur introuvable"},
    },
    summary="Attribuer une carte (transitoire, avant les boosters)",
)
def grant_card(user_id: str, body: GrantCardRequest, container: ContainerDep):
    instance = container.grant_card.execute(user_id, body.card_number)
    return InstanceResponse.from_instance(instance)
