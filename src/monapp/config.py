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

from dataclasses import dataclass
from functools import lru_cache

from src.monapp.application.card_repository import CardRepository
from src.monapp.application.create_card import CreateCard
from src.monapp.application.get_card import GetCard
from src.monapp.application.list_catalog import ListCatalog
from src.monapp.application.update_card import UpdateCard
from src.monapp.infrastructure.in_memory_card_repository import (
    InMemoryCardRepository,
)


@dataclass(frozen=True)
class Container:


    list_catalog: ListCatalog
    get_card: GetCard
    create_card: CreateCard
    update_card: UpdateCard


def build_container(repository: CardRepository) -> Container:
    return Container(
        list_catalog=ListCatalog(repository),
        get_card=GetCard(repository),
        create_card=CreateCard(repository),
        update_card=UpdateCard(repository),
    )


@lru_cache
def get_container() -> Container:
    
    return build_container(InMemoryCardRepository())
