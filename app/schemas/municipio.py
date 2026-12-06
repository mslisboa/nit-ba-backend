"""Schemas da entidade ``municipio``.

Conforme ``docs/data-model.md`` §4.6.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import BaseFilter


class MunicipioBase(BaseModel):
    """Campos comuns de município."""

    codigo_ibge: str = Field(
        ...,
        min_length=7,
        max_length=7,
        description="Código IBGE (7 dígitos).",
    )
    nome: str = Field(..., max_length=150, description="Nome do município.")
    id_territorio_identidade: int | None = Field(
        default=None, description="Território de Identidade (FK; nullable durante preparação)."
    )


class MunicipioCreate(MunicipioBase):
    """Payload para criação de município."""


class MunicipioUpdate(BaseModel):
    """Payload para atualização parcial de município."""

    codigo_ibge: str | None = Field(default=None, min_length=7, max_length=7)
    nome: str | None = Field(default=None, max_length=150)
    id_territorio_identidade: int | None = None


class MunicipioRead(MunicipioBase):
    """Resposta de leitura de município."""

    id: int

    model_config = ConfigDict(from_attributes=True)


class MunicipioFilter(BaseFilter):
    """Filtros para listagem de municípios."""

    codigo_ibge: str | None = None
    id_territorio_identidade: int | None = None
