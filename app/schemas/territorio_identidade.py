"""Schemas da entidade ``territorio_identidade``.

Conforme ``docs/data-model.md`` §4.5.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import BaseFilter


class TerritorioIdentidadeBase(BaseModel):
    """Campos comuns de território de identidade."""

    nome: str = Field(..., max_length=150, description="Nome do território.")
    codigo: str | None = Field(
        default=None, max_length=30, description="Código de referência do território."
    )


class TerritorioIdentidadeCreate(TerritorioIdentidadeBase):
    """Payload para criação de território."""


class TerritorioIdentidadeUpdate(BaseModel):
    """Payload para atualização parcial de território."""

    nome: str | None = Field(default=None, max_length=150)
    codigo: str | None = Field(default=None, max_length=30)


class TerritorioIdentidadeRead(TerritorioIdentidadeBase):
    """Resposta de leitura de território."""

    id: int

    model_config = ConfigDict(from_attributes=True)


class TerritorioIdentidadeFilter(BaseFilter):
    """Filtros para listagem de territórios."""

    codigo: str | None = None
