"""Rotas da entidade ``territorio_identidade``.

Endpoints:
- GET /api/v1/territorios
- GET /api/v1/territorios/{id}
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query

from app.api.dependencies import get_territorio_identidade_service
from app.schemas.common import PageResponse, PaginationParams
from app.schemas.territorio_identidade import (
    TerritorioIdentidadeFilter,
    TerritorioIdentidadeRead,
)

router = APIRouter(prefix="/territorios", tags=["territorios"])


@router.get("", response_model=PageResponse, summary="Lista territórios de identidade")
def listar_territorios(
    service=Depends(get_territorio_identidade_service),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    q: str | None = Query(default=None, description="Busca textual no nome."),
    codigo: str | None = Query(default=None),
) -> PageResponse:
    """Lista territórios de identidade com paginação e filtros."""

    pagination = PaginationParams(page=page, page_size=page_size)
    filtros = TerritorioIdentidadeFilter(q=q, codigo=codigo)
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


@router.get("/{id}", response_model=TerritorioIdentidadeRead, summary="Obtém território por ID")
def obter_territorio(
    id: int,
    service=Depends(get_territorio_identidade_service),
) -> TerritorioIdentidadeRead | None:
    """Obtém um território pelo identificador interno, incluindo seus municípios."""

    registro = service.get(id)
    if registro is None:
        raise HTTPException(status_code=404, detail="Território não encontrado")
    return registro
