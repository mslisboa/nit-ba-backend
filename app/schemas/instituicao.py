"""Schemas da entidade ``instituicao``.

Conforme ``docs/data-model.md`` §4.1.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import BaseFilter


class InstituicaoBase(BaseModel):
    """Campos comuns de instituição."""

    nome: str = Field(..., max_length=250, description="Nome oficial da instituição.")
    sigla: str | None = Field(default=None, max_length=50, description="Sigla.")
    tipo: str | None = Field(
        default=None, max_length=80, description="Tipo (universidade, instituto etc.)."
    )
    natureza: str | None = Field(
        default=None, max_length=40, description="Natureza (pública, privada)."
    )
    site: str | None = Field(default=None, description="Site institucional.")


class InstituicaoCreate(InstituicaoBase):
    """Payload para criação de instituição."""


class InstituicaoUpdate(BaseModel):
    """Payload para atualização parcial de instituição."""

    nome: str | None = Field(default=None, max_length=250)
    sigla: str | None = Field(default=None, max_length=50)
    tipo: str | None = Field(default=None, max_length=80)
    natureza: str | None = Field(default=None, max_length=40)
    site: str | None = Field(default=None)


class InstituicaoRead(InstituicaoBase):
    """Resposta de leitura de instituição."""

    id: int

    model_config = ConfigDict(from_attributes=True)


class InstituicaoFilter(BaseFilter):
    """Filtros para listagem de instituições."""

    tipo: str | None = None
    natureza: str | None = None
    sigla: str | None = None
