from fastapi import APIRouter

from src.monapp.interfaces.http.dependencies import ContainerDep, CurrentUser
from src.monapp.interfaces.http.schemas import (
    ErrorResponse,
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)

router = APIRouter(tags=["auth"])


@router.post(
    "/auth/register",
    response_model=UserResponse,
    status_code=201,
    responses={
        409: {"model": ErrorResponse, "description": "Nom déjà pris"},
        422: {"model": ErrorResponse, "description": "Données invalides"},
    },
    summary="Créer un compte collectionneur",
)
def register(body: RegisterRequest, container: ContainerDep) -> UserResponse:
    user = container.register.execute(body.username, body.password)
    return UserResponse.from_user(user)


@router.post(
    "/auth/login",
    response_model=TokenResponse,
    responses={401: {"model": ErrorResponse, "description": "Identifiants invalides"}},
    summary="Se connecter",
)
def login(body: LoginRequest, container: ContainerDep) -> TokenResponse:
    token = container.login.execute(body.username, body.password)
    return TokenResponse(access_token=token)


@router.get(
    "/me",
    response_model=UserResponse,
    responses={401: {"model": ErrorResponse, "description": "Non authentifié"}},
    summary="Consulter son compte",
)
def read_me(user: CurrentUser) -> UserResponse:
    return UserResponse.from_user(user)
