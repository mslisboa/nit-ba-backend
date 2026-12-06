"""Rotas da entidade ``pesquisador``.

Endpoints:
- GET /api/v1/pesquisadores
- GET /api/v1/pesquisadores/{id}
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query

from app.api.dependencies import get_pesquisador_service
from app.schemas.common import PageResponse, PaginationParams
from app.schemas.pesquisador import PesquisadorFilter, PesquisadorRead

router = APIRouter(prefix="/pesquisadores", tags=["pesquisadores"])


@router.get("", response_model=PageResponse, summary="Lista pesquisadores")
def listar_pesquisadores(
    service=Depends(get_pesquisador_service),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    q: str | None = Query(default=None, description="Busca textual no nome."),
    id_simcc: str | None = Query(default=None),
    id_lattes: str | None = Query(default=None),
    orcid: str | None = Query(default=None),
) -> PageResponse:
    """Lista pesquisadores com paginação e filtros."""

    pagination = PaginationParams(page=page, page_size=page_size)
    filtros = PesquisadorFilter(
        q=q, id_simcc=id_simcc, id_lattes=id_lattes, orcid=orcid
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


@router.get("/{id}", response_model=PesquisadorRead, summary="Obtém pesquisador por ID")
def obter_pesquisador(
    id: int,
    service=Depends(get_pesquisador_service),
) -> PesquisadorRead | None:
    """Obtém um pesquisador pelo identificador interno, incluindo seus vínculos."""

    registro = service.get(id)
    if registro is None:
        raise HTTPException(status_code=404, detail="Pesquisador não encontrado")
    return registro
