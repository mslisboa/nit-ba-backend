"""Schemas da entidade ``propriedade_intelectual``.

Conforme ``docs/data-model.md`` §4.4.
"""

from __future__ import annotations

from datetime import date

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.common import BaseFilter


class PropriedadeIntelectualBase(BaseModel):
    """Campos comuns de propriedade intelectual."""

    identificador_badepi: str = Field(
        ..., max_length=100, description="Identificador original da BADEPI."
    )
    titulo: str | None = Field(default=None, description="Título do registro.")
    tipo_pi: str = Field(
        ..., max_length=60, description="Modalidade da PI (ex.: patente de invenção)."
    )
    numero_processo: str | None = Field(
        default=None, max_length=80, description="Número do processo ou registro."
    )
    data_deposito: date | None = Field(default=None, description="Data do depósito.")
    data_publicacao: date | None = Field(default=None, description="Data de publicação.")
    situacao: str | None = Field(default=None, max_length=100, description="Situação do registro.")
    data_atualizacao_fonte: date | None = Field(
        default=None, description="Data de atualização na fonte."
    )


class PropriedadeIntelectualCreate(PropriedadeIntelectualBase):
    """Payload para criação de propriedade intelectual."""


class PropriedadeIntelectualUpdate(BaseModel):
    """Payload para atualização parcial de propriedade intelectual."""

    identificador_badepi: str | None = Field(default=None, max_length=100)
    titulo: str | None = None
    tipo_pi: str | None = Field(default=None, max_length=60)
    numero_processo: str | None = Field(default=None, max_length=80)
    data_deposito: date | None = None
    data_publicacao: date | None = None
    situacao: str | None = Field(default=None, max_length=100)
    data_atualizacao_fonte: date | None = None


class PropriedadeIntelectualRead(PropriedadeIntelectualBase):
    """Resposta de leitura de propriedade intelectual."""

    id: int

    model_config = ConfigDict(from_attributes=True)


class PropriedadeIntelectualFilter(BaseFilter):
    """Filtros para listagem de propriedades intelectuais."""

    tipo_pi: str | None = None
    numero_processo: str | None = None
    situacao: str | None = None
