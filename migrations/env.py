"""Configuração do Alembic para o backend NIT-BA.

O schema canônico é de responsabilidade deste repositório
(ver ``docs/data-model.md``, seção Migrações). Todas as alterações
estruturais devem ser versionadas em ``migrations/versions``.

A URL de conexão é lida da variável de ambiente ``DATABASE_URL``
(fornecida pela orquestração nit-ba-infra ou pelo ambiente local),
permitindo o uso tanto no ``alembic upgrade`` quanto no autogenerate.
"""

from __future__ import annotations

import os
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

# Importa o metadata dos models para o autogenerate reconhecer
# tabelas, colunas, constraints e índices definidos em app/models.
from app.models import Base  # noqa: E402

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata

# Obtém a URL do banco do ambiente, preferindo a variável DATABASE_URL.
# Se não estiver definida, tenta o sqlalchemy.url do .ini (offline).
database_url = os.getenv("DATABASE_URL") or config.get_main_option("sqlalchemy.url")


def run_migrations_offline() -> None:
    """Executa migrações em modo 'offline'.

    Configura o contexto apenas com a URL, sem criar Engine.
    Útil para geração de SQL sem conexão ativa ao banco.
    """
    url = database_url
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Executa migrações em modo 'online'.

    Cria o Engine e associa uma conexão com o contexto.
    """
    configuration = config.get_section(config.config_ini_section, {})
    configuration["sqlalchemy.url"] = database_url
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
