# CampusDex

## Auteurs

- BEN LAFQIR Rayan
- BOUVET Antonin
- HEATH Thomas
- QUILLON Florian

## Présentation

CampusDex est une application de collection de cartes numériques représentant différents éléments de l’IUT, comme les enseignants, les lieux ou les objets.

Le projet repose sur deux aspects :
- Un catalogue inspiré d’un Pokédex, permettant de découvrir les cartes et de consulter leurs informations.
- Une collection personnelle, avec pour objectif de réunir toutes les cartes du catalogue.

## Périmètre actuel

La version actuelle couvre la consultation du catalogue, le suivi des collections et l'obtention de cartes par ouverture de boosters, financée par un portefeuille en IzlyDollars.

Les échanges entre collectionneurs et les combats ne font pas partie de ce périmètre. Les statistiques sont des informations associées aux cartes ; elles ne sont pas utilisées pour un système de combat dans cette version.

## Fonctionnalités

### Collectionneur

Le collectionneur peut :
- Consulter le catalogue et les fiches des cartes.
- Filtrer les cartes par catégorie.
- Ouvrir des boosters : gratuitement via son stock de boosters gratuits, ou en les achetant avec ses IzlyDollars.
- Consulter son solde et réclamer la récompense quotidienne.
- Consulter sa collection, ses doublons et ses cartes manquantes.
- Suivre sa progression.

### Administrateur

L'administrateur peut :
- Créer des cartes dans le catalogue.
- Modifier les cartes existantes.
- Attribuer une carte à un collectionneur.
- Créditer le solde d'un collectionneur.

## Organisation des données

### Carte du catalogue

Une carte du catalogue définit les informations communes à tous ses exemplaires :
- Numéro.
- Nom.
- Description.
- Catégorie.
- Matière.
- Rareté.
- Statistiques.

Les catégories comprennent notamment les enseignants, les lieux et les objets.

Chaque carte possède une rareté parmi les suivantes :
- Commune.
- Rare.
- Épique.
- Légendaire.

### Exemplaire de carte

Un exemplaire est une occurrence individuelle d’une carte du catalogue, possédée par un collectionneur. Il possède un identifiant et une date d’obtention.

Plusieurs exemplaires peuvent correspondre à une même carte du catalogue.

### Collection

Une collection appartient à un collectionneur et contient ses exemplaires.

- Chaque exemplaire correspond à une seule carte du catalogue.
- Chaque exemplaire possède un seul propriétaire à un instant donné.

## Règles métier

1. Une même carte du catalogue peut exister en plusieurs exemplaires.
2. Un collectionneur peut posséder plusieurs exemplaires d’une même carte. Les exemplaires supplémentaires sont des doublons.
3. Une carte est considérée comme manquante si le collectionneur n’en possède aucun exemplaire.
4. La progression correspond à la proportion de cartes distinctes possédées par rapport au nombre total de cartes du catalogue.
5. Les doublons n’augmentent pas la progression.

## Boosters et portefeuille

L'obtention de cartes passe par l'ouverture de boosters, selon les règles fixées par l'ADR 0003 :

- Deux boosters prédéfinis, sans configuration possible : le **classique** (4 slots dans la distribution complète 75 / 20 / 4 / 1 %, plus un slot dédié rare-ou-mieux 80 / 16 / 4 %) à 50 IzlyDollars, et le **premium** (5 slots rare-ou-mieux) à 200 IzlyDollars.
- Le solde vaut 500 IzlyDollars à l'inscription. La récompense quotidienne ajoute 100 IzlyDollars, une seule fois par fenêtre de 24 heures, sur réclamation explicite du collectionneur.
- Chaque collectionneur dispose d'un stock de boosters gratuits : 1 à l'inscription, rechargé d'un booster toutes les 12 heures, avec un plafond de 2 en attente. Ouvrir un booster gratuit ne débite pas le solde.
- Chaque slot du booster est tiré dans la distribution de rareté associée ; si le catalogue ne contient aucune carte de la rareté tirée, le tirage se replie sur la rareté disponible la plus proche.

## API

