# ADR 0002 - Catalogue chargé depuis un fichier JSON

## Statut

Accepté - 2026-12-09

## Contexte

L'application doit proposer un catalogue de cartes existant dès le démarrage, sans qu'un administrateur doive tout saisir à la main. Le projet ne comporte pas de base de données : les dépôts (`CardRepository`, `UserRepository`, `CollectionRepository`) sont en mémoire et repartent vides à chaque lancement. Le catalogue doit donc être rechargé d'un démarrage à l'autre sans introduire de nouvelle infrastructure.

## Décision

Le catalogue est stocké dans un fichier JSON et chargé en mémoire au démarrage. Le chemin du fichier est configurable par la variable d'environnement `CATALOG_FILE`, lue par `Settings` ; sans cette variable, l'application démarre avec un catalogue vide.

Le chargement passe par un adapter dédié (`JsonCatalogLoader`) qui alimente le dépôt de cartes en mémoire (`build_card_repository`). Chaque entrée est reconstruite en entité `Card`, donc validée par les règles du domaine (catégorie, rareté, matière, cohérence enseignant/effet, PV > 0). Un fichier illisible ou une carte invalide lève `InvalidCatalogFileError` et empêche le démarrage.

Le fichier sert uniquement au chargement initial : les cartes créées ou modifiées via l'API ne sont jamais réécrites dedans.

## Conséquences

**Facilite :** un jeu de cartes de démonstration versionné dans le dépôt (`data/catalog.json`), modifiable avec un éditeur de texte ; aucun serveur à installer ; le chargement est testable unitairement ; un fichier invalide est détecté au démarrage plutôt qu'au premier accès.

**Coûte :** les cartes créées ou modifiées par un administrateur via l'API sont perdues au redémarrage, seul le fichier fait foi.

## Alternatives écartées

- **SQLite** : persistance réelle, mais introduit un ORM et un moteur dans un projet volontairement sans base de données, pour un besoin limité à un jeu de départ statique.
- **Cartes définies en dur dans le code** : mélange données et métier, et modification impossible sans toucher au code ; écarté car le jeu de cartes doit rester une donnée, pas du code.
