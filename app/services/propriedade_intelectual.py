"""Service da entidade ``propriedade_intelectual``.

Conforme ``docs/data-model.md`` §4.4.

O NIT não está armazenado diretamente na PI; a relação é representada
por ``nit_propriedade_intelectual``. Este service expõe a PI junto com
seus participantes e as associações candidatas a NIT.
"""

from __future__ import annotations

from app.repositories import PropriedadeIntelectualRepository
from app.schemas.common import PaginationParams
from app.schemas.propriedade_intelectual import (
    PropriedadeIntelectualFilter,
    PropriedadeIntelectualRead,
)


class PropriedadeIntelectualService:
    """Regras de negócio para propriedade intelectual."""

    def __init__(self, repository: PropriedadeIntelectualRepository) -> None:
        self.repository = repository

    def get(self, id: int) -> PropriedadeIntelectualRead | None:
        """Busca uma PI por ID, incluindo participantes e instituições."""

        instancia = self.repository.get(id)
        if instancia is None:
            return None
        return PropriedadeIntelectualRead.model_validate(instancia)

    def get_by_identificador_badepi(
        self, identificador_badepi: str
    ) -> PropriedadeIntelectualRead | None:
        """Busca uma PI pelo identificador original da BADEPI."""

        instancia = self.repository.get_by_identificador_badepi(identificador_badepi)
        if instancia is None:
            return None
        return PropriedadeIntelectualRead.model_validate(instancia)

    def list(
        self,
        *,
        pagination: PaginationParams | None = None,
        filtros: PropriedadeIntelectualFilter | None = None,
    ) -> tuple[list[PropriedadeIntelectualRead], int]:
        """Lista PIs com paginação e filtros."""

        offset = pagination.offset if pagination else 0
        limit = pagination.limit if pagination else 20
        registros = self.repository.list(
            offset=offset, limit=limit, order_by="titulo", filtros=filtros
        )
        total = self.repository.count(filtros=filtros)
        return (
            [PropriedadeIntelectualRead.model_validate(r) for r in registros],
            total,
        )
