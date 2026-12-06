"""Configurações do backend carregadas do ambiente.

Os valores são lidos de variáveis de ambiente (ver ``.env.example``).
Nenhuma credencial deve ser embutida no código; o ``DATABASE_URL`` é
fornecido pela orquestração (nit-ba-infra) ou pelo ambiente local.
"""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Conjunto de configurações da aplicação."""

    app_env: str
    port: int
    log_level: str
    database_url: str | None


def load_settings() -> Settings:
    """Lê as configurações do ambiente com valores padrão seguros."""

    return Settings(
        app_env=os.getenv("APP_ENV", "dev"),
        port=int(os.getenv("PORT", "8000")),
        log_level=os.getenv("LOG_LEVEL", "info"),
        database_url=os.getenv("DATABASE_URL") or None,
    )


settings = load_settings()
