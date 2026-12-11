from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from src.monapp.config import Container, get_container
from src.monapp.domain.errors import InvalidTokenError, PermissionDeniedError
from src.monapp.domain.user import User

ContainerDep = Annotated[Container, Depends(get_container)]

bearer_scheme = HTTPBearer(auto_error=False)
BearerCredentials = Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)]


def get_current_user(container: ContainerDep, credentials: BearerCredentials) -> User:
    if credentials is None:
        raise InvalidTokenError("Authentification requise.")
    return container.authenticate.execute(credentials.credentials)


CurrentUser = Annotated[User, Depends(get_current_user)]


def require_admin(user: CurrentUser) -> User:
    if not user.is_admin:
        raise PermissionDeniedError("Droits administrateur requis.")
    return user


AdminUser = Annotated[User, Depends(require_admin)]