L'API REST expose le catalogue, les comptes, les collections, les boosters et le portefeuille. La documentation interactive (OpenAPI) est disponible sur `/docs` quand l'API tourne.

### Authentification

Les routes protégées exigent un jeton d'accès, obtenu à la connexion et envoyé dans l'en-tête `Authorization: Bearer <jeton>`. Le jeton est valable une heure par défaut.

- **401** : jeton absent, invalide ou expiré.
- **403** : jeton valide, mais l'utilisateur n'a pas les droits nécessaires (par exemple un collectionneur qui tente de créer une carte).

Un compte créé par `/auth/register` est toujours un collectionneur. Le compte administrateur est créé au démarrage à partir de la configuration (voir la section Configuration).

### Routes

| Méthode | Route                        | Accès | Description                                                                                       | Codes de retour |
|---|------------------------------|---|---------------------------------------------------------------------------------------------------|---|
| GET | `/cards`                     | Public | Liste les cartes triées par numéro. Filtre facultatif : `?category=teacher`, `place` ou `object`. | 200, 422 si la catégorie est inconnue |
| GET | `/cards/{number}`            | Public | Renvoie la fiche d'une carte.                                                                     | 200, 404 si le numéro n'existe pas |
| POST | `/cards`                     | **Administrateur** | Crée une carte. Le numéro est fourni dans le corps.                                               | 201, 401, 403, 409 si le numéro existe, 422 si les données sont invalides |
| PUT | `/cards/{number}`            | **Administrateur** | Remplace les informations d'une carte.                                                            | 200, 401, 403, 404 si la carte est inconnue, 422 si les données sont invalides |
| POST | `/auth/register`             | Public | Crée un compte collectionneur.                                                                    | 201, 409 si le nom est pris, 422 si les données sont invalides |
| POST | `/auth/login`                | Public | Renvoie un jeton d'accès.                                                                         | 200, 401 si les identifiants sont invalides |
| GET | `/me`                        | Connecté | Renvoie le compte connecté.                                                                       | 200, 401 |
| GET | `/me/collection`             | Connecté | Mes exemplaires.                                                                                  | 200, 401 |
| GET | `/me/collection/duplicates`  | Connecté | Mes doublons.                                                                                     | 200, 401 |
| GET | `/me/collection/missing`     | Connecté | Mes cartes manquantes.                                                                            | 200, 401 |
| GET | `/me/progress`               | Connecté | Ma progression, entre 0 et 1.                                                                     | 200, 401 |
| GET | `/boosters`                  | Public | Liste les boosters proposés à la vente, avec leur prix en IzlyDollars.                             | 200 |
| POST | `/boosters/{type}/open`      | Connecté | Ouvre un booster : gratuit si `"free": true` (consomme le stock), payant sinon. Renvoie les 5 cartes obtenues. | 200, 401, 404 si le type est inconnu, 409 si le stock gratuit est vide ou le solde insuffisant |
| GET | `/wallet`                    | Connecté | Renvoie mon solde en IzlyDollars.                                                                 | 200, 401 |
| POST | `/wallet/daily`              | Connecté | Réclame la récompense quotidienne (+100 IzlyDollars, une fois par 24 h).                          | 200, 401, 409 si déjà réclamée |
| POST | `/admin/users/{user_id}/cards` | **Administrateur** | Attribue une carte à un utilisateur.                                                        | 201, 401, 403, 404 |
| POST | `/admin/users/{user_id}/wallet` | **Administrateur** | Crédite le solde d'un utilisateur.                                                          | 200, 401, 403, 404, 422 si le montant n'est pas strictement positif |
| GET | `/health` | Public | Sonde de vie de l'application.                                                              | 200 |

Exemple de réponse de `GET /cards/7` :

```json
{
  "number": 7,
  "name": "Busson",
  "description": "Roi de la virtualisation",
  "category": "teacher",
  "subject": "sysres",
  "rarity": "rare",
  "hp": 100,
  "attack": 30,
  "effect": null
}
```

Les erreurs métier sont renvoyées au format `{"detail": "message"}`.

Pour le moment, le catalogue et les comptes sont stockés en mémoire : ils sont vides au démarrage et perdus à l'arrêt.

## Configuration

