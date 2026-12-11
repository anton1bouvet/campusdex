# Glossaire de CampusDex

Ce glossaire décrit le vocabulaire du projet. La colonne « Code » donne le nom utilisé dans le code, écrit en anglais conformément au CONTRIBUTING.

## Entités et acteurs

| Terme | Définition | Code |
|---|---|---|
| Utilisateur | Compte identifié par un nom d’utilisateur unique (insensible à la casse, 3 caractères minimum) et un mot de passe de 8 caractères minimum, conservé uniquement sous forme de hash. | `User` |
| Rôle | Niveau de droits d’un utilisateur : collectionneur ou administrateur. Un utilisateur ne choisit jamais son rôle : un compte créé à l’inscription est toujours un collectionneur. | `Role` (`COLLECTOR`, `ADMIN`) |
| Collectionneur | Utilisateur de rôle collectionneur. Il possède une collection et consulte ses cartes, ses doublons, ses cartes manquantes et sa progression. | `User` (`Role.COLLECTOR`) |
| Administrateur | Utilisateur de rôle administrateur. Il crée et modifie les cartes du catalogue, et attribue des cartes aux collectionneurs. | `User` (`Role.ADMIN`) |
| Carte du catalogue | Définition commune d’une carte, comprenant son numéro, son nom, sa description, sa catégorie, sa rareté et, selon sa catégorie, sa matière, ses statistiques ou son effet. | `Card` |
| Exemplaire de carte | Occurrence individuelle d’une carte du catalogue, avec un identifiant, un propriétaire et une date d’obtention. Il référence sa carte par son numéro. | `CardInstance` |
| Collection | Ensemble des exemplaires possédés par un collectionneur. | `CollectionRepository` |
| Jeton d’accès | Preuve d’identité temporaire délivrée à la connexion, valable une heure par défaut. Il est envoyé dans l’en-tête `Authorization: Bearer`. | `TokenService` |

## Notions et attributs

| Terme | Définition | Code |
|---|---|---|
| Catalogue | Ensemble des cartes existantes dans l’application, indépendamment des exemplaires possédés par les collectionneurs. | `catalog` |
| Numéro | Identifiant entier d’une carte dans le catalogue, supérieur ou égal à 1 et unique. | `number` |
| Catégorie | Type d’élément représenté par une carte : enseignant, action, objet ou lieu. | `Category` (`TEACHER`, `ACTION`, `OBJECT`, `PLACE`) |
| Enseignant | Carte représentant un enseignant. C’est la seule catégorie qui a une matière et des statistiques. | `Category.TEACHER` |
| Action | Carte représentant une action de jeu (vacataire, soutenance, DS). Elle a un effet. | `Category.ACTION` |
| Objet | Carte représentant un objet du quotidien de l’IUT (café, sandwich du CROUS…). Elle a un effet. | `Category.OBJECT` |
| Lieu | Carte représentant une salle ou un bâtiment de l’IUT. Elle a un effet. | `Category.PLACE` |
| Matière | Discipline d’un enseignant, choisie dans une liste fermée : Maths, Algo, Cyber, SysRes, Data, Web. Obligatoire pour une carte enseignant, absente pour les autres catégories. | `Subject` |
| Statistiques | Valeurs chiffrées d’une carte enseignant : points de vie et attaque. Absentes des autres catégories. Elles ne sont pas utilisées pour des combats dans le périmètre actuel. | `Stats` |
| Points de vie (PV) | Statistique de résistance d’un enseignant. Valeur entière strictement positive. | `hp` |
| Attaque | Statistique de puissance d’un enseignant. Valeur entière positive ou nulle. | `attack` |
| Effet | Comportement propre à une carte action, objet ou lieu, décrit par un type (`kind`) et ses paramètres. Absent des cartes enseignant. | `effect` |
| Rareté | Classification d’une carte : commune, rare, épique ou légendaire. Elle détermine la probabilité d’obtenir la carte dans un booster (voir tirage). | `Rarity` (`COMMON`, `RARE`, `EPIC`, `LEGENDARY`) |
| Doublon | Exemplaire supplémentaire d’une carte dont le collectionneur possède déjà un exemplaire. Parmi les exemplaires d’une même carte, le plus ancien est l’original, les autres sont des doublons. | `find_duplicates` |
| Carte manquante | Carte du catalogue dont le collectionneur ne possède aucun exemplaire. | `find_missing` |
| Progression | Proportion de cartes distinctes possédées par rapport au nombre total de cartes du catalogue, comprise entre 0 et 1. Les doublons ne sont pas comptabilisés. Elle vaut 0 si le catalogue est vide. | `compute_progress` |
| Fichier catalogue | Fichier JSON contenant les cartes chargées au démarrage de l’application (`CATALOG_FILE`). | `load_cards` |
| Booster | Paquet de 5 cartes obtenues par tirage, prédéfini en deux types sans configuration possible : le classique et le premium. Décision à l’ADR 0003. | `BoosterType` (`CLASSIC`, `PREMIUM`) |
| Tirage | Sélection des cartes d’un booster : chaque slot est tiré dans une distribution de rareté à partir d’un nombre de `[0, 1)` fourni par une source aléatoire injectée, jamais par un module d’aléatoire appelé directement. | `pick_rarity`, `RandomSource` |
| Slot dédié | Slot du booster classique garanti « rare ou mieux » : il est tiré dans la distribution renormalisée 80 / 16 / 4 % au lieu de la distribution complète, ce qui garantit au moins une carte rare ou mieux par booster classique. | `RARE_OR_BETTER` |
| Repli de rareté | Comportement du tirage quand le catalogue ne contient aucune carte de la rareté demandée : le pool de cartes retombe sur la meilleure rareté disponible plutôt que d’échouer. | `pool_for_rarity` |
| IzlyDollar | Monnaie du jeu, unité du solde d’un collectionneur. Elle permet d’acheter des boosters payants. | `balance` |
| Solde | Montant d’IzlyDollars d’un collectionneur, toujours positif ou nul. Il vaut 500 à l’inscription, est augmenté par la récompense quotidienne et le crédit administrateur, et diminué par l’achat d’un booster payant. | `User.balance` |
| Récompense quotidienne | Gain de 100 IzlyDollars réclamé explicitement par le collectionneur, une seule fois par fenêtre de 24 heures. Elle n’est jamais créditée automatiquement à la connexion. | `ClaimDailyReward` |
| Stock de boosters gratuits | Compteur de boosters gratuits d’un collectionneur : il recharge un booster toutes les 12 heures et se cumule jusqu’à un plafond de 2 en attente. Ouvrir un booster gratuit décrémente ce compteur sans débiter le solde. | `BoosterStock` |

