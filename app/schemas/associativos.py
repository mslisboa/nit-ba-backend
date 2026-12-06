"""Schemas das entidades associativas.

Conforme ``docs/data-model.md`` §5.1 a §5.5.
"""

from __future__ import annotations

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


# ---------------------------------------------------------------------------
# pesquisador_instituicao
# ---------------------------------------------------------------------------
class PesquisadorInstituicaoBase(BaseModel):
    id_pesquisador: int = Field(..., description="Pesquisador (FK).")
    id_instituicao: int = Field(..., description="Instituição (FK).")
    tipo_vinculo: str | None = Field(default=None, max_length=80)
    data_inicio: date | None = None
    data_fim: date | None = None


class PesquisadorInstituicaoCreate(PesquisadorInstituicaoBase):
    """Payload para criação de vínculo."""


class PesquisadorInstituicaoRead(PesquisadorInstituicaoBase):
    """Resposta de leitura de vínculo pesquisador-instituição."""

    model_config = ConfigDict(from_attributes=True)


# ---------------------------------------------------------------------------
# pi_pesquisador
# ---------------------------------------------------------------------------
class PiPesquisadorBase(BaseModel):
    id_propriedade_intelectual: int = Field(..., description="Propriedade intelectual (FK).")
    id_pesquisador: int | None = Field(
        default=None,
        description="Pesquisador (FK); nulo quando o inventor não é identificado no SIMCC.",
    )
    nome_inventor: str = Field(
        ..., max_length=250, description="Nome do inventor informado pela fonte."
    )
    papel: str | None = Field(
        default=None, max_length=50, description="Papel (inventor, autor, criador etc.)."
    )
    ordem: int | None = Field(default=None, description="Ordem do participante.")


class PiPesquisadorCreate(PiPesquisadorBase):
    """Payload para criação de participação."""


class PiPesquisadorRead(PiPesquisadorBase):
    """Resposta de leitura de participação PI-pesquisador."""

    id: int

    model_config = ConfigDict(from_attributes=True)


# ---------------------------------------------------------------------------
# pi_instituicao
# ---------------------------------------------------------------------------
class PiInstituicaoBase(BaseModel):
    id_propriedade_intelectual: int = Field(..., description="Propriedade intelectual (FK).")
    id_instituicao: int = Field(..., description="Instituição (FK).")
    papel: str = Field(
        ..., max_length=50, description="Papel (titular, depositante, cotitular etc.)."
    )


class PiInstituicaoCreate(PiInstituicaoBase):
    """Payload para criação de relação PI-instituição."""


class PiInstituicaoRead(PiInstituicaoBase):
    """Resposta de leitura de relação PI-instituição."""

    model_config = ConfigDict(from_attributes=True)


# ---------------------------------------------------------------------------
# nit_propriedade_intelectual
# ---------------------------------------------------------------------------
class NitPropriedadeIntelectualBase(BaseModel):
    id_nit: int = Field(..., description="NIT (FK).")
    id_propriedade_intelectual: int = Field(..., description="Propriedade intelectual (FK).")
    status_validacao: str = Field(
        ...,
        max_length=30,
        description="PENDENTE, CONFIRMADA, NAO_CONFIRMADA ou INCONCLUSIVA.",
    )
    metodo_identificacao: str = Field(
        ...,
        max_length=40,
        description="VINCULO_PESQUISADOR, NOME_INVENTOR ou VINCULO_INSTITUICAO.",
    )
    metodo_validacao: str | None = Field(
        default=None,
        max_length=40,
        description="RELATORIO_NIT ou VALIDACAO_MANUAL.",
    )
    referencia_evidencia: str | None = Field(
        default=None, description="Referência da evidência de validação."
    )
    observacao: str | None = Field(default=None, description="Observação.")


class NitPropriedadeIntelectualCreate(BaseModel):
    """Payload para criação de associação candidata NIT-PI.

    ``status_validacao`` sempre inicia como ``PENDENTE`` (definido pelo
    service); nao e exigido no payload de entrada.
    """

    id_nit: int = Field(..., description="NIT (FK).")
    id_propriedade_intelectual: int = Field(..., description="Propriedade intelectual (FK).")
    metodo_identificacao: str = Field(
        ..., max_length=40, description="VINCULO_PESQUISADOR, NOME_INVENTOR ou VINCULO_INSTITUICAO."
    )
    metodo_validacao: str | None = Field(
        default=None,
        max_length=40,
        description="RELATORIO_NIT ou VALIDACAO_MANUAL.",
    )
    referencia_evidencia: str | None = Field(
        default=None, description="Referência da evidência de validação."
    )
    observacao: str | None = Field(default=None, description="Observação.")
    status_validacao: str = Field(
        default="PENDENTE",
        max_length=30,
        description="PENDENTE, CONFIRMADA, NAO_CONFIRMADA ou INCONCLUSIVA.",
    )


class NitPropriedadeIntelectualUpdate(BaseModel):
    """Payload para atualização do status de validação (etapa posterior)."""

    status_validacao: str | None = Field(default=None, max_length=30)
    metodo_validacao: str | None = Field(default=None, max_length=40)
    referencia_evidencia: str | None = None
    observacao: str | None = None
    """Payload para atualização do status de validação (etapa posterior)."""

    status_validacao: str | None = Field(default=None, max_length=30)
    metodo_validacao: str | None = Field(default=None, max_length=40)
    referencia_evidencia: str | None = None
    observacao: str | None = None


class NitPropriedadeIntelectualRead(NitPropriedadeIntelectualBase):
    """Resposta de leitura de associação NIT-PI."""

    id_nit: int
    id_propriedade_intelectual: int
    data_identificacao: datetime | None = None
    data_validacao: datetime | None = None

    model_config = ConfigDict(from_attributes=True)


# ---------------------------------------------------------------------------
# instituicao_municipio
# ---------------------------------------------------------------------------
class InstituicaoMunicipioBase(BaseModel):
    id_instituicao: int = Field(..., description="Instituição (FK).")
    id_municipio: int = Field(..., description="Município (FK).")
    tipo_localizacao: str = Field(..., max_length=30, description="SEDE, CAMPUS ou UNIDADE.")


class InstituicaoMunicipioCreate(InstituicaoMunicipioBase):
    """Payload para criação de presença institucional."""


class InstituicaoMunicipioRead(InstituicaoMunicipioBase):
    """Resposta de leitura de presença institucional."""

    model_config = ConfigDict(from_attributes=True)
