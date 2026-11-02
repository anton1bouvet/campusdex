"""Fixtures partagées par toute la suite de tests."""

import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client() -> TestClient:
    """Client de test HTTP.

    A partir du cours n°3, c'est aussi ici que vous brancherez `app.dependency_overrides`
    pour injecter vos fakes et tester l'API sans base de données.
    """
    return TestClient(app)
