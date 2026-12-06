"""Schemas da entidade ``pesquisador``.

Conforme ``docs/data-model.md`` §4.3.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import BaseFilter


class PesquisadorBase(BaseModel):
    """Campos comuns de pesquisador."""

    nome: str = Field(..., max_length=250, description="Nome completo.")
    id_simcc: str | None = Field(
        default=None,
        max_length=100,
        description="Identificador na fonte SIMCC.",
    )
    id_lattes: str | None = Field(default=None, max_length=50, description="Identificador Lattes.")
    orcid: str | None = Field(default=None, max_length=30, description="Identificador ORCID.")


class PesquisadorCreate(PesquisadorBase):
    """Payload para criação de pesquisador."""


class PesquisadorUpdate(BaseModel):
    """Payload para atualização parcial de pesquisador."""

    nome: str | None = Field(default=None, max_length=250)
    id_simcc: str | None = Field(default=None, max_length=100)
    id_lattes: str | None = Field(default=None, max_length=50)
    orcid: str | None = Field(default=None, max_length=30)


class PesquisadorRead(PesquisadorBase):
    """Resposta de leitura de pesquisador."""

    id: int

    model_config = ConfigDict(from_attributes=True)


class PesquisadorFilter(BaseFilter):
    """Filtros para listagem de pesquisadores."""

    id_simcc: str | None = None
    id_lattes: str | None = None
    orcid: str | None = None
