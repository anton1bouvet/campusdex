class InvalidUserError(ValueError):
    """Une règle métier sur l'utilisateur est violée."""


class UserAlreadyExistsError(Exception):
    """Ce nom d'utilisateur est déjà pris."""


class InvalidCredentialsError(Exception):
    """Le nom d'utilisateur ou le mot de passe est incorrect."""


class InvalidTokenError(Exception):
    """Le jeton d'accès est absent, invalide ou expiré."""