L'application lit sa configuration dans l'environnement (voir `.env.example`). Le fichier `.env` contient des secrets : il n'est jamais versionné.

| Variable | Rôle | Obligatoire |
|---|---|---|
| `JWT_SECRET` | Clé de signature des jetons, 32 caractères minimum | Oui |
| `JWT_LIFETIME_MINUTES` | Durée de vie d'un jeton en minutes, 60 par défaut | Non |
| `ADMIN_USERNAME`, `ADMIN_PASSWORD` | Compte administrateur créé au démarrage | Non, mais les deux vont ensemble |
| `CATALOG_FILE` | Chemin du fichier JSON chargé dans le catalogue au démarrage (`data/catalog.json`) | Non, le catalogue est vide sans lui |
L'application refuse de démarrer si `JWT_SECRET` est absent ou trop court.

Pour générer un secret :

```bash
uv run python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Lancer l'API : `uv run uvicorn main:app --reload --env-file .env`.

## Précautions sur le contenu

Les cartes représentant des enseignants doivent rester bienveillantes.

***

## Bilan du projet

- **Architecture hexagonale** : les ports sont écrits dans le vocabulaire du métier ; passer de SQL à InMemory ne toucherait qu'un fichier, la composition root (`src/monapp/config.py`).
- **TDD** : chaque fonctionnalité est née d'un test rouge validé avant l'implémentation verte, committés dans cet ordre.
- **Points difficiles** : les exigences du Quality Gate SonarQube et des tests qui passaient sans couvrir la ligne visée.

## Documentation

- [Glossaire](docs/GLOSSAIRE.md) : le vocabulaire du projet, cohérent avec ce README.
- [Contributing](CONTRIBUTING.md) : nos règles de nommage, de tests, de relecture et les consignes héritées du gabarit.

## Démarrer en 5 commandes

```bash
git clone <votre-depot> && cd <votre-depot>
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest                                                # doit etre vert
cp .env.example .env                                  # puis renseigner JWT_SECRET dans .env
uvicorn main:app --reload --env-file .env             # http://127.0.0.1:8000/docs
```

### Variante avec uv

Si vous avez [uv](https://docs.astral.sh/uv/) (`curl -LsSf https://astral.sh/uv/install.sh | sh`),
pas besoin de créer ni d'activer le venv à la main :

```bash
git clone <votre-depot> && cd <votre-depot>
uv sync --extra dev                                   # cree .venv et installe tout, dev compris
uv run pytest                                         # doit etre vert
cp .env.example .env                                  # puis renseigner JWT_SECRET dans .env
uv run uvicorn main:app --reload --env-file .env      # http://127.0.0.1:8000/docs
```

`uv run` exécute la commande dans le `.venv` du projet, sans `source`.
`uv sync` génère un fichier `uv.lock` : **commitez-le**, il fige les versions
exactes pour toute l'équipe. Pour ajouter une dépendance, utilisez
`uv add <paquet>` (ou `uv add --optional dev <paquet>` pour un outil de dev)
plutôt que `pip install` : `pyproject.toml` et `uv.lock` sont mis à jour
ensemble.

La base de données (`docker compose up -d`) ne sert qu'à partir de la
séance 3. Inutile d'y toucher avant.

## Raccourcis `make`

Le `Makefile` rejoue en local ce que fait la CI. Il passe par `uv run` si uv
est installé, sinon il utilise le venv actif.

| Commande | Effet |
|---|---|
| `make install` | installe le projet et les outils de dev |
| `make lint` | ruff + black, comme l'étage `lint` |
| `make test` | pytest avec couverture, comme l'étage `tests` |
| `make run` | lance l'API en mode développement |
| `make docker-build` | construit l'image `monapp:<sha du commit>` |
| `make docker-run` | construit puis lance l'image sur le port 8000 |
| `make docker-login` / `make docker-push` | se connecte au registry GitLab et y pousse l'image |
| `make helm-lint` / `make helm-template` / `make helm-package` | chart Helm du dossier `helm/` |
| `make helm-login` / `make helm-push` | se connecte au registry et y pousse le chart (OCI) |

**Avant chaque push : `make lint test`.**

`make help` liste toutes les cibles.
