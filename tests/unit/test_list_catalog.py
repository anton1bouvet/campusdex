from src.monapp.application.list_catalog import ListCatalog
from src.monapp.domain.card import Category


def test_list_catalog_returns_all_cards(repository, make_card):
    repository.add(make_card(number=1))
    repository.add(make_card(number=2))
    assert len(ListCatalog(repository).execute()) == 2


def test_list_catalog_filters_by_category(repository, make_card):
    repository.add(make_card(number=1))
    repository.add(make_card(number=2, category=Category.PLACE, subject=None))
    places = ListCatalog(repository).execute(Category.PLACE)
    assert [card.number for card in places] == [2]
