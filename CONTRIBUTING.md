# Le cahier des règles du groupe — CampusDex

## Nos règles de nommage

Nous utilisons l’anglais pour le code et le français pour la documentation du projet.

| Élément | Convention | Exemples |
|---|---|---|
| Classes | `PascalCase`, nom au singulier | `Card`, `CardInstance`, `TradeOffer` |
| Fonctions et méthodes | `snake_case`, verbe exprimant l’action | `propose_trade`, `accept_trade` |
| Variables et paramètres | `snake_case`, nom explicite | `collector_id`, `owned_cards` |
| Constantes | `UPPER_SNAKE_CASE` | `MAX_TRADE_ITEMS` |
| Modules et fichiers Python | `snake_case` | `trade_offer.py` |
| Fichiers de tests | `test_<module>.py` | `test_trade_offer.py` |
| Fonctions de tests | `test_<comportement>_<condition>` | `test_accept_trade_fails_when_card_is_not_owned` |
| Branches | `<type>/<description-courte>` | `feature/card-catalog`, `fix/trade-validation`, `docs/domain-glossary` |

## Git Flow

Nous utilisons un Git Flow simplifié, adapté à la taille du groupe.

### Branches permanentes

- `main` : contient l'historique de production. Chaque commit est déployable et le pipeline doit y être vert.
- `develop` : branche d'intégration. Toutes les nouvelles fonctionnalités y convergent.

### Branches de travail

| Branche | Part de | Retourne dans | Exemple |
|---|---|---|---|
| `feature/<description>` | `develop` | `develop` | `feature/card-catalog` |
| `fix/<description>` | `develop` (ou `main` en urgence) | `develop` (ou `main`) | `fix/trade-validation` |
| `release/x.y.z` | `develop` | `develop` et `main` | `release/1.2.0` |
| `hotfix/<description>` | `main` | `main` et `develop` | `hotfix/health-route` |

### Règles

- On ne pousse jamais directement sur `main` ni sur `develop` : tout passe par une merge request relue.
- Une branche de travail porte une seule fonctionnalité ou correction.
- Les branches sont nommées en anglais, en `kebab-case`.
- Une fois la merge request fusionnée, la branche de travail est supprimée.
- Les versions sont étiquetées sur `main` au format SemVer : `v1.2.0`.

### Résumé du cycle

1. `git checkout develop && git pull`
2. `gitflow feature start ma-fonctionnalite`
3. Commits conventionnels + `make lint test` avant chaque push.
4. Merge request vers `develop`, reluée et approuvée par un autre membre.
5. Fusion, puis suppression de la branche.

## Conventional Commits

Tous nos messages de commit suivent la spécification Conventional Commits.

### Format

```
<type>(<scope>): <description courte>

[corps optionnel]

[footer optionnel, ex. : Closes #42]
```

- La description est en minuscules, sans point final, impératif.
- Le `scope` est optionnel et en anglais : `cards`, `collection`, `trade`, `api`, `db`, `ci`.
- L anglais est également recommandé pour le message lui-même, comme le code.

### Types autorisés

| Type | Usage |
|---|---|
| `feat` | nouvelle fonctionnalité |
| `fix` | correction de bug |
| `docs` | documentation seule (README, glossaire, docstrings) |
| `test` | ajout ou correction de tests, sans changer le comportement |
| `refactor` | réorganisation du code, ni `feat` ni `fix` |
| `style` | formatage, sans changement logique |
| `perf` | amélioration des performances |
| `ci` | pipeline, Makefile, configuration Docker/Helm/Sonar |
| `chore` | maintenance : dépendances, scripts, tâches diverses |

### Exemples

```
feat(cards): generate catalog card from admin form
fix(collection): exclude duplicates from progression count
docs(glossary): define rarity and its role for boosters
test(collection): missing cards are not owned instances
ci: enable sonarqube stage for session 4
```

Une feature branch typique alterne `feat`, `test` et `docs` : chaque commit reste
lisible et la revue s'en trouve facilitée.

## Taille maximale d’une fonction

Nous fixons une limite de 20 lignes de corps de fonction.

Pour appliquer cette règle :

- Les lignes de code non vides sont comptées, pas les commentaires.
- La signature n'est pas comptée.
- Cette limite est également appliquée aux fonctions de test.

Une fonction réalise une responsabilité identifiable. Nous la découpons si elle mélange plusieurs responsabilités, même si elle reste sous les 25 lignes.

## Nombre maximal de paramètres

Une fonction ou une méthode reçoit au maximum 4 paramètres, hors `self` et `cls`.

## Comment on écrit nos tests

### Convention et organisation

- Les tests utilisent `pytest` et respectent la structure du gabarit.
- Les tests unitaires vivent dans `tests/unit/`.
- Les tests d’intégration, si nous en ajoutons, vivent dans `tests/integration/`.
- Les fixtures partagées sont placées dans le `conftest.py` du répertoire concerné.
- Une fixture utilisée par un seul fichier reste dans ce fichier.
- Les fixtures ont des noms explicites : `collector_with_duplicates`, `pending_trade_offer`.

