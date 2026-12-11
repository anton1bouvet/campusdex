"""Composition root : LE seul endroit qui choisit les adapters.

C'est ici, et nulle part ailleurs, qu'on decide si le depot est soit:
1. une base de données SGBR: SqlRepository
2. information temporaire en mémoire RAM: InMemoryRepository.
Un endpoint ne choisit jamais sa dépendance : il la reçoit.

Le test qui compte, quand vous aurez écrit votre projet en architecture hexagonale :

    "Pour passer de SQL a InMemory, combien de fichiers dois-je modifier ?"

La réponse doit être : un seul. Celui-ci.

Exemple de la forme que ce fichier prendra (a partir du cours n°3 :

    def build_container(settings: Settings) -> Container:
        repo = SqlLoanRepository(create_engine(settings.database_url))
        return Container(borrow=BorrowBook(repo))
"""

import os
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import timedelta
from functools import lru_cache
from pathlib import Path

from src.monapp.application.authenticate import Authenticate
from src.monapp.application.booster_stock_repository import BoosterStockRepository
from src.monapp.application.card_repository import CardRepository
from src.monapp.application.claim_daily_reward import ClaimDailyReward
from src.monapp.application.clock import Clock
from src.monapp.application.collection_repository import CollectionRepository
from src.monapp.application.create_card import CreateCard
from src.monapp.application.credit_wallet import CreditWallet
from src.monapp.application.get_card import GetCard
from src.monapp.application.get_collection import GetCollection
from src.monapp.application.get_duplicates import GetDuplicates
from src.monapp.application.get_missing_cards import GetMissingCards
from src.monapp.application.get_progress import GetProgress
from src.monapp.application.grant_card import GrantCard
from src.monapp.application.id_generator import IdGenerator
from src.monapp.application.instance_maker import InstanceMaker
from src.monapp.application.list_catalog import ListCatalog
from src.monapp.application.login import Login
from src.monapp.application.open_booster import OpenBooster
from src.monapp.application.password_hasher import PasswordHasher
from src.monapp.application.random_source import RandomSource
from src.monapp.application.register import Register
from src.monapp.application.token_service import TokenService
from src.monapp.application.update_card import UpdateCard
from src.monapp.application.user_repository import UserRepository
from src.monapp.domain.user import Role
from src.monapp.infrastructure.in_memory_booster_stock_repository import (
    InMemoryBoosterStockRepository,
)
from src.monapp.infrastructure.in_memory_card_repository import (
    InMemoryCardRepository,
)
from src.monapp.infrastructure.in_memory_collection_repository import (
    InMemoryCollectionRepository,
)
from src.monapp.infrastructure.in_memory_user_repository import InMemoryUserRepository
from src.monapp.infrastructure.json_catalog_loader import load_cards
from src.monapp.infrastructure.jwt_token_service import JwtTokenService
from src.monapp.infrastructure.scrypt_password_hasher import ScryptPasswordHasher
from src.monapp.infrastructure.system_clock import SystemClock
from src.monapp.infrastructure.system_random import SystemRandomSource
from src.monapp.infrastructure.uuid_id_generator import UuidGenerator

MIN_SECRET_LENGTH = 32
DEFAULT_LIFETIME_MINUTES = 60


class ConfigurationError(RuntimeError):
    """La configuration de l'application est absente ou invalide."""


@dataclass(frozen=True)
class Settings:
    """Réglages lus dans l'environnement, jamais dans le dépôt."""

    jwt_secret: str
    token_lifetime: timedelta
    admin_username: str | None = None
    admin_password: str | None = None
    catalog_file: Path | None = None


def load_settings(env: Mapping[str, str]) -> Settings:
    secret = env.get("JWT_SECRET", "")
    if len(secret) < MIN_SECRET_LENGTH:
        raise ConfigurationError(f"JWT_SECRET doit faire au moins {MIN_SECRET_LENGTH} caractères.")
    username = env.get("ADMIN_USERNAME") or None
    password = env.get("ADMIN_PASSWORD") or None
    if (username is None) != (password is None):
        raise ConfigurationError("ADMIN_USERNAME et ADMIN_PASSWORD vont ensemble.")
    catalog = env.get("CATALOG_FILE") or None
    return Settings(
        secret,
        _read_lifetime(env),
        username,
        password,
        Path(catalog) if catalog else None,
    )


