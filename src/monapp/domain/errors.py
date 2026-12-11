class InvalidCardError(ValueError):
    pass


class CardNotFoundError(Exception):
    pass


class CardAlreadyExistsError(Exception):
    pass


class InvalidUserError(ValueError):
    pass


class UserAlreadyExistsError(Exception):
    pass


class InvalidCredentialsError(Exception):
    pass


class InvalidTokenError(Exception):
    pass


class PermissionDeniedError(Exception):
    pass


class UserNotFoundError(Exception):
    pass


class InvalidCatalogFileError(Exception):
    pass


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
