# Gabarit de projet - RA-05-08 Qualite de developpement

Point de depart de votre projet. Clonez, renommez, et commencez.

## Demarrer en 5 commandes

```bash
git clone <votre-depot> && cd <votre-depot>
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest                      # doit etre vert
uvicorn main:app --reload   # http://127.0.0.1:8000/docs
```

### Variante avec uv

Si vous avez [uv](https://docs.astral.sh/uv/) (`curl -LsSf https://astral.sh/uv/install.sh | sh`),
pas besoin de créer ni d'activer le venv a la main :

```bash
git clone <votre-depot> && cd <votre-depot>
uv sync --extra dev                    # cree .venv et installe tout, dev compris
uv run pytest                          # doit etre vert
uv run uvicorn main:app --reload       # http://127.0.0.1:8000/docs
```

`uv run` execute la commande dans le `.venv` du projet, sans `source`.
`uv sync` genere un fichier `uv.lock` : **commitez-le**, il fige les versions
exactes pour toute l'equipe. Pour ajouter une dependance, utilisez
`uv add <paquet>` (ou `uv add --optional dev <paquet>` pour un outil de dev)
plutot que `pip install` : `pyproject.toml` et `uv.lock` sont mis a jour
ensemble.

La base de donnees (`docker compose up -d`) ne sert qu'a partir de la
seance 3. Inutile d'y toucher avant.

## Ce que contient ce gabarit

```
main.py              hello world - le point d'entree
src/monapp/          l'arborescence hexagonale, vide, avec un README par paquet
tests/               un test, plus le garde-fou architectural
.gitlab-ci.yml       4 etages, commentes ligne a ligne, 3 desactives
Makefile             raccourcis pour rejouer la CI en local (make help)
```

## Raccourcis `make`

Le `Makefile` rejoue en local ce que fait la CI. Il passe par `uv run` si uv
est installe, sinon il utilise le venv actif.

| Commande | Effet |
|---|---|
| `make install` | installe le projet et les outils de dev |
| `make lint` | ruff + black, comme l'etage `lint` |
| `make test` | pytest avec couverture, comme l'etage `tests` |
| `make run` | lance l'API en mode developpement |
| `make docker-build` | construit l'image `monapp:<sha du commit>` |
| `make docker-run` | construit puis lance l'image sur le port 8000 |
| `make docker-login` / `docker-push` | se connecte au registry GitLab et y pousse l'image |
| `make helm-lint` / `helm-template` / `helm-package` | chart Helm du dossier `helm/` (cours Kubernetes) |
| `make helm-login` / `helm-push` | se connecte au registry et y pousse le chart (OCI) |

Pour le registry, creez un token d'acces GitLab (scopes `read_registry` et
`write_registry`) et passez-le **par variable d'environnement**, jamais dans
un fichier du depot :

```bash
export REGISTRY_USER=<votre-login> REGISTRY_TOKEN=<votre-token>
export REGISTRY_IMAGE=registry.gitlab.com/<groupe>/<projet>
make docker-login docker-push
make helm-login helm-push       # chart pousse dans $REGISTRY_IMAGE/charts
```

`make help` liste toutes les cibles. **Avant chaque push : `make lint test`.**

Chaque dossier de `src/monapp/` contient un `README.md` qui dit ce qui y va et
ce qui n'y va pas. **Lisez-les au moment de vous demander ou ranger un
fichier** : la reponse y est.

## Ce qu'il faut supprimer, et quand

Presque rien :

| Fichier | Quand |
|---|---|
| `src/monapp/domain/greeting.py` | une fois votre premier vrai cas d'usage en place |
| `tests/unit/test_greeting.py` | en meme temps |
| la route `/hello/{nom}` de `main.py` | en meme temps |

**Pas avant** : c'est ce qui garde le pipeline vert en attendant.

## Ce qu'il ne faut jamais supprimer

- `tests/unit/test_architecture.py` - livrable note du projet
- les etages du `.gitlab-ci.yml` - vous les activerez un par un
- `sonar-project.properties`
- la route `/health` - la CI et les correcteurs s'en servent
- les `README.md` des paquets

## La CI, seance par seance

| Etage | Etat | Activation |
|---|---|---|
| `lint` | actif | - |
| `tests` | desactive | seance 2 |
| `sonarqube` | desactive | seance 4 |
| `image-docker` | desactive | seance 5 |

Pour activer un etage, supprimez les deux lignes `rules: - when: never` du job.
Le fichier est commente : lisez-le avant d'y toucher, c'est un support de cours.

## Ou poser une question

Sur votre Discord entre vous, comme d'habitude. Et pour les questions
techniques qui interessent tout le monde : **ouvrez une issue sur ce depot**.
Une reponse sur Discord se perd ; une reponse en issue sert a toute la promo,
et a la suivante.
