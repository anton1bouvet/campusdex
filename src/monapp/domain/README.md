# domain

Les **entités** et les **règles metier**. 
Du Python pur : des dataclasses et des fonctions.

**Interdit ici :** `fastapi`, `pydantic`, `sqlalchemy`, `psycopg`, `requests`.
Un test le vérifie (`tests/unit/test_architecture.py`) et il est note.

Si vous hésitez a mettre un fichier ici, c'est probablement qu'il n'y va pas.

> Une entité de domaine n'est **pas** un `BaseModel` pydantic, et **pas** une
> classe qui hérite de `Base`. Ce sont trois choses différentes, qui changent
> pour trois raisons différentes.
