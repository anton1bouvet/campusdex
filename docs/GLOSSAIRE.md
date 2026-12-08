# Glossaire de CampusDex

Ce glossaire décrit le vocabulaire du périmètre actuel : le catalogue et les collections. La colonne « Code » donne le nom utilisé dans le code, écrit en anglais conformément au CONTRIBUTING.

## Entités et acteurs

| Terme | Définition | Code |
|---|---|---|
| Collectionneur | Utilisateur qui possède une collection et consulte ses cartes, ses doublons, ses cartes manquantes et sa progression. | `Collector` |
| Administrateur | Personne qui crée et modifie les cartes du catalogue. | `Admin` |
| Carte du catalogue | Définition commune d’une carte, comprenant son numéro, son nom, sa description, sa catégorie, sa matière, sa rareté et ses statistiques. | `Card` |
| Exemplaire de carte | Occurrence individuelle d'une carte du catalogue, avec un identifiant, un propriétaire et une date d'obtention. Il référence sa carte par son numéro.| `CardInstance` |
| Collection | Ensemble des exemplaires possédés par un collectionneur. | `Collection` |

## Notions et attributs

| Terme | Définition | Code |
|---|--|---|
| Catalogue | Ensemble des cartes existantes dans l’application, indépendamment des exemplaires possédés par les collectionneurs. | `catalog` |
| Numéro | Identifiant entier d’une carte dans le catalogue, supérieur ou égal à 1 et unique. | `number` |
| Catégorie | Type d’élément représenté par une carte : enseignant, lieu ou objet. | `Category` (`TEACHER`, `PLACE`, `OBJECT`) |
| Matière | Discipline associée à une carte, choisie dans une liste fermée : Maths, Gestion, QualitéDev, Frontend, Backend, Algo, Réseau, Virtualisation, Dev Efficace, BDD. Obligatoire pour une carte enseignant, absente pour un lieu ou un objet. | `Subject` |
| Statistiques | Valeurs chiffrées associées à une carte : points de vie et attaque. Elles ne sont pas utilisées pour des combats dans le périmètre actuel. | `Stats` |
| Points de vie (PV) | Statistique de résistance d’une carte. Valeur entière strictement positive. | `hp` |
| Attaque | Statistique de puissance d’une carte. Valeur entière positive ou nulle. | `attack` |
| Rareté | Classification d’une carte : commune, rare, épique ou légendaire. Elle n’intervient pas dans un mécanisme d’obtention dans le périmètre actuel. | `Rarity` (`COMMON`, `RARE`, `EPIC`, `LEGENDARY`) |
| Doublon | Exemplaire supplémentaire d'une carte dont le collectionneur possède déjà un exemplaire. Parmi les exemplaires d'une même carte, le plus ancien est l'original, les autres sont des doublons. | `duplicate` |
| Carte manquante | Carte du catalogue dont le collectionneur ne possède aucun exemplaire. | `missing_cards` |
| Progression | Proportion de cartes distinctes possédées par rapport au nombre total de cartes du catalogue, comprise entre 0 et 1. Les doublons ne sont pas comptabilisés. Elle vaut 0 si le catalogue est vide. | `progress` |

## Règles de validité d’une carte

- Le numéro est supérieur ou égal à 1.
- Le nom n’est pas vide.
- Une carte enseignant possède une matière.
- Les PV sont strictement positifs et l’attaque est positive ou nulle.

## Actions principales

| Action | Description |
|---|---|
| Consulter le catalogue | Afficher les cartes existantes dans l’application. |
| Filtrer les cartes | Restreindre l’affichage aux cartes d’une catégorie. |
| Consulter une fiche | Afficher les informations d’une carte du catalogue. |
| Consulter sa collection | Afficher les exemplaires possédés. |
| Identifier ses doublons | Repérer les exemplaires supplémentaires des cartes déjà possédées. |
| Consulter ses cartes manquantes | Identifier les cartes du catalogue dont aucun exemplaire n’est possédé. |
| Suivre sa progression | Consulter la proportion de cartes distinctes possédées. |
| Créer une carte | Ajouter une nouvelle carte au catalogue, en tant qu’administrateur. |
| Modifier une carte | Mettre à jour les informations d’une carte du catalogue, en tant qu’administrateur. |
| Attribuer une carte | Ajouter un exemplaire à la collection d'un collectionneur, en tant qu'administrateur. Action transitoire, remplacée par l'ouverture des boosters. |