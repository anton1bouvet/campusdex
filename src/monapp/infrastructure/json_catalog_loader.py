"""Lecture d'un fichier catalogue JSON."""

import json
from collections.abc import Mapping
from pathlib import Path
from typing import cast

from src.monapp.domain.card import Card, Category, Effect, Rarity, Stats, Subject
from src.monapp.domain.errors import InvalidCatalogFileError

JsonObject = Mapping[str, object]


def load_cards(path: Path) -> list[Card]:

    try:
        document = json.loads(path.read_text(encoding="utf-8"))
        items = document["cards"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise InvalidCatalogFileError(f"Catalogue illisible : {path}") from error
    return [_to_card(item) for item in items]


def _to_card(item: JsonObject) -> Card:
    try:
        return Card(
            number=cast(int, item["number"]),
            name=cast(str, item["name"]),
            description=cast(str, item["description"]),
            category=Category(item["category"]),
            rarity=Rarity(item["rarity"]),
            subject=_to_subject(item.get("subject")),
            stats=_to_stats(item.get("stats")),
            effect=cast(Effect | None, item.get("effect")),
        )
    except (KeyError, TypeError, ValueError) as error:
        raise InvalidCatalogFileError(f"Carte {item.get('number')} invalide : {error}") from error


def _to_subject(raw: object) -> Subject | None:
    return Subject(raw) if raw else None


def _to_stats(raw: object) -> Stats | None:
    if not raw:
        return None
    values = cast(Mapping[str, int], raw)
    return Stats(hp=values["hp"], attack=values["attack"])
