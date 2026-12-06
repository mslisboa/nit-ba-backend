"""Rotas das associações NIT–Propriedade Intelectual.

Endpoints:
- GET /api/v1/nits/{id}/propriedades-intelectuais
- GET /api/v1/propriedades-intelectuais/{id}/nits

A consulta às associações expõe ``status_validacao``, ``metodo_identificacao``,
``metodo_validacao``, ``data_identificacao``, ``data_validacao`` e
``referencia_evidencia`` (architecture.md §7.1).
"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.dependencies import get_nit_pi_service
from app.schemas.associativos import NitPropriedadeIntelectualRead

router = APIRouter(tags=["nits-propriedades-intelectuais"])


@router.get(
    "/nits/{id}/propriedades-intelectuais",
    response_model=list[NitPropriedadeIntelectualRead],
    summary="Lista PIs candidatas de um NIT",
)
def listar_pis_de_nit(
    id: int,
    service=Depends(get_nit_pi_service),
) -> list[NitPropriedadeIntelectualRead]:
    """Lista as propriedades intelectuais candidatas associadas a um NIT."""

    return service.list_by_nit(id)


@router.get(
    "/propriedades-intelectuais/{id}/nits",
    response_model=list[NitPropriedadeIntelectualRead],
    summary="Lista NITs candidatas de uma PI",
)
def listar_nits_de_pi(
    id: int,
    service=Depends(get_nit_pi_service),
) -> list[NitPropriedadeIntelectualRead]:
    """Lista os NITs candidatas associados a uma propriedade intelectual."""

    return service.list_by_pi(id)
