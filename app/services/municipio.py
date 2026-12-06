"""Service da entidade ``municipio``.

Conforme ``docs/data-model.md`` §4.6.
"""

from __future__ import annotations

from app.repositories import MunicipioRepository
from app.schemas.common import PaginationParams
from app.schemas.municipio import MunicipioFilter, MunicipioRead


class MunicipioService:
    """Regras de negócio para municípios."""

    def __init__(self, repository: MunicipioRepository) -> None:
        self.repository = repository

    def get(self, id: int) -> MunicipioRead | None:
        """Busca um município por ID, incluindo seu território."""

        instancia = self.repository.get(id)
        if instancia is None:
            return None
        return MunicipioRead.model_validate(instancia)

    def get_by_codigo_ibge(self, codigo_ibge: str) -> MunicipioRead | None:
        """Busca um município pelo código IBGE."""

        instancia = self.repository.get_by_codigo_ibge(codigo_ibge)
        if instancia is None:
            return None
        return MunicipioRead.model_validate(instancia)

    def list(
        self,
        *,
        pagination: PaginationParams | None = None,
        filtros: MunicipioFilter | None = None,
    ) -> tuple[list[MunicipioRead], int]:
        """Lista municípios com paginação e filtros."""

        offset = pagination.offset if pagination else 0
        limit = pagination.limit if pagination else 20
        registros = self.repository.list(
            offset=offset, limit=limit, order_by="nome", filtros=filtros
        )
        total = self.repository.count(filtros=filtros)
        return (
            [MunicipioRead.model_validate(r) for r in registros],
            total,
        )
