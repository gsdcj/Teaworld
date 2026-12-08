import os
from dataclasses import dataclass
from functools import lru_cache

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass


def _get_bool(name: str, default: bool) -> bool:
    val = os.getenv(name)
    if val is None:
        return default
    return val.strip().lower() in {"1", "true", "yes", "on"}


def _get_int(name: str, default: int) -> int:
    val = os.getenv(name)
    return int(val) if val is not None else default


def _get_float(name: str, default: float) -> float:
    val = os.getenv(name)
    return float(val) if val is not None else default


@dataclass(frozen=True)
class Settings:
    APP_NAME: str = os.getenv("APP_NAME", "Multi-Branch Food Delivery API")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = _get_bool("DEBUG", False)
    API_PREFIX: str = os.getenv("API_PREFIX", "/api/v1")

    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./delivery.db")
    DB_ECHO: bool = _get_bool("DB_ECHO", False)

    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-me-in-production")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = _get_int("ACCESS_TOKEN_EXPIRE_MINUTES", 60 * 24)

    MAX_DELIVERY_RADIUS_KM: float = _get_float("MAX_DELIVERY_RADIUS_KM", 15.0)


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()

