"""Rotas da entidade ``municipio``.

Endpoints:
- GET /api/v1/municipios
- GET /api/v1/municipios/{id}
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query

from app.api.dependencies import get_municipio_service
from app.schemas.common import PageResponse, PaginationParams
from app.schemas.municipio import MunicipioFilter, MunicipioRead

router = APIRouter(prefix="/municipios", tags=["municipios"])


@router.get("", response_model=PageResponse, summary="Lista municípios")
def listar_municipios(
    service=Depends(get_municipio_service),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    q: str | None = Query(default=None, description="Busca textual no nome."),
    codigo_ibge: str | None = Query(default=None),
    id_territorio_identidade: int | None = Query(default=None),
) -> PageResponse:
    """Lista municípios com paginação e filtros."""

    pagination = PaginationParams(page=page, page_size=page_size)
    filtros = MunicipioFilter(
        q=q,
        codigo_ibge=codigo_ibge,
        id_territorio_identidade=id_territorio_identidade,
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


@router.get("/{id}", response_model=MunicipioRead, summary="Obtém município por ID")
def obter_municipio(
    id: int,
    service=Depends(get_municipio_service),
) -> MunicipioRead | None:
    """Obtém um município pelo identificador interno, incluindo seu território."""

    registro = service.get(id)
    if registro is None:
        raise HTTPException(status_code=404, detail="Município não encontrado")
    return registro
