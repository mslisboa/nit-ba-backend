"""Rotas da entidade ``propriedade_intelectual``.

Endpoints:
- GET /api/v1/propriedades-intelectuais
- GET /api/v1/propriedades-intelectuais/{id}
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query

from app.api.dependencies import get_propriedade_intelectual_service
from app.schemas.common import PageResponse, PaginationParams
from app.schemas.propriedade_intelectual import (
    PropriedadeIntelectualFilter,
    PropriedadeIntelectualRead,
)

router = APIRouter(prefix="/propriedades-intelectuais", tags=["propriedades-intelectuais"])


@router.get("", response_model=PageResponse, summary="Lista propriedades intelectuais")
def listar_propriedades_intelectuais(
    service=Depends(get_propriedade_intelectual_service),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    q: str | None = Query(default=None, description="Busca textual no título."),
    tipo_pi: str | None = Query(default=None),
    numero_processo: str | None = Query(default=None),
    situacao: str | None = Query(default=None),
) -> PageResponse:
    """Lista propriedades intelectuais com paginação e filtros."""

    pagination = PaginationParams(page=page, page_size=page_size)
    filtros = PropriedadeIntelectualFilter(
        q=q,
        tipo_pi=tipo_pi,
        numero_processo=numero_processo,
        situacao=situacao,
    )
    registros, total = service.list(pagination=pagination, filtros=filtros)
    total_pages = (total + pagination.page_size - 1) // pagination.page_size
    return PageResponse(
        data=registros,
        pagination={
            "page": pagination.page,
            "page_size": pagination.page_size,
            "total": total,
            "total_pages": total_pages,
        },
    )


@router.get("/{id}", response_model=PropriedadeIntelectualRead, summary="Obtém PI por ID")
def obter_propriedade_intelectual(
    id: int,
    service=Depends(get_propriedade_intelectual_service),
) -> PropriedadeIntelectualRead | None:
    """Obtém uma propriedade intelectual pelo identificador interno."""

    registro = service.get(id)
    if registro is None:
        raise HTTPException(status_code=404, detail="Propriedade intelectual não encontrada")
    return registro
