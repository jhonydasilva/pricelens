import pytest
from app.core.config import Settings, get_settings
from pydantic import ValidationError


@pytest.fixture
def settings(monkeypatch: pytest.MonkeyPatch) -> Settings:
    monkeypatch.setenv("POSTGRES_HOST", "127.0.0.1")
    monkeypatch.setenv("POSTGRES_DB", "pricelens_test")
    monkeypatch.setenv("POSTGRES_USER", "test_user")
    monkeypatch.setenv("POSTGRES_PASSWORD", "test@password")
    monkeypatch.setenv("POSTGRES_PORT", "5433")
    monkeypatch.setenv("REDIS_HOST", "127.0.0.1")
    monkeypatch.setenv("REDIS_PORT", "6380")
    monkeypatch.setenv("REDIS_DB", "0")

    return Settings(_env_file=None)


def test_database_url(settings: Settings) -> None:
    url = settings.database_url

    assert url.drivername == "postgresql+asyncpg"
    assert url.username == "test_user"
    assert url.password == "test@password"
    assert url.host == "127.0.0.1"
    assert url.port == 5433
    assert url.database == "pricelens_test"


def test_redis_url(settings: Settings) -> None:
    assert settings.redis_url == "redis://127.0.0.1:6380/0"


def test_password_is_masked(settings: Settings) -> None:
    assert "test@password" not in str(settings.postgres_password)
    assert "test@password" not in str(settings.database_url)


def test_invalid_postgres_port(
    settings: Settings,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("POSTGRES_PORT", "70000")

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_invalid_redis_port(
    settings: Settings,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("REDIS_PORT", "0")

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_settings_cache(settings: Settings) -> None:
    get_settings.cache_clear()

    try:
        assert get_settings() is get_settings()
    finally:
        get_settings.cache_clear()