### Un test = un comportement

Chaque test vérifie un comportement dans une situation donnée.

Nous suivons une structure lisible :

1. Préparer les données.
2. Exécuter l’action.
3. Vérifier le résultat.

Plusieurs assertions sont autorisées lorsqu’elles décrivent le même comportement. Par exemple, vérifier un échange réussi peut nécessiter de contrôler le propriétaire des deux exemplaires et le statut de l’échange.

### Engagements sur les tests

- Toute nouvelle règle métier est accompagnée de tests.
- Les tests sont indépendants de leur ordre d’exécution.
- Les tests unitaires ne dépendent ni d’un service réseau réel ni d’une base de données externe.
- Nous maîtrisons les dates et l’aléatoire lorsque le comportement testé en dépend.

## Qui revoit quoi, et quand

### Avant de demander une relecture

L’auteur :

- relit son propre diff ;
- décrit ce qui change et comment le vérifier ;
- ajoute ou adapte les tests ;
- attend un pipeline vert ;
- désigne un autre membre comme relecteur.

### Répartition des relectures

- Chaque merge request est relue et approuvée par au moins un autre membre.
- Les relecteurs tournent pour éviter que chacun ne connaisse qu’une partie du projet.

### Pendant la relecture

Le relecteur vérifie :

- le respect du besoin et des règles métier ;
- la lisibilité du code et le respect du présent cahier ;
- la pertinence des tests ;
- le respect de l’architecture du gabarit ;
- l’absence de secrets et de modifications parasites.


### Fusion

L’auteur peut fusionner sa merge request uniquement si :

- un autre membre l’a approuvée ;
- le pipeline correspondant est vert ;
- aucun conflit.

Toute modification du code après approbation nécessite une nouvelle validation du relecteur.

## Notre définition de « terminé »

Une tâche passe en « fait » lorsque toutes les conditions applicables sont remplies :

- [ ] Le comportement attendu est implémenté.
- [ ] Les règles métier concernées sont testées.
- [ ] Les tests existants passent.
- [ ] Le pipeline est vert.
- [ ] La documentation et le glossaire sont mis à jour.
- [ ] La merge request a été relue et approuvée par un autre membre.
- [ ] La merge request est fusionnée dans `develop` (ou `main` pour une release ou un hotfix).

## Règles imposées par le cours — non négociables

- `main` et `develop` sont protégées : aucun push direct, tout passe par une merge request.
- Une merge request est relue et approuvée par un autre membre avant fusion.
- Une merge request au pipeline rouge n’est pas relue.
- `tests/unit/test_architecture.py` ne se supprime pas et ne se contourne pas.
- Aucun secret dans le dépôt.

## Consignes héritées du gabarit

Ces consignes proviennent du README du gabarit de cours ; elles restent valables pour CampusDex.

### Ce qu'il faut supprimer, et quand

Presque rien :

| Fichier | Quand |
|---|---|
| `src/monapp/domain/greeting.py` | une fois notre premier vrai cas d'usage en place |
| `tests/unit/test_greeting.py` | en même temps |
| la route `/hello/{nom}` de `main.py` | en même temps |

**Pas avant** : c'est ce qui garde le pipeline vert en attendant.

### Ce qu'il ne faut jamais supprimer

- `tests/unit/test_architecture.py` — livrable noté du projet
- les étages du `.gitlab-ci.yml` — nous les activerons un par un
- `sonar-project.properties`
- la route `/health` — la CI et les correcteurs s'en servent
- les `README.md` des paquets

Chaque dossier de `src/monapp/` contient un `README.md` qui dit ce qui y va et
ce qui n'y va pas. **Lisons-les au moment de nous demander où ranger un
fichier** : la réponse y est.

### La CI, séance par séance

| Étage | État | Activation |
|---|---|---|
| `lint` | actif | - |
| `tests` | désactivé | séance 2 |
| `sonarqube` | désactivé | séance 4 |
| `image-docker` | désactivé | séance 5 |

Pour activer un étage, supprimer les deux lignes `rules: - when: never` du job.
Le fichier est commenté : le lire avant d'y toucher.

### Registry Docker et Helm

Pour pousser l'image ou le chart vers le registry GitLab, créer un token
d'accès (scopes `read_registry` et `write_registry`) et le passer **par
variable d'environnement**, jamais dans un fichier du dépôt :

```bash
export REGISTRY_USER=<notre-login> REGISTRY_TOKEN=<notre-token>
export REGISTRY_IMAGE=registry.gitlab.com/<groupe>/<projet>
make docker-login docker-push
make helm-login helm-push       # chart poussé dans $REGISTRY_IMAGE/charts
```