## Règles de validité d’une carte

- Le numéro est supérieur ou égal à 1.
- Le nom n’est pas vide.
- Une carte enseignant a une matière et des statistiques, et n’a pas d’effet.
- Une carte action, objet ou lieu a un effet, et n’a ni matière ni statistiques.
- Les PV sont strictement positifs et l’attaque est positive ou nulle.

## Actions principales

| Action | Description |
|---|---|
| Consulter le catalogue | Afficher les cartes existantes dans l’application. |
| Filtrer les cartes | Restreindre l’affichage aux cartes d’une catégorie. |
| Consulter une fiche | Afficher les informations d’une carte du catalogue. |
| Créer un compte | S’inscrire : le compte créé est toujours un collectionneur. |
| Se connecter | Obtenir un jeton d’accès à partir de son nom d’utilisateur et de son mot de passe. |
| Consulter son compte | Afficher les informations du compte connecté. |
| Consulter sa collection | Afficher les exemplaires possédés. |
| Identifier ses doublons | Repérer les exemplaires supplémentaires des cartes déjà possédées. |
| Consulter ses cartes manquantes | Identifier les cartes du catalogue dont aucun exemplaire n’est possédé. |
| Suivre sa progression | Consulter la proportion de cartes distinctes possédées. |
| Créer une carte | Ajouter une nouvelle carte au catalogue, en tant qu’administrateur. |
| Modifier une carte | Mettre à jour les informations d’une carte du catalogue, en tant qu’administrateur. |
| Attribuer une carte | Ajouter un exemplaire à la collection d’un collectionneur, en tant qu’administrateur. Action de support maintenue pendant la transition ; l’obtention normale passe désormais par l’ouverture des boosters (ADR 0003). |
| Ouvrir un booster | Obtenir 5 cartes par tirage : gratuit si le stock de boosters gratuits en contient une, sinon payant en IzlyDollars. Les exemplaires obtenus rejoignent la collection, les doublons compris. |
| Réclamer sa récompense quotidienne | Recevoir 100 IzlyDollars, une fois par fenêtre de 24 heures, sur réclamation explicite du collectionneur. |

## Duels (évolution envisagée)

Ces termes préparent l’itération « duels » (voir `regles-duel.md`). Ils ne font pas partie du périmètre actuel tant que le README n’a pas été mis à jour.

| Terme | Définition | Code |
|---|---|---|
| Duel | Affrontement tour par tour entre deux collectionneurs, chacun avec son deck. | — |
| Terrain | Carte lieu tirée au sort au début d’un duel. Elle favorise ou pénalise certaines matières. | `Category.PLACE` |
| Avantage de matière | Relation entre deux matières : la matière qui a l’avantage augmente ses chances de coup critique contre l’autre. | — |
| Coup critique | Attaque qui ajoute 10 points d’attaque. Sa probabilité dépend des avantages de matière et du terrain. | — |
| Matière de soutien | Matière complémentaire (gestion de projet, langues…). Ses enseignants se jouent obligatoirement en duo avec un enseignant d’une matière principale. | — |
| Duo | Association de deux cartes jouées ensemble (vacataire, soutenance, matière de soutien). | — |