"""Rotas da entidade ``nit``.

Endpoints:
- GET /api/v1/nits
- GET /api/v1/nits/{id}
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Query

from app.api.dependencies import get_nit_service
from app.schemas.common import PageResponse, PaginationParams
from app.schemas.nit import NitFilter, NitRead

router = APIRouter(prefix="/nits", tags=["nits"])


@router.get("", response_model=PageResponse, summary="Lista NITs")
def listar_nits(
    service=Depends(get_nit_service),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    q: str | None = Query(default=None, description="Busca textual no nome."),
    id_instituicao: int | None = Query(default=None),
    sigla: str | None = Query(default=None),
    situacao: str | None = Query(default=None),
) -> PageResponse:
    """Lista NITs com paginação e filtros."""

    pagination = PaginationParams(page=page, page_size=page_size)
    filtros = NitFilter(
        q=q, id_instituicao=id_instituicao, sigla=sigla, situacao=situacao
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


@router.get("/{id}", response_model=NitRead, summary="Obtém NIT por ID")
def obter_nit(
    id: int,
    service=Depends(get_nit_service),
) -> NitRead | None:
    """Obtém um NIT pelo identificador interno, incluindo a instituição relacionada."""

    registro = service.get(id)
    if registro is None:
        raise HTTPException(status_code=404, detail="NIT não encontrado")
    return registro
