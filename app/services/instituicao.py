"""Service da entidade ``instituicao``.

Conforme ``docs/data-model.md`` §4.1.
"""

from __future__ import annotations

from app.repositories import InstituicaoRepository
from app.schemas.common import PaginationParams
from app.schemas.instituicao import InstituicaoFilter, InstituicaoRead


class InstituicaoService:
    """Regras de negócio para instituições."""

    def __init__(self, repository: InstituicaoRepository) -> None:
        self.repository = repository

    def get(self, id: int) -> InstituicaoRead | None:
        """Busca uma instituição por ID, incluindo seu NIT quando houver."""

        instancia = self.repository.get(id)
        if instancia is None:
            return None
        return InstituicaoRead.model_validate(instancia)

    def list(
        self,
        *,
        pagination: PaginationParams | None = None,
        filtros: InstituicaoFilter | None = None,
    ) -> tuple[list[InstituicaoRead], int]:
        """Lista instituições com paginação e filtros."""

        offset = pagination.offset if pagination else 0
        limit = pagination.limit if pagination else 20
        registros = self.repository.list(
            offset=offset, limit=limit, order_by="nome", filtros=filtros
        )
        total = self.repository.count(filtros=filtros)
        return (
            [InstituicaoRead.model_validate(r) for r in registros],
            total,
        )
