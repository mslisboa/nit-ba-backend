"""Service da entidade ``territorio_identidade``.

Conforme ``docs/data-model.md`` §4.5.
"""

from __future__ import annotations

from app.repositories import TerritorioIdentidadeRepository
from app.schemas.common import PaginationParams
from app.schemas.territorio_identidade import (
    TerritorioIdentidadeFilter,
    TerritorioIdentidadeRead,
)


class TerritorioIdentidadeService:
    """Regras de negócio para territórios de identidade."""

    def __init__(self, repository: TerritorioIdentidadeRepository) -> None:
        self.repository = repository

    def get(self, id: int) -> TerritorioIdentidadeRead | None:
        """Busca um território por ID, incluindo seus municípios."""

        instancia = self.repository.get(id)
        if instancia is None:
            return None
        return TerritorioIdentidadeRead.model_validate(instancia)

    def get_by_codigo(self, codigo: str) -> TerritorioIdentidadeRead | None:
        """Busca um território pelo código de referência."""

        instancia = self.repository.get_by_codigo(codigo)
        if instancia is None:
            return None
        return TerritorioIdentidadeRead.model_validate(instancia)

    def list(
        self,
        *,
        pagination: PaginationParams | None = None,
        filtros: TerritorioIdentidadeFilter | None = None,
    ) -> tuple[list[TerritorioIdentidadeRead], int]:
        """Lista territórios com paginação e filtros."""

        offset = pagination.offset if pagination else 0
        limit = pagination.limit if pagination else 20
        registros = self.repository.list(
            offset=offset, limit=limit, order_by="nome", filtros=filtros
        )
        total = self.repository.count(filtros=filtros)
        return (
            [TerritorioIdentidadeRead.model_validate(r) for r in registros],
            total,
        )
