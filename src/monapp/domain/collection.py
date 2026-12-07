from src.monapp.domain.card import Card
from src.monapp.domain.card_instance import CardInstance

"""Collection's regles metiers"""


def find_duplicates(instances: list[CardInstance]) -> list[CardInstance]:
    seen: set[int] = set()
    duplicates: list[CardInstance] = []
    for instance in sorted(instances, key=lambda i: (i.obtained_at, i.id)):
        if instance.card_number in seen:
            duplicates.append(instance)
        seen.add(instance.card_number)
    return duplicates


def find_missing(catalog: list[Card], instances: list[CardInstance]) -> list[Card]:
    owned = {instance.card_number for instance in instances}
    return [card for card in catalog if card.number not in owned]


def compute_progress(catalog: list[Card], instances: list[CardInstance]) -> float:
    if not catalog:
        return 0.0
    owned = {instance.card_number for instance in instances}
    catalog_numbers = {card.number for card in catalog}
    return len(owned & catalog_numbers) / len(catalog_numbers)
