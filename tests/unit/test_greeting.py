"""Exemple minimal de test unitaire.

A SUPPRIMER en même temps que src/monapp/domain/greeting.py.
"""

from src.monapp.domain.greeting import greet


def test_greet_builds_the_message_from_the_name():
    assert greet("Jessica") == "Bonjour Jessica"
