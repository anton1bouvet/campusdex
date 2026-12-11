# application/register.py
from src.monapp.application.booster_stock_repository import BoosterStockRepository
from src.monapp.application.clock import Clock
from src.monapp.application.id_generator import IdGenerator
from src.monapp.application.password_hasher import PasswordHasher
from src.monapp.application.user_repository import UserRepository
from src.monapp.domain.booster_stock import BoosterStock
from src.monapp.domain.user import (
    INITIAL_BALANCE,
    Role,
    User,
    check_password_strength,
    normalize_username,
)


class Register:

    def __init__(
        self,
        users: UserRepository,
        hasher: PasswordHasher,
        ids: IdGenerator,
        stocks: BoosterStockRepository,
        clock: Clock,
    ) -> None:
        self._users = users
        self._hasher = hasher
        self._ids = ids
        self._stocks = stocks
        self._clock = clock

    def execute(self, username: str, password: str, role: Role = Role.COLLECTOR) -> User:
        check_password_strength(password)
        user = User(
            id=self._ids.new_id(),
            username=normalize_username(username),
            password_hash=self._hasher.hash_password(password),
            role=role,
            balance=INITIAL_BALANCE,
        )
        self._users.add(user)
        self._stocks.save(BoosterStock.initial(user.id, self._clock.now()))
        return user
