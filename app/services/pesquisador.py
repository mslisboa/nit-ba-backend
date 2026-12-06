"""Service da entidade ``pesquisador``.

Conforme ``docs/data-model.md`` §4.3.
"""

from __future__ import annotations

from app.repositories import PesquisadorRepository
from app.schemas.common import PaginationParams
from app.schemas.pesquisador import PesquisadorFilter, PesquisadorRead


class PesquisadorService:
    """Regras de negócio para pesquisadores."""

    def __init__(self, repository: PesquisadorRepository) -> None:
        self.repository = repository

    def get(self, id: int) -> PesquisadorRead | None:
        """Busca um pesquisador por ID, incluindo seus vínculos institucionais."""

        instancia = self.repository.get(id)
        if instancia is None:
            return None
        return PesquisadorRead.model_validate(instancia)

    def list(
        self,
        *,
        pagination: PaginationParams | None = None,
        filtros: PesquisadorFilter | None = None,
    ) -> tuple[list[PesquisadorRead], int]:
        """Lista pesquisadores com paginação e filtros."""

        offset = pagination.offset if pagination else 0
        limit = pagination.limit if pagination else 20
        registros = self.repository.list(
            offset=offset, limit=limit, order_by="nome", filtros=filtros
        )
        total = self.repository.count(filtros=filtros)
        return (
            [PesquisadorRead.model_validate(r) for r in registros],
            total,
        )
