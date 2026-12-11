# ADR 0003 - Boosters, tirage aléatoire et économie en IzlyDollars

## Statut

Accepté - 2026-12-11

## Contexte

L'obtention de cartes repose actuellement sur une action de l'administrateur : il attribue des exemplaires à la main (`GrantCard`, `POST /admin/users/{user_id}/cards`). Le glossaire qualifie cette action de « transitoire, remplacée par l'ouverture des boosters », et la rareté des cartes (`Rarity`) n'intervient dans aucun mécanisme d'obtention.

Il faut définir comment un collectionneur obtient des cartes : la composition des boosters, la manière dont la rareté est tirée, et l'économie qui encadre l'ouverture (booster gratuit quotidien, achat avec une monnaie). Le projet n'a ni base de données ni planificateur : tout état doit vivre dans les dépôts en mémoire, et tout aléatoire doit rester testable de façon déterministe.

## Décision

### Boosters prédéfinis

Deux types de boosters, définis dans le domaine, sans CRUD d'administration :

| Type | Composition | Prix |
|---|---|---|
| `CLASSIC` | 5 cartes : 4 slots à 75 / 20 / 4 / 1 % (commune, rare, épique, légendaire) + 1 slot dédié « rare ou mieux » | 50 IzlyDollars |
| `PREMIUM` | 5 cartes, toutes dans la distribution « rare ou mieux » renormalisée (80 / 16 / 4 %) | 200 IzlyDollars |

La garantie « au moins 1 rare ou mieux » du booster classique est implémentée par un **slot dédié** : un slot sur cinq est tiré dans la distribution « rare ou mieux » renormalisée, les quatre autres dans la distribution complète. Les doublons sont autorisés dans un booster. Si le catalogue ne contient aucune carte d'une rareté, le tirage retombe sur la meilleure rareté disponible plutôt que d'échouer.

### Économie IzlyDollars

Le collectionneur possède un solde (`balance` sur `User`), toujours positif ou nul :

- solde initial de 500 IzlyDollars à l'inscription ;
- récompense de connexion quotidienne de +100, réclamée explicitement, une seule fois par fenêtre de 24 heures ;
- un administrateur peut créditer un utilisateur de tout montant strictement positif ;
- les gains par duels ou échanges sont prévus mais hors périmètre de cette itération.

### Booster gratuit

Un compteur de boosters gratuits par collectionneur, recharge d'un booster toutes les 12 heures, **plafonné à 2 en attente** : le stock se cumule jusqu'au plafond, rien n'est perdu au-delà. L'ouverture d'un booster gratuit est explicite, ne débite pas le solde et décrémente le compteur.

### Aléatoire injecté par un port

Le domaine ne fait appel à aucun module d'aléatoire. Un port `RandomSource` (Protocol, dans `application/`) expose `next_float() -> float`, un nombre dans `[0, 1)`. La logique de probabilité (distributions, mapping d'un nombre sur une rareté, choix d'une carte dans un pool) reste dans le domaine sous forme de fonctions pures ; l'infrastructure fournit `SystemRandomSource` (vrai hasard) et les tests fournissent un fake à séquence contrôlée. Le choix de l'implémentation se fait uniquement dans `config.py`, comme pour `Clock` et `IdGenerator`.

## Conséquences

**Facilite :** un tirage entièrement déterministe en test (chaque scénario est déclenché par une séquence de valeurs du fake) ; une économie extensible aux duels et échanges sans changer le solde ni les cas d'usage existants ; un stock gratuit qui récompense la régularité sans perdre de boosters ; l'action d'attribution administrative reste disponible en support pendant la transition.

**Coûte :** l'état économique (solde, stock gratuit) vit en mémoire et repart à zéro au redémarrage, comme le reste des dépôts ; le hasard de production dépend de `SystemRandomSource` ; les récompenses quotidiennes réclamées explicitement exigent un endpoint de plus qu'un crédit automatique au login.

## Alternatives écartées

- **Système de pitié (upgrade)** : les 5 slots tirés à 75/20/4/1, le dernier promu en rare si rien n'atteint la rare. Rejeté : le slot dédié donne une garantie structurelle, plus simple à tester et à expliquer, sans cas particulier de promotion.
- **Booster gratuit sur jour calendaire** : Rejeté au profit de la fenêtre de 12 heures cumulable, qui récompense mieux la régularité.
- **Récompense quotidienne créditée automatiquement au login** : effet de bord caché dans un cas d'usage d'authentification, plus difficile à tester et à auditer. Rejeté au profit d'une réclamation explicite.
- **Boosters configurables par l'administrateur** : introduit un CRUD et un stockage de configuration pour deux types fixes. Rejeté : les types sont des règles métier, donc du domaine.
- **Appel direct à `random` dans le domaine** : rendrait les tests non déterministes et violerait le test d'architecture. Rejeté au profit du port `RandomSource`.
