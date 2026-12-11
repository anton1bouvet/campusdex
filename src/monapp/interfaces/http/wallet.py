from fastapi import APIRouter

from src.monapp.interfaces.http.dependencies import (
    AdminUser,
    ContainerDep,
    CurrentUser,
)
from src.monapp.interfaces.http.schemas import (
    BalanceResponse,
    CreditWalletRequest,
    ErrorResponse,
)

router = APIRouter(tags=["wallet"])

UNAUTHENTICATED: dict[int | str, dict[str, object]] = {
    401: {"model": ErrorResponse, "description": "Non authentifié"},
}


@router.get("/wallet", responses=UNAUTHENTICATED, summary="Consulter son solde")
def my_wallet(user: CurrentUser) -> BalanceResponse:
    return BalanceResponse(balance=user.balance)


@router.post(
    "/wallet/daily",
    responses={
        **UNAUTHENTICATED,
        409: {"model": ErrorResponse, "description": "Récompense déjà réclamée"},
    },
    summary="Réclamer la récompense quotidienne",
)
def claim_daily_reward(user: CurrentUser, container: ContainerDep) -> BalanceResponse:
    updated = container.claim_daily_reward.execute(user.id)
    return BalanceResponse(balance=updated.balance)


@router.post(
    "/admin/users/{user_id}/wallet",
    responses={
        **UNAUTHENTICATED,
        403: {"model": ErrorResponse, "description": "Réservé à l'administrateur"},
        404: {"model": ErrorResponse, "description": "Utilisateur introuvable"},
        422: {"model": ErrorResponse, "description": "Montant invalide"},
    },
    summary="Créditer le solde d'un utilisateur",
)
def credit_wallet(
    user_id: str, body: CreditWalletRequest, admin: AdminUser, container: ContainerDep
) -> BalanceResponse:
    updated = container.credit_wallet.execute(admin.id, user_id, body.amount)
    return BalanceResponse(balance=updated.balance)
