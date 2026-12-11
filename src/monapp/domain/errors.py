class InvalidCardError(ValueError):
    """Une règle métier sur la carte est violée."""


class CardNotFoundError(Exception):
    """Aucune carte du catalogue ne porte ce numéro."""


class CardAlreadyExistsError(Exception):
    """La carte existe déjà dans le catalogue."""


class InvalidUserError(ValueError):
    """Une règle métier sur l'utilisateur est violée."""


class UserAlreadyExistsError(Exception):
    """Ce nom d'utilisateur est déjà pris."""


class InvalidCredentialsError(Exception):
    """Le nom d'utilisateur ou le mot de passe est incorrect."""


class InvalidTokenError(Exception):
    """Le jeton d'accès est absent, invalide ou expiré."""


class PermissionDeniedError(Exception):
    """L'utilisateur est identifié mais n'a pas les droits nécessaires."""


class UserNotFoundError(Exception):
    """Aucun utilisateur ne porte cet identifiant."""


class InvalidCatalogFileError(Exception):
    """Le fichier catalogue est illisible ou contient une carte invalide."""


class InvalidAmountError(ValueError):
    pass


class NoDailyRewardError(Exception):
    pass


class NoFreeBoosterError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


class UnknownBoosterTypeError(Exception):
    pass
