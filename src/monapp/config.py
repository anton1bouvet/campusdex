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
