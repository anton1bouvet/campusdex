# infrastructure

Les **adapters sortants** : ce qui implémente les ports déclarés dans `application/`.

On y trouve typiquement :

- `orm.py` - les modèles SQLAlchemy (`class BookModel(Base)`)
- `sql_repository.py` - l'adapter reel, **avec le mapping** entité <-> modèle
- `in_memory_repository.py` - le fake, une quinzaine de lignes, qui rend toute la suite de tests unitaires instantanée

Le mapping entité <-> modèle s'écrit **à la main**, ici. C'est le prix de l'indépendance du domaine, et il se paie en une dizaine de lignes.
