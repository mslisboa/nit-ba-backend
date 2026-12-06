"""Conexão com o PostgreSQL e base declarativa do ORM.

O engine e a fábrica de sessões são criados sob demanda: a aplicação
(por exemplo, o endpoint ``/health``) continua funcionando mesmo sem
``DATABASE_URL`` configurada, e apenas operações que dependem do banco
falham com uma mensagem clara.

O schema canônico é de responsabilidade deste repositório (ver
``docs/data-model.md``), aplicado por migrações versionadas do Alembic.
"""

from __future__ import annotations

from collections.abc import Iterator
from functools import lru_cache

from sqlalchemy import MetaData, create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

# Nomes determinísticos de constraints e índices: necessários para que
# o autogenerate do Alembic reconheça e nomeie os objetos sem ruído.
NAMING_CONVENTION = {
    "ix": "ix_%(table_name)s_%(column_0_name)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s",
}


class Base(DeclarativeBase):
    """Base declarativa de todos os models."""

    metadata = MetaData(naming_convention=NAMING_CONVENTION)


@lru_cache(maxsize=1)
def get_engine() -> Engine:
    """Retorna o engine SQLAlchemy (criado uma única vez por processo)."""

    if not settings.database_url:
        raise RuntimeError(
            "DATABASE_URL não configurada. Defina a variável de ambiente "
            "com a conexão do PostgreSQL (ver .env.example)."
        )
    return create_engine(settings.database_url, pool_pre_ping=True)


@lru_cache(maxsize=1)
def get_session_factory() -> sessionmaker[Session]:
    """Retorna a fábrica de sessões vinculada ao engine."""

    return sessionmaker(
        bind=get_engine(),
        autoflush=False,
        expire_on_commit=False,
    )


def get_db() -> Iterator[Session]:
    """Dependência do FastAPI que fornece uma sessão por requisição."""

    with get_session_factory()() as session:
        yield session
