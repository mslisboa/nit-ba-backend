"""Rotas de indicadores.

Endpoints:
- GET /api/v1/indicadores/resumo
- GET /api/v1/indicadores/territoriais
- GET /api/v1/indicadores/propriedade-intelectual
"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.dependencies import get_indicadores_service

router = APIRouter(prefix="/indicadores", tags=["indicadores"])


@router.get("/resumo", summary="Indicadores gerais do módulo")
def indicadores_resumo(service=Depends(get_indicadores_service)):
    """Retorna totais das principais entidades do modelo canônico."""

    return service.resumo()


@router.get("/territoriais", summary="Distribuição territorial de municípios")
def indicadores_territoriais(service=Depends(get_indicadores_service)):
    """Retorna a quantidade de municípios por Território de Identidade."""

    return service.indicadores_territoriais()


@router.get("/propriedade-intelectual", summary="Indicadores de propriedade intelectual")
def indicadores_propriedade_intelectual(service=Depends(get_indicadores_service)):
    """Retorna totais de PI por modalidade e associações NIT–PI pendentes."""

    return service.indicadores_propriedade_intelectual()
