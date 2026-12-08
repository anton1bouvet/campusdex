from datetime import timedelta

import pytest
from fastapi.testclient import TestClient

from main import app
from src.monapp.config import (
    ConfigurationError,
    Settings,
    create_initial_admin,
    get_container,
    load_settings,
)

SECRET = "x" * 32


def test_load_settings_reads_secret_and_lifetime():
    env = {"JWT_SECRET": SECRET, "JWT_LIFETIME_MINUTES": "30"}
    settings = load_settings(env)
    assert settings.jwt_secret == SECRET
    assert settings.token_lifetime == timedelta(minutes=30)


def test_load_settings_defaults_the_lifetime_to_one_hour():
    assert load_settings({"JWT_SECRET": SECRET}).token_lifetime == timedelta(hours=1)


def test_load_settings_fails_without_secret():
    with pytest.raises(ConfigurationError):
        load_settings({})


def test_load_settings_fails_when_secret_is_too_short():
    with pytest.raises(ConfigurationError):
        load_settings({"JWT_SECRET": "court"})


@pytest.mark.parametrize("lifetime", ["abc", "0", "-5"])
def test_load_settings_fails_when_lifetime_is_not_a_positive_integer(lifetime):
    with pytest.raises(ConfigurationError):
        load_settings({"JWT_SECRET": SECRET, "JWT_LIFETIME_MINUTES": lifetime})


def test_load_settings_fails_when_only_one_admin_variable_is_set():
    with pytest.raises(ConfigurationError):
        load_settings({"JWT_SECRET": SECRET, "ADMIN_USERNAME": "chef"})


def test_load_settings_accepts_no_admin():
    assert load_settings({"JWT_SECRET": SECRET}).admin_username is None


def test_initial_admin_is_created_from_settings(register, user_repository):
    settings = Settings(SECRET, timedelta(hours=1), "chef", "motdepasse1")
    create_initial_admin(register, settings)
    assert user_repository.find_by_username("chef").is_admin


def test_no_admin_is_created_without_credentials(register, user_repository):
    create_initial_admin(register, Settings(SECRET, timedelta(hours=1)))
    assert user_repository.find_by_username("chef") is None


def test_application_refuses_to_start_without_secret(monkeypatch):
    monkeypatch.delenv("JWT_SECRET", raising=False)
    get_container.cache_clear()
    with pytest.raises(ConfigurationError), TestClient(app):
        pass
