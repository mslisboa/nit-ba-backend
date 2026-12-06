"""Schemas da entidade ``nit``.

Conforme ``docs/data-model.md`` §4.2.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import BaseFilter


class NitBase(BaseModel):
    """Campos comuns de NIT."""

    id_instituicao: int = Field(..., description="Instituição relacionada (FK).")
    nome: str = Field(..., max_length=250, description="Nome oficial do NIT.")
    sigla: str | None = Field(default=None, max_length=50, description="Sigla.")
    site: str | None = Field(default=None, description="Site institucional.")
    email: str | None = Field(default=None, description="Contato institucional público.")
    situacao: str | None = Field(default=None, max_length=40, description="Situação do NIT.")


class NitCreate(NitBase):
    """Payload para criação de NIT."""


class NitUpdate(BaseModel):
    """Payload para atualização parcial de NIT."""

    id_instituicao: int | None = None
    nome: str | None = Field(default=None, max_length=250)
    sigla: str | None = Field(default=None, max_length=50)
    site: str | None = None
    email: str | None = None
    situacao: str | None = Field(default=None, max_length=40)


class NitRead(NitBase):
    """Resposta de leitura de NIT."""

    id: int

    model_config = ConfigDict(from_attributes=True)


class NitFilter(BaseFilter):
    """Filtros para listagem de NITs."""

    id_instituicao: int | None = None
    sigla: str | None = None
    situacao: str | None = None
