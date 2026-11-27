class InvalidCardError(ValueError):
    """Une règle métier sur la carte est violée."""


class CardNotFoundError(Exception):
    """Aucune carte du catalogue ne porte ce numéro."""


class CardAlreadyExistsError(Exception):
    """La carte existe déja dans le catalogue."""
