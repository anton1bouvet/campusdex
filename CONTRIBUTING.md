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
| Branches | `<type>/<description-courte>` | `feat/card-catalog`, `fix/trade-validation`, `docs/domain-glossary` |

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
- [ ] La merge request est fusionnée dans `main`.

## Règles imposées par le cours — non négociables

- `main` est protégée : aucun push direct, tout passe par une merge request.
- Une merge request est relue et approuvée par un autre membre avant fusion.
- Une merge request au pipeline rouge n’est pas relue.
- `tests/unit/test_architecture.py` ne se supprime pas et ne se contourne pas.
- Aucun secret dans le dépôt.