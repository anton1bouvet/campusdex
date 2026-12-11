def test_save_then_find_returns_the_stock(stock_repository, make_booster_stock):
    stock = make_booster_stock(owner_id="thomas")
    stock_repository.save(stock)
    assert stock_repository.find_for_owner("thomas") == stock


def test_find_returns_none_for_an_unknown_owner(stock_repository):
    assert stock_repository.find_for_owner("fantome") is None


def test_save_twice_keeps_the_last_version(stock_repository, make_booster_stock):
    stock_repository.save(make_booster_stock(owner_id="thomas", pending=1))
    stock_repository.save(make_booster_stock(owner_id="thomas", pending=0))
    assert stock_repository.find_for_owner("thomas").pending == 0
