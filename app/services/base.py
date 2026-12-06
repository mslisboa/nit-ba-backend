"""Service base genérico.

Fornece operações comuns de negócio para todas as entidades, delegando
o acesso aos dados ao repository correspondente.
"""

from __future__ import annotations

from typing import TypeVar

from app.repositories.base import BaseRepository
from app.schemas.common import PaginationParams

ModelType = TypeVar("ModelType")
SchemaType = TypeVar("SchemaType")


class BaseService:
    """Operações genéricas de negócio para um domínio."""

    def __init__(self, repository: BaseRepository) -> None:
        self.repository = repository

    def get(self, id: int) -> ModelType | None:
        """Busca um registro pelo identificador interno."""

        return self.repository.get(id)

    def list(
        self,
        *,
        pagination: PaginationParams | None = None,
        order_by: str | None = None,
        filtros=None,
    ) -> tuple[list[ModelType], int]:
        """Lista registros com paginação e retorna o total para paginação."""

        offset = pagination.offset if pagination else 0
        limit = pagination.limit if pagination else 20
        registros = self.repository.list(
            offset=offset, limit=limit, order_by=order_by, filtros=filtros
        )
        total = self.repository.count(filtros=filtros)
        return registros, total
