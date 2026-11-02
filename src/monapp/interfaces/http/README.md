# interfaces/http

Les **adapters entrants** : `APIRouter`, schémas pydantic, traduction des exceptions métier en codes HTTP.

Règles du projet :

- chaque route déclare `response_model`, `status_code` et ses réponses d'erreur (201 sur une creation, pas 200) ;
- les schémas pydantic vivent **ici**, jamais dans `domain/` ;
- un endpoint ne **choisit** pas ses dépendances : `Depends()` fournit ce que le composition root a decide. Si passer en `InMemoryRepository` demande de modifier plus d'un fichier, l'inversion de dépendance est ratée.