def _read_lifetime(env: Mapping[str, str]) -> timedelta:
    raw = env.get("JWT_LIFETIME_MINUTES", str(DEFAULT_LIFETIME_MINUTES))
    try:
        minutes = int(raw)
    except ValueError as error:
        raise ConfigurationError("JWT_LIFETIME_MINUTES doit être un entier.") from error
    if minutes < 1:
        raise ConfigurationError("JWT_LIFETIME_MINUTES doit être positif.")
    return timedelta(minutes=minutes)


@dataclass(frozen=True)
class Adapters:
    """Les implémentations choisies pour chaque port."""

    cards: CardRepository
    users: UserRepository
    collections: CollectionRepository
    stocks: BoosterStockRepository
    hasher: PasswordHasher
    tokens: TokenService
    ids: IdGenerator
    clock: Clock
    randoms: RandomSource


@dataclass(frozen=True)
class Container:
    """Les cas d'usage prêts à l'emploi."""

    list_catalog: ListCatalog
    get_card: GetCard
    create_card: CreateCard
    update_card: UpdateCard
    register: Register
    login: Login
    authenticate: Authenticate
    get_collection: GetCollection
    get_duplicates: GetDuplicates
    get_missing_cards: GetMissingCards
    get_progress: GetProgress
    grant_card: GrantCard
    credit_wallet: CreditWallet
    claim_daily_reward: ClaimDailyReward
    open_booster: OpenBooster


def build_container(adapters: Adapters) -> Container:
    a = adapters
    maker = InstanceMaker(a.ids, a.clock)
    return Container(
        list_catalog=ListCatalog(a.cards),
        get_card=GetCard(a.cards),
        create_card=CreateCard(a.cards),
        update_card=UpdateCard(a.cards),
        register=Register(a.users, a.hasher, a.ids, a.stocks, a.clock),
        login=Login(a.users, a.hasher, a.tokens),
        authenticate=Authenticate(a.users, a.tokens),
        get_collection=GetCollection(a.collections),
        get_duplicates=GetDuplicates(a.collections),
        get_missing_cards=GetMissingCards(a.cards, a.collections),
        get_progress=GetProgress(a.cards, a.collections),
        grant_card=GrantCard(a.cards, a.users, a.collections, maker),
        credit_wallet=CreditWallet(a.users),
        claim_daily_reward=ClaimDailyReward(a.users, a.clock),
        open_booster=OpenBooster(
            a.cards, a.users, a.collections, a.stocks, maker, a.clock, a.randoms
        ),
    )


def create_initial_admin(register: Register, settings: Settings) -> None:
    """Crée le premier administrateur si ses identifiants sont configurés."""
    if settings.admin_username and settings.admin_password:
        register.execute(settings.admin_username, settings.admin_password, Role.ADMIN)


def build_card_repository(settings: Settings) -> InMemoryCardRepository:
    """Catalogue en mémoire, rempli depuis le fichier JSON s'il est configuré."""
    repository = InMemoryCardRepository()
    if settings.catalog_file is not None:
        for card in load_cards(settings.catalog_file):
            repository.add(card)
    return repository


@lru_cache
def get_container() -> Container:
    """Un seul conteneur pour toute l'application : c'est ici qu'on choisit les adapters."""
    settings = load_settings(os.environ)
    clock = SystemClock()
    adapters = Adapters(
        cards=build_card_repository(settings),
        users=InMemoryUserRepository(),
        collections=InMemoryCollectionRepository(),
        stocks=InMemoryBoosterStockRepository(),
        hasher=ScryptPasswordHasher(),
        tokens=JwtTokenService(settings.jwt_secret, clock, settings.token_lifetime),
        ids=UuidGenerator(),
        clock=clock,
        randoms=SystemRandomSource(),
    )
    container = build_container(adapters)
    create_initial_admin(container.register, settings)
    return container
