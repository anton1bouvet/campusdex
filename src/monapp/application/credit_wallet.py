from src.monapp.application.user_repository import UserRepository
from src.monapp.domain.errors import PermissionDeniedError, UserNotFoundError
from src.monapp.domain.user import User


class CreditWallet:

    def __init__(self, users: UserRepository) -> None:
        self._users = users

    def execute(self, admin_id: str, user_id: str, amount: int) -> User:
        admin = self._users.find_by_id(admin_id)
        if admin is None:
            raise UserNotFoundError(f"L'utilisateur {admin_id} est introuvable.")
        if not admin.is_admin:
            raise PermissionDeniedError("Seul un administrateur peut créditer un solde.")
        target = self._users.find_by_id(user_id)
        if target is None:
            raise UserNotFoundError(f"L'utilisateur {user_id} est introuvable.")
        updated = target.credit(amount)
        self._users.save(updated)
        return updated
