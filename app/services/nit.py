"""Service da entidade ``nit``.

Conforme ``docs/data-model.md`` §4.2.

A regra fundamental NIT–Instituição (1:0..1) é respeitada: cada NIT
pertence a exatamente uma instituição e cada instituição pode ter no
máximo um NIT.
"""

from __future__ import annotations

from app.repositories import NitRepository
from app.schemas.common import PaginationParams
from app.schemas.nit import NitFilter, NitRead


class NitService:
    """Regras de negócio para NITs."""

    def __init__(self, repository: NitRepository) -> None:
        self.repository = repository

    def get(self, id: int) -> NitRead | None:
        """Busca um NIT por ID, incluindo a instituição relacionada."""

        instancia = self.repository.get(id)
        if instancia is None:
            return None
        return NitRead.model_validate(instancia)

    def get_by_instituicao(self, id_instituicao: int) -> NitRead | None:
        """Busca o NIT de uma instituição específica (relação 1:0..1)."""

        instancia = self.repository.get_by_instituicao(id_instituicao)
        if instancia is None:
            return None
        return NitRead.model_validate(instancia)

    def list(
        self,
        *,
        pagination: PaginationParams | None = None,
        filtros: NitFilter | None = None,
    ) -> tuple[list[NitRead], int]:
        """Lista NITs com paginação e filtros."""

        offset = pagination.offset if pagination else 0
        limit = pagination.limit if pagination else 20
        registros = self.repository.list(
            offset=offset, limit=limit, order_by="nome", filtros=filtros
        )
        total = self.repository.count(filtros=filtros)
        return (
            [NitRead.model_validate(r) for r in registros],
            total,
        )
