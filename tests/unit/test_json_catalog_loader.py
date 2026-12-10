import json
from pathlib import Path

import pytest

from src.monapp.domain.card import Category
from src.monapp.domain.errors import InvalidCatalogFileError
from src.monapp.infrastructure.json_catalog_loader import load_cards

CATALOG = Path(__file__).resolve().parents[2] / "data" / "catalog.json"

TEACHER = {
    "number": 1,
    "name": "Busson",
    "description": "Test",
    "category": "teacher",
    "subject": "sysres",
    "rarity": "rare",
    "stats": {"hp": 100, "attack": 30},
    "effect": None,
}
PLACE = {
    "number": 2,
    "name": "Amphi",
    "description": "Test",
    "category": "place",
    "subject": None,
    "rarity": "common",
    "stats": None,
    "effect": {"kind": "terrain"},
}


@pytest.fixture
def write_catalog(tmp_path):
    def _write(cards: list[dict]) -> Path:
        path = tmp_path / "catalog.json"
        path.write_text(json.dumps({"cards": cards}), encoding="utf-8")
        return path

    return _write


def test_load_cards_builds_cards_of_every_kind(write_catalog):
    cards = load_cards(write_catalog([TEACHER, PLACE]))
    assert [card.category for card in cards] == [Category.TEACHER, Category.PLACE]


def test_load_cards_fails_when_file_is_missing(tmp_path):
    with pytest.raises(InvalidCatalogFileError):
        load_cards(tmp_path / "absent.json")


def test_load_cards_fails_when_file_is_not_json(tmp_path):
    path = tmp_path / "catalog.json"
    path.write_text("pas du json", encoding="utf-8")
    with pytest.raises(InvalidCatalogFileError):
        load_cards(path)


def test_load_cards_fails_when_a_card_breaks_a_domain_rule(write_catalog):
    path = write_catalog([{**TEACHER, "stats": {"hp": 0, "attack": 30}}])
    with pytest.raises(InvalidCatalogFileError):
        load_cards(path)


def test_load_cards_fails_for_an_unknown_category(write_catalog):
    path = write_catalog([{**TEACHER, "category": "inconnue"}])
    with pytest.raises(InvalidCatalogFileError):
        load_cards(path)


def test_shipped_catalog_is_valid_and_numbered_without_gap():
    numbers = [card.number for card in load_cards(CATALOG)]
    assert numbers == list(range(1, len(numbers) + 1))


def test_shipped_catalog_contains_every_category():
    categories = {card.category for card in load_cards(CATALOG)}
    assert categories == set(Category)
