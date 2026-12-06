"""Rotas da entidade ``instituicao``.

Endpoints:
- GET /api/v1/instituicoes
- GET /api/v1/instituicoes/{id}
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query

from app.api.dependencies import get_instituicao_service
from app.schemas.common import PageResponse, PaginationParams
from app.schemas.instituicao import InstituicaoFilter, InstituicaoRead

router = APIRouter(prefix="/instituicoes", tags=["instituicoes"])


@router.get("", response_model=PageResponse, summary="Lista instituições")
def listar_instituicoes(
    service=Depends(get_instituicao_service),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    q: str | None = Query(default=None, description="Busca textual no nome."),
    tipo: str | None = Query(default=None),
    natureza: str | None = Query(default=None),
    sigla: str | None = Query(default=None),
) -> PageResponse:
    """Lista instituições com paginação e filtros."""

    pagination = PaginationParams(page=page, page_size=page_size)
    filtros = InstituicaoFilter(q=q, tipo=tipo, natureza=natureza, sigla=sigla)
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


@router.get("/{id}", response_model=InstituicaoRead, summary="Obtém instituição por ID")
def obter_instituicao(
    id: int,
    service=Depends(get_instituicao_service),
) -> InstituicaoRead | None:
    """Obtém uma instituição pelo identificador interno, incluindo seu NIT quando houver."""

    registro = service.get(id)
    if registro is None:
        from fastapi import HTTPException

        raise HTTPException(status_code=404, detail="Instituição não encontrada")
    return registro